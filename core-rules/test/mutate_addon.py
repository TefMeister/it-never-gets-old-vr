# mutate_addon.py -- do the add-on's tests really catch a mistake? Builds each test against a copy of the shipped source with
# ONE mistake planted, four at a time, and wants a FAIL every time.
#   python mutate_addon.py [name of a test]        exit 0 = every planted mistake was caught (under a minute)
import concurrent.futures, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
VSWHERE = os.path.join(os.environ['ProgramFiles(x86)'], 'Microsoft Visual Studio', 'Installer', 'vswhere.exe')
CASES = {   # test -> (source, [(what goes wrong, the right text, the wrong text)])
    'perk_page_test': ('ngo_perk_page.cpp', [
        ('a waiting pick is forgotten', 'waited = (int)More().perkPicksWaiting;', 'waited = 0;'),
        ('a waiting pick is counted again at every Continue', 'More().perkPicksWaiting = (UINT32)(all - now);', 'if (all > now) More().perkPicksWaiting = (UINT32)(all - now);'),
        ('more picks than perks in reach', 'now = all < can ? all : can;', 'now = all;'),
        ('what found nothing does not wait', '(UINT32)(all - now)', '(UINT32)0'),
        ('a click clears every mark', 'if (picks <= 1) {', 'if (true) {'),
        ('a click never makes room', 'marked >= picks && n', 'marked > picks && n'),
        ('two picks though the click was left alone', 'if (!g_clearMarks && now > 1) now = 1;', ''),
        ('every level counts, also one without a perk', "shown || per <= 1 || level % per == 0 ? *picks : 0", '*picks'),
        ('the lowest level is not looked at', '<= level && g_perkOk', '<= 99 && g_perkOk'),
        ('Educated never stops', 'given < EDUCATED_TOTAL ?', 'given < 99 ?'),
        ('Educated without the perk', '|| !((PerkRank_t)(*(void***)player)[VT_PERK_RANK])(player, perk, 0)) return 0;', ') return 0;'),
    ]),
    'starter_kit_test': ('ngo_starter_kit.cpp', [
        ('it comes again at every check', 'kit = KIT_GIVEN;', ''),
        ('it comes while a menu is open', 'if (!left || menuOpen) return;', 'if (!left) return;'),
        ('it comes inside the vault', 'if (!left || menuOpen) return;', 'if (menuOpen) return;'),
        ('an old save outside gets it too', 'if (left) { kit = KIT_TOO_LATE;', 'if (false) { kit = KIT_TOO_LATE;'),
        ('an old save inside never gets it', 'if (left) { kit = KIT_TOO_LATE;', 'if (true) { kit = KIT_TOO_LATE;'),
        ('any file\'s quest of that number will do', 'if (form && FromFile(form, QUEST_FILE))', 'if (form)'),
        ('the quest is running, not completed', 'QUEST_COMPLETED = 0x02', 'QUEST_COMPLETED = 0x01'),
        ('3 stimpaks', '0x015169,  5,', '0x015169,  3,'),
        ('every thing with its own message', '%08X %d 1', '%08X %d'),
    ]),
    'chems_test': ('ngo_chems.cpp', [
        ('no brake on the per cents', 'perCent < MOST_PER_CENT ? perCent : MOST_PER_CENT', 'perCent'),
        ('no floor', 'if (left < least) left = least;', ''),
        ('points first, then per cents', 'damage * (1 - off / 100) - points', '(damage - points) * (1 - off / 100)'),
        ('the time passed is taken for the size', 'EFFECT_SIZE     = 0x1C', 'EFFECT_SIZE     = 0x04'),
        ('a failed condition counts', '|| !e[EFFECT_IN_FORCE]', ''),
        ('one not started counts', '!e[EFFECT_APPLIED] ||', ''),
        ('one that ran out counts (first mark)', '|| e[EFFECT_ENDED_A]', ''),
        ('one that ran out counts (second mark)', '|| e[EFFECT_ENDED_B]', ''),
        ('enchantments count', 'if (*(int*)(e + EFFECT_KIND) == KIND_ENCHANTMENT) continue;', ''),
        ('any class of effect counts', '!e || *(DWORD*)e != VALUE_EFFECT_TABLE', '!e'),
        ('a hit gets bigger', 'if (!(perCent > 0)) perCent = 0;', ''),
        ('creatures too', '|| IsCreature(actor)', ''),
    ]),
}


def environment():
    vs = subprocess.run([VSWHERE, '-latest', '-products', '*', '-property', 'installationPath'], capture_output=True, text=True).stdout.strip()
    out = subprocess.run('"%s" x86 >nul && set' % os.path.join(vs, 'VC', 'Auxiliary', 'Build', 'vcvarsall.bat'), shell=True, capture_output=True, text=True).stdout
    return dict(line.split('=', 1) for line in out.splitlines() if '=' in line)


def run(job):
    env, folder, test, source, i, (what, right, wrong) = job
    text = open(os.path.join(HERE, '..', source), encoding='utf-8').read()
    if text.count(right) != 1:
        return False, test, what, 'the right text is there %d times, wanted once' % text.count(right)
    where = os.path.join(folder, '%s_%d' % (test, i))
    os.mkdir(where)
    with open(os.path.join(where, 'planted.cpp'), 'w', encoding='utf-8') as f:
        f.write(text.replace(right, wrong))
    built = subprocess.run(['cl', '/nologo', '/O2', '/MT', '/W0', '/EHsc', '/I' + os.path.join(HERE, '..'), '/I' + where, '/DSOURCE="planted.cpp"',
                            os.path.join(HERE, test + '.cpp'), '/Fo' + where + os.sep, '/Fe' + os.path.join(where, 't.exe'), '/link', '/MACHINE:X86'],
                           env=env, cwd=where, capture_output=True, text=True, shell=True)
    if built.returncode:
        return False, test, what, 'did not build: ' + built.stdout[-200:]
    done = subprocess.run([os.path.join(where, 't.exe')], capture_output=True, text=True, timeout=30)
    failed = [line for line in done.stdout.splitlines() if line.startswith('FAIL')]
    return bool(failed) and done.returncode != 0, test, what, failed[0][6:100] if failed else 'every case passed'


if __name__ == '__main__':
    env = environment()
    with tempfile.TemporaryDirectory() as folder, concurrent.futures.ThreadPoolExecutor(4) as pool:
        jobs = [(env, folder, t, s, i, c) for t, (s, cases) in CASES.items() if len(sys.argv) < 2 or t == sys.argv[1] for i, c in enumerate(cases)]
        results = list(pool.map(run, jobs))
    for caught, test, what, line in results:
        print('%s %-16s %-52s %s' % ('caught' if caught else 'MISSED', test, what, line))
    print('RESULT: %d of %d planted mistakes caught' % (sum(r[0] for r in results), len(results)))
    sys.exit(0 if results and all(r[0] for r in results) else 1)
