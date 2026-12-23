# mutate_plugin.py -- does check_plugin.py really catch a mistake? Plants one wrong byte at a time and wants a FAIL each time.
#
#   python mutate_plugin.py <path to the built .esp>        exit 0 = every planted mistake was caught (about 10 s)
#
# Works on copies in a temporary folder; the plugin itself is only read.
import concurrent.futures, os, struct, subprocess, sys, tempfile

b = open(sys.argv[1], 'rb').read()
CHECK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_plugin.py')


def at(edid, tag, nth=0, extra=0):
    """where byte `extra` of the nth field `tag` of a record sits in the file"""
    i = b.index(b'EDID' + struct.pack('<H', len(edid) + 1) + edid.encode() + b'\0')
    for _ in range(nth + 1):
        i = b.index(tag, i + 1)
    return i + 6 + extra


CASES = {       # what goes wrong: (which byte, which bits of it)
    'Four Eyes: 0.9 becomes another number': (at('FourEyes', b'EPFD', 0, 2), 1),
    'Hot Blooded: half health becomes another share': (at('NVDLC03TraitHotBlooded', b'CTDA', 0, 6), 1),
    'Early Bird: "or" becomes "and"': (at('NVDLC03TraitEarlyBird', b'CTDA', 2, 0), 1),
    'Hoarder carries 24': (at('NGOTraitHoarderCarry', b'EFIT', 0, 0), 1),
    'Hoarder points at another ability': (at('NVDLC03TraitHoarder', b'DATA', 1, 0), 1),
    'a pair of glasses is something else': (at('NGOGlassesList', b'LNAM', 3, 0), 1),
    'the hat: +1 for nobody': (at('EnchFourEyesHat', b'CTDA', 1, 0), 1),
    'the hat: Four Eyes still gives Perception': (at('EnchFourEyesHat', b'CTDA', 0, 0), 0xA0),
    'the packs\' menu starts again': (at('TTWPreorderMenuQuest', b'DATA', 0, 0), 1),
    'Tag! can be taken': (at('Tag', b'DATA', 0, 3), 1),
    'Logan\'s Loophole can be taken': (at('NVDLC03TraitLogansLoophole', b'DATA', 0, 3), 1),
    'Small Frame: the step is told about one thing less': (at('SmallFrame', b'DATA', 1, 2), 1),
    'Datura Hide: 2 points': (at('NVDLC02DaturaHide', b'EFIT', 0, 0), 1),
    'Datura Hide: four seconds more': (at('NVDLC02DaturaHide', b'EFIT', 0, 8), 4),
    'Datura Hide: another effect': (at('NVDLC02DaturaHide', b'EFID', 0, 0), 1),
    'Educated says another number': (at('Educated', b'DESC', 0, 33), 1),
}


def run(case, folder):
    what, (i, flip) = case
    wrong = bytearray(b)
    wrong[i] ^= flip
    path = os.path.join(folder, '%d.esp' % i)
    with open(path, 'wb') as f:
        f.write(wrong)
    done = subprocess.run([sys.executable, CHECK, path], capture_output=True)
    text = (done.stdout + done.stderr).decode('utf-8', 'replace')
    return done.returncode != 0, what, next((line for line in text.splitlines() if 'FAIL' in line or 'Error' in line), '')


with tempfile.TemporaryDirectory() as folder, concurrent.futures.ThreadPoolExecutor(4) as pool:
    results = list(pool.map(lambda c: run(c, folder), CASES.items()))
for caught, what, line in results:
    print('%s %-52s %s' % ('caught' if caught else 'MISSED', what, line[:110]))
print('RESULT: %d of %d planted mistakes caught' % (sum(r[0] for r in results), len(results)))
sys.exit(0 if all(r[0] for r in results) else 1)
