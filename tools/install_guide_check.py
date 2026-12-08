"""Keep INSTALL.md (the step-by-step guide for anyone) in step with the list. Tefa 2026-12-08: the guide is gone over
again after EVERY change to the list, even when nothing in it needs to change.

usage:
  python tools/install_guide_check.py          say what changed in the list since the guide was last checked
  python tools/install_guide_check.py --stamp  after reading the guide through and fixing it: record the list as checked

What counts as the list: the profile's mod order, plugin order and INI files, and each mod folder's name, version and
file count. The snapshot lives in docs/install-guide-snapshot.json (in git, so every check is on record).
"""
import hashlib
import json
import os
import re
import sys
from datetime import date

MO2 = r'C:\Modlists\TTW VR'
PROFILE = os.path.join(MO2, 'profiles', 'TTW VR')
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = os.path.join(HERE, 'INSTALL.md')
SNAP = os.path.join(HERE, 'docs', 'install-guide-snapshot.json')
PROFILE_FILES = ('modlist.txt', 'plugins.txt', 'loadorder.txt', 'fallout.ini', 'falloutprefs.ini', 'falloutcustom.ini')


def file_hash(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()[:16]


def mod_version(folder):
    meta = os.path.join(folder, 'meta.ini')
    if not os.path.exists(meta):
        return ''
    m = re.search(r'^version=(.*)$', open(meta, encoding='utf-8', errors='replace').read(), re.M)
    return m.group(1).strip() if m else ''


def snapshot():
    snap = {'profile': {}, 'mods': {}}
    for name in PROFILE_FILES:
        p = os.path.join(PROFILE, name)
        snap['profile'][name] = file_hash(p) if os.path.exists(p) else 'missing'
    mods_dir = os.path.join(MO2, 'mods')
    # only the mods ON in the list's own profile: dev-only mods (the fnv-mcp companion in profile "TTW VR - MCP")
    # are not part of the list and never reach Wabbajack
    on = {l[1:].strip() for l in open(os.path.join(PROFILE, 'modlist.txt'), encoding='utf-8').read().splitlines()
          if l.startswith('+')}
    for mod in sorted(os.listdir(mods_dir)):
        d = os.path.join(mods_dir, mod)
        if not os.path.isdir(d) or (mod not in on and not mod.endswith('_separator')):
            continue
        count = sum(len(files) for _, _, files in os.walk(d))
        snap['mods'][mod] = {'version': mod_version(d), 'files': count}
    return snap


def fingerprint(snap):
    return hashlib.sha256(json.dumps(snap, sort_keys=True).encode()).hexdigest()[:16]


def diff(old, new):
    out = []
    for name, h in new['profile'].items():
        if old.get('profile', {}).get(name) != h:
            out.append('profile file changed: ' + name)
    om, nm = old.get('mods', {}), new['mods']
    for mod in nm:
        if mod not in om:
            out.append('mod ADDED: ' + mod)
        elif om[mod] != nm[mod]:
            out.append('mod CHANGED: %s (%s -> %s)' % (mod, om[mod], nm[mod]))
    for mod in om:
        if mod not in nm:
            out.append('mod REMOVED: ' + mod)
    return out


def main():
    new = snapshot()
    fp = fingerprint(new)
    old = json.load(open(SNAP, encoding='utf-8')) if os.path.exists(SNAP) else {}
    if '--stamp' in sys.argv:
        new['fingerprint'] = fp
        new['checked'] = date.today().isoformat()
        json.dump(new, open(SNAP, 'w', encoding='utf-8'), indent=1, sort_keys=True)
        g = open(GUIDE, encoding='utf-8').read()
        g = re.sub(r'\*\*Guide checked against the list:\*\* [0-9-]+\.', '**Guide checked against the list:** %s.' % new['checked'], g)
        g = re.sub(r'(\*List fingerprint \(for us, to know when this page must be checked again\):\* )`[0-9a-f]+`', r'\1`%s`' % fp, g)
        open(GUIDE, 'w', encoding='utf-8').write(g)
        print('stamped: guide checked %s, list fingerprint %s' % (new['checked'], fp))
        return
    if old.get('fingerprint') == fp:
        print('list unchanged since the guide was checked on %s (%s). Still read the guide through once (Tefa 2026-12-08).' % (old.get('checked'), fp))
        return
    print('THE LIST CHANGED since the guide was checked (%s). Go over INSTALL.md with these in mind, then --stamp:' % old.get('checked', 'never'))
    for line in diff(old, new) or ['(first check: no snapshot yet)']:
        print('  ' + line)
    sys.exit(1)


if __name__ == '__main__':
    main()
