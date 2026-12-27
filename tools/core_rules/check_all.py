# check_all.py -- every check of the core rules in one go, side by side (under a minute). Needs no running game, changes nothing installed.
#   python check_all.py        exit 0 = all passed. Build first: build_plugin.py, core-rules/build.bat, core-rules/test/build_test.bat
import concurrent.futures, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
ESP = os.path.join(REPO, 'build', 'It Never Gets Old - Core Rules.esp')
TESTS = os.path.join(REPO, 'core-rules', 'out', 'test')
py = lambda script, *rest: [sys.executable, os.path.join(HERE, script)] + list(rest)
JOBS = {
    'plugin, record by record': py('check_plugin.py', ESP),
    'plugin, planted mistakes': py('mutate_plugin.py', ESP),
    'spots in the game\'s program': py('check_addon_sites.py'),
    'world points, starter kit': py('check_world_sources.py'),
    'the clinic': py('check_clinic.py'),
    'the record in the save': py('check_save_record.py'),
    'armor and creature numbers': py('toughness_table.py', 'test'),
    'level-up screen': [os.path.join(TESTS, 'perk_page_test.exe')],
    'starter kit': [os.path.join(TESTS, 'starter_kit_test.exe')],
    'chems': [os.path.join(TESTS, 'chems_test.exe')],
    'add-on, planted mistakes': [sys.executable, os.path.join(REPO, 'core-rules', 'test', 'mutate_addon.py')],
}


def run(job):
    name, command = job
    try:
        done = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=170)
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, name, str(e)[:120]
    lines = [line for line in (done.stdout + done.stderr).splitlines() if line.strip()]
    return done.returncode == 0, name, next((line for line in lines if line.startswith(('FAIL', 'MISSED'))), lines[-1] if lines else '(nothing said)')[:150]


def books(folder):          # two steps, the second reads what the first wrote
    copies = os.path.join(folder, 'books.json')
    first = run(('32 books for every skill', py('skill_books.py', copies)))
    return run(('32 books for every skill', py('count_books.py', copies, ESP))) if first[0] else first


with tempfile.TemporaryDirectory() as folder, concurrent.futures.ThreadPoolExecutor(5) as pool:
    waiting = [pool.submit(books, folder)] + [pool.submit(run, job) for job in JOBS.items()]
    results = [w.result() for w in waiting]
for good, name, line in results:
    print('%s %-30s %s' % ('ok    ' if good else 'FAILED', name, line))
print('RESULT: %d of %d checks passed' % (sum(r[0] for r in results), len(results)))
sys.exit(0 if all(r[0] for r in results) else 1)
