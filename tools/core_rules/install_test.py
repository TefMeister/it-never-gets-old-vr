# install_test.py -- puts the built core rules (plugin + add-on) into the TEST setup's mod folder, and only there.
#   python install_test.py <what-this-replaces>      e.g.  python install_test.py before-batch-3
# Refuses while a Fallout, xNVSE or Mod Organizer program runs, and when any profile but the test profile has the mod ticked.
# The file it replaces is kept in core-rules/out/ under its date and the label; the copy is compared by hash; the install is recorded.
import datetime, glob, hashlib, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, '..', '..')
OUT = os.path.join(REPO, 'core-rules', 'out')
LIST = r'C:\Modlists\TTW VR'
MOD, TEST_PROFILE = 'It Never Gets Old - Core Rules', 'TTW VR - MCP'
FILES = [(os.path.join(REPO, 'build', MOD + '.esp'), MOD + '.esp'), (os.path.join(OUT, 'ngo_core_rules.dll'), os.path.join('NVSE', 'Plugins', 'ngo_core_rules.dll'))]
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:12]

if len(sys.argv) != 2:
    sys.exit('say what this replaces, e.g. before-batch-3')
running = subprocess.run(['tasklist', '/fo', 'csv', '/nh'], capture_output=True, text=True).stdout.lower()
if any(name in running for name in ('fallout', 'nvse', 'modorganizer')):
    sys.exit('REFUSED: a Fallout, xNVSE or Mod Organizer program is running')
ticked = [os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(LIST, 'profiles', '*', 'modlist.txt'))
          if '+' + MOD in open(p, encoding='utf-8', errors='replace').read().splitlines()]
if ticked != [TEST_PROFILE]:
    sys.exit('REFUSED: ticked in %s, wanted only the test profile' % ticked)
stamp, changed = datetime.datetime.now().strftime('%Y-%m-%d-%H%M'), []
for new, inside in FILES:
    old = os.path.join(LIST, 'mods', MOD, inside)
    if sha(new) == sha(old):
        print('same      %s  %s' % (sha(new), os.path.basename(new))); continue
    base, ext = os.path.splitext(os.path.basename(old))
    kept = os.path.join(OUT, '%s.installed-%s-%s%s' % (base, stamp, sys.argv[1], ext))
    was = sha(old)
    shutil.copy2(old, kept)
    if sha(kept) != was:
        sys.exit('STOPPED: the kept copy is not the same file')
    shutil.copyfile(new, old)
    if sha(new) != sha(old):
        sys.exit('STOPPED: the installed file is not the one that was built')
    changed.append(old); print('installed %s  %s (was %s, kept)' % (sha(old), os.path.basename(new), was))
if changed:
    done = subprocess.run(['bash', os.path.expanduser('~/claude-memory/tools/deployed.sh').replace('\\', '/'), 'record', 'it-never-gets-old-vr'] + [p.replace('\\', '/') for p in changed],
                          capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('recorded' if done.returncode == 0 else 'NOT RECORDED: ' + done.stderr[-200:])
