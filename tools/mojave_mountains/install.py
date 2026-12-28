"""Puts the three mountain and skyline mods into the list, both profiles (FO-116). Nothing is overwritten without a copy.

    python install.py mods <folder with the downloads> <Mod Organizer folder>
    python install.py profiles <Mod Organizer folder>
"""
import os
import shutil
import subprocess
import sys
import time

Z = 'C:/Program Files/7-Zip/7z.exe'
STAMP = '.bak-2026-12-28-mountains'
PROFILES = ('TTW VR', 'TTW VR - MCP')
# mod folder, download, page number, version
MODS = [
    ('Mojave Mountain Ranges', 'Mojave Mountain Ranges LOD Files-95940-1-1LOD-1771430766.rar', 95940, '1.1LOD'),
    ('Mojave Mountains', 'Mojave Mountains 95819 1.02 2026-07-30T21-01Z 8qL7ZTI4.zip', 95819, '1.02'),
    ('Mojave Skylines - Exteriors', 'Mojave Skylines - Exteriors-91853-2-2-1756650122.zip', 91853, '2.2'),
]
OURS = 'It Never Gets Old - Mojave Mountains Patch'
PLUGINS = ['Skylines_Exteriors.esm', 'MojaveMountainRanges LOD.esm', 'SSTMojaveMountains.esm']   # after the last .esm
PATCH = 'It Never Gets Old - Mojave Mountains.esp'
AFTER_PLUGIN = 'HighPriorityLOD_TTW.esp'
BELOW = 'Decent LOD Kit'                         # its newer models win over Skylines'
TOP = 'It Never Gets Old - Swaying Trees'
FAR, FAR_OLD = 'TTW VR LOD - Objects - Mojave Mountains', 'TTW VR LOD - Objects'      # made by xLODGen, above the old one


def mods(downloads, mo):
    for name, archive, page, version in MODS:
        out = os.path.join(mo, 'mods', name)
        if os.path.exists(out):
            raise SystemExit('already there: ' + name)
        subprocess.run([Z, 'x', '-y', '-bd', '-xr!*.png', '-o' + os.path.normpath(out), os.path.join(downloads, archive)], check=True, stdout=subprocess.DEVNULL)
        with open(os.path.join(out, 'meta.ini'), 'w', newline='\r\n') as f:
            f.write('[General]\nmodid=%d\nversion=%s\ngameName=FalloutNV\ninstallationFile=%s\n' % (page, version, archive))
        print(name, sum(len(n) for _, _, n in os.walk(out)), 'files')


def put(path, new):
    """new(list of lines) -> list of lines; keeps the line ends and a dated copy."""
    raw = open(path, encoding='utf-8', newline='').read()
    end = '\r\n' if '\r\n' in raw else '\n'
    if not os.path.exists(path + STAMP):
        shutil.copy2(path, path + STAMP)
    lines = new(raw.replace('\r\n', '\n').rstrip('\n').split('\n'))
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(end.join(lines) + end)


def modlist(lines):
    names = [m[0] for m in MODS]
    lines = [x for x in lines if x[1:] not in names + [OURS, FAR]]
    i = next(n for n, x in enumerate(lines) if x[1:] == BELOW) + 1
    lines[i:i] = ['+' + n for n in names]
    i = next(n for n, x in enumerate(lines) if x[1:] == TOP) + 1
    lines[i:i] = ['+' + OURS]
    i = next(n for n, x in enumerate(lines) if x[1:] == FAR_OLD)
    lines[i:i] = ['+' + FAR]
    return lines


def plugins(lines):
    lines = [x for x in lines if x not in PLUGINS + [PATCH]]
    i = max(n for n, x in enumerate(lines) if x.lower().endswith('.esm')) + 1
    lines[i:i] = PLUGINS
    i = lines.index(AFTER_PLUGIN) + 1
    lines[i:i] = [PATCH]
    return lines


def dates(mo, profile):
    """The game loads plugins by the DATE of their files; Mod Organizer dates them 2000-01-01, -02, -03 ... and so do we."""
    where = {}
    for d in os.scandir(os.path.join(mo, 'mods')):
        if d.is_dir():
            where.update({n.lower(): os.path.join(d.path, n) for n in os.listdir(d.path) if n.lower().endswith(('.esm', '.esp'))})
    order = [x.strip() for x in open(os.path.join(mo, 'profiles', profile, 'loadorder.txt'), encoding='utf-8') if x.strip() and x[0] != '#']
    for i, n in enumerate(order):
        if n.lower() in where:
            t = time.mktime((2000, 1, 1 + i, 2, 0, 0, 0, 0, -1))
            os.utime(where[n.lower()], (t, t))
    print(profile, len(order), 'plugins dated in order')


def same_order(mo, f):
    """The desk-test profile in the order of the playing one, its own plugins (Core Rules) last: Mod Organizer reads a
    profile's order back from the file dates, and the two profiles share the files."""
    first = open(os.path.join(mo, 'profiles', PROFILES[0], f), encoding='utf-8').read().split('\n')
    first = [x.strip() for x in first if x.strip() and x[0] != '#']
    put(os.path.join(mo, 'profiles', PROFILES[1], f),
        lambda lines: [x for x in lines if x[:1] == '#'] + first + [x for x in lines if x and x[0] != '#' and x not in first])


def profiles(mo):
    for p in PROFILES:
        d = os.path.join(mo, 'profiles', p)
        put(os.path.join(d, 'modlist.txt'), modlist)
        for f in ('plugins.txt', 'loadorder.txt'):
            put(os.path.join(d, f), plugins)
        print(p, 'written')
    for f in ('plugins.txt', 'loadorder.txt'):
        same_order(mo, f)
    dates(mo, PROFILES[1])


if __name__ == '__main__':
    {'mods': mods, 'profiles': profiles}[sys.argv[1]](*sys.argv[2:])
