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
# Titans of The New West writes its own max condition over ours for power armor (F-721): its settings file, as our bridge mod has it, with that one
# switch off, goes into this mod, so it only counts where the core rules are ticked. Made fresh at every install, never kept in the repo.
TITANS, SWITCH = os.path.join('config', 'TNW_Titans.ini'), 'bImprovedCN = 1'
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
text = open(os.path.join(LIST, 'mods', 'Bridge - Titans settings for VR', TITANS), encoding='utf-8', newline='').read()
if text.count(SWITCH) != 1:
    sys.exit('STOPPED: the Titans settings file does not hold "%s" once' % SWITCH)
made = os.path.join(REPO, 'build', 'TNW_Titans.ini')
open(made, 'w', encoding='utf-8', newline='').write(text.replace(SWITCH, 'bImprovedCN = 0'))
FILES.append((made, TITANS))
stamp, changed = datetime.datetime.now().strftime('%Y-%m-%d-%H%M'), []
for new, inside in FILES:
    old = os.path.join(LIST, 'mods', MOD, inside)
    if not os.path.exists(old):
        os.makedirs(os.path.dirname(old), exist_ok=True); shutil.copyfile(new, old); changed.append(old)
        print('installed %s  %s (new)' % (sha(old), os.path.basename(new))); continue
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
