"""collect.py -- copy the tree files the game would really load (loose or from an archive) into one folder, to work on.

    python collect.py <Mod Organizer folder> <profile> <game folder> <out folder>

Which file wins: a loose file from the highest mod that has it; else an archive with an .override mark; else an ordinary
archive (later plugins first). Our own Swaying Trees mod is looked past. The list of trees is docs/trees-to-sway.md.
Writes <out>/<path of the model> and <out>/manifest.tsv (model, copies placed, where from, other places with a DIFFERENT
file). Somebody else's files: for work on this PC, never for the repo.
"""
import hashlib
import os
import re
import sys

from bsa import Bsa

OURS = 'It Never Gets Old - Swaying Trees'
LIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'trees-to-sway.md')


ALSO = ['treestump01dc.nif', 'treewastelandhardwood01dc.nif']   # not in the list by name: a juniper called a stump, a tree no plugin places


def wanted():
    for line in open(LIST, encoding='utf-8'):
        m = re.match(r'\| \d+ \| `(.+?)` \| (\d+) \| (\d+) \| (\d+) \|', line)
        if m:
            yield 'meshes\\' + m[1].lstrip('\\').lower(), sum(int(m[i]) for i in (2, 3, 4))
    for name in ALSO:
        yield 'meshes\\landscape\\trees\\' + name, 0


def sources(mo2, profile, game):
    """Every place a file can come from, best first: ('loose', name, folder) or ('archive', name, Bsa)."""
    prof = os.path.join(mo2, 'profiles', profile)
    mods = [l[1:].strip() for l in open(os.path.join(prof, 'modlist.txt'), encoding='utf-8') if l.startswith('+')]
    dirs = [(m, os.path.join(mo2, 'mods', m)) for m in mods if m != OURS] + [('the game', os.path.join(game, 'Data'))]
    plugins = [l.strip().rsplit('.', 1)[0].lower() for l in open(os.path.join(prof, 'plugins.txt'), encoding='utf-8')
               if l.strip() and not l.startswith('#')]
    out, seen, archives = [('loose', m, d) for m, d in dirs], set(), []
    marks = {f[:-9].lower() for _, d in dirs if os.path.isdir(d) for f in os.listdir(d) if f.lower().endswith('.override')}
    for m, d in dirs:
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if f.lower().endswith('.bsa') and f.lower() not in seen and not re.search('sound|voice|texture|znmc', f, re.I):
                seen.add(f.lower())
                stem = f[:-4].lower()
                rank = max([i for i, p in enumerate(plugins) if stem.startswith(p)] or [-1])
                archives.append((stem in marks, rank, '%s (%s)' % (f, m), os.path.join(d, f)))
    archives.sort(key=lambda a: a[:2], reverse=True)
    return out + [('archive', n + (' +override' if o else ''), Bsa(p)) for o, _, n, p in archives]


def index(folder):
    base = os.path.join(folder, 'meshes')
    return {os.path.relpath(os.path.join(r, f), folder).lower(): os.path.join(r, f) for r, _, fs in os.walk(base) for f in fs}


def main():
    mo2, profile, game, out = sys.argv[1:]
    src = [(k, n, index(x) if k == 'loose' else x) for k, n, x in sources(mo2, profile, game)]
    rows, missing = [], []
    for model, placed in wanted():
        hits = []
        for kind, name, x in src:
            if kind == 'loose' and model in x:
                hits.append((name, open(x[model], 'rb').read()))
            elif kind == 'archive' and model in x.names:
                hits.append((name, x.get(model)))
        if not hits:
            missing.append(model)
            continue
        name, data = hits[0]
        dst = os.path.join(out, model.replace('\\', os.sep))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'wb') as o:
            o.write(data)
        sha = [hashlib.sha1(d).hexdigest()[:10] for _, d in hits]
        rows.append((model, str(placed), name, '; '.join(n for (n, _), s in zip(hits, sha) if s != sha[0])))
    with open(os.path.join(out, 'manifest.tsv'), 'w', encoding='utf-8') as o:
        o.write('model\tplaced\tfrom\tdifferent file in\n' + ''.join('\t'.join(r) + '\n' for r in rows))
    count = {}
    for r in rows:
        count[r[2]] = count.get(r[2], 0) + 1
    print('%d trees copied, %d not found' % (len(rows), len(missing)))
    for k, n in sorted(count.items(), key=lambda x: -x[1]):
        print('  %3d from %s' % (n, k))
    for m in missing:
        print('  NOT FOUND', m)


if __name__ == '__main__':
    main()
