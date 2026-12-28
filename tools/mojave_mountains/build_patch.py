"""The tiny plugin that lets Mojave Mountains sit in our list without undoing anything (FO-116).

Mojave Mountains writes its region (its mountains are "imposters" of that region) into all 16,384 cells of the Mojave and
so has to load after every plugin that changes those cells. The few cells where that would undo another mod's work are put
right here: the cell as it was, with the mountains' region added to its list.

    python build_patch.py <profile folder> <out.esp> <mods folder> <game Data folder>        (the first folder wins, as in the game)

The profile's plugins.txt must already hold SSTMojaveMountains.esm. Reads the plugins, writes only <out.esp>, and
reads it back to check it.
"""
import os
import struct
import sys

from esm import Plugin, group, part, record

WORLD = ('falloutnv.esm', 0xda726)               # WastelandNV
MOUNTAINS = 'sstmojavemountains.esm'
BAKED = {'mojavemountainranges lod.esm'}          # touches the same cells, but its mountains are in the far view: no region needed
LIST = b'XCLR'                                   # a cell's list of regions
FORM = {b'XCLR', b'XCIM', b'XCWT', b'XEZN', b'XCCM', b'LTMP', b'XCAS', b'XCMO', b'XOWN', b'XCET'}   # parts that hold form numbers
WORLD_FORM = {b'WNAM', b'NAM2', b'NAM3', b'ZNAM', b'XEZN', b'CNAM', b'INAM'}


def numbers(b):
    return struct.unpack('<%dI' % (len(b) // 4), b)


def meaning(plugin, rec):
    """A cell as {part: value} with form numbers made comparable and the unused bits of the grid part left out."""
    out = {}
    for k, v in rec.parts:
        if k in FORM and len(v) % 4 == 0:
            v = frozenset(plugin.key(n) for n in numbers(v))
        elif k == b'XCLC':
            v = v[:8] + bytes([v[8] & 15 if len(v) > 8 else 0])     # x, y, which quarters of land are hidden
        out[k] = v
    return out


def find(name, folders):
    for f in folders:
        for d, _, ns in os.walk(f):
            for n in ns:
                if n.lower() == name.lower():
                    return os.path.join(d, n)
    raise SystemExit('not found: ' + name)


def main():
    profile, out, folders = sys.argv[1], sys.argv[2], sys.argv[3:]
    order = [x.strip() for x in open(os.path.join(profile, 'plugins.txt'), encoding='utf-8') if x.strip() and x[0] != '#']
    order = [n for n in order if n.lower() != os.path.basename(out).lower()]
    if MOUNTAINS not in [n.lower() for n in order]:
        raise SystemExit('Mojave Mountains is not in this profile')
    before, winner, worlds, changed_after = {}, {}, [], set()
    seen = False
    for n in order:
        if n.lower() in BAKED:
            continue
        p = Plugin(find(n, folders))
        for r in p.records('CELL', 'WRLD'):
            k = p.key(r.fid)
            if r.kind == b'WRLD':
                if k == WORLD:
                    worlds.append((p, r))
                continue
            if not any(g[1] == 1 and p.key(struct.unpack('<I', g[0])[0]) == WORLD for g in r.path):
                continue
            if n.lower() == MOUNTAINS:
                winner[k] = (p, r)
            elif not seen:
                before[k] = (p, r)
            elif k in winner:
                changed_after.add((n, k))
        seen = seen or n.lower() == MOUNTAINS
    if changed_after:
        raise SystemExit('loads after the mountains and hides them in %d cells: %s' % (len(changed_after), sorted({n for n, _ in changed_after})))
    todo = []
    for k, (mp, mr) in winner.items():
        if k not in before:
            continue
        a, b = meaning(*before[k]), meaning(mp, mr)
        b[LIST] = frozenset(x for x in b.get(LIST, ()) if x[0] != MOUNTAINS)
        a.setdefault(LIST, frozenset())
        if a != b:
            todo.append(k)
    mountains = {x for k, v in dict(winner[todo[0]][1].parts).items() if k == LIST for x in map(winner[todo[0]][0].key, numbers(v)) if x[0] == MOUNTAINS}
    assert len(mountains) == 1, mountains
    # masters: whoever is named in what we write, in load order
    world_p, world_r = worlds[-1]
    used = {WORLD[0], MOUNTAINS}
    for k in todo:
        used.add(k[0])
        used |= {x[0] for q, v in before[k][1].parts if q in FORM for x in map(before[k][0].key, numbers(v))}
    used |= {world_p.key(numbers(v)[0])[0] for q, v in world_r.parts if q in WORLD_FORM and len(v) == 4 and numbers(v)[0]}
    masters = [n for n in order if n.lower() in used]
    index = {n.lower(): i for i, n in enumerate(masters)}

    def fid(k):
        return index[k[0]] << 24 | k[1]

    def moved(p, q, v, which):
        return struct.pack('<%dI' % (len(v) // 4), *[fid(p.key(n)) if n else 0 for n in numbers(v)]) if q in which and len(v) % 4 == 0 else v

    south = dict(next(r for p, r in worlds if p.name.lower() == MOUNTAINS).parts)[b'NAM0']       # the wider world edge the mountains need
    body = b''.join(part(q, south if q == b'NAM0' else moved(world_p, q, v, WORLD_FORM)) for q, v in world_r.parts if q != b'OFST')
    world = record(b'WRLD', fid(WORLD), world_r.flags, world_r.stamp, body)
    blocks = {}
    for k in todo:
        p, r = before[k]
        data, done = [], False
        for q, v in r.parts:
            v = moved(p, q, v, FORM)
            if q == LIST:
                v, done = v + struct.pack('<I', fid(next(iter(mountains)))), True
            data.append(part(q, v))
        if not done:
            data.append(part(LIST, struct.pack('<I', fid(next(iter(mountains))))))
        b, s = [g for g in winner[k][1].path if g[1] in (4, 5)]
        blocks.setdefault(b, {}).setdefault(s, []).append(record(b'CELL', fid(k), r.flags, r.stamp, b''.join(data)))
    inside = b''.join(group(b[0], b[1], b''.join(group(s[0], s[1], b''.join(c)) for s, c in sorted(sub.items()))) for b, sub in sorted(blocks.items()))
    top = group(b'WRLD', 0, world + group(struct.pack('<I', fid(WORLD)), 1, inside))
    count = 1 + len(todo) + 2 + len(blocks) + sum(len(s) for s in blocks.values())
    head = part(b'HEDR', struct.pack('<fiI', world_p.version if world_p.version > 1 else 1.34, count, 0x800))
    head += part(b'CNAM', b'It Never Gets Old\0') + part(b'SNAM', b'Mojave Mountains beside YUPTTW, TTW and Vurt\'s WFO (FO-116)\0')
    head += b''.join(part(b'MAST', m.encode() + b'\0') + part(b'DATA', bytes(8)) for m in masters)
    with open(out, 'wb') as f:
        f.write(record(b'TES4', 0, 0, world_r.stamp, head) + top)

    # read it back: every cell must be the old one plus the mountains, nothing else
    q = Plugin(out)
    cells = {q.key(r.fid): r for r in q.records('CELL')}
    assert set(cells) == set(todo) and q.masters == masters
    for k, r in cells.items():
        want, have = meaning(*before[k]), meaning(q, r)
        want[LIST] = want.get(LIST, frozenset()) | mountains
        assert want == have, (k, want, have)
    w = next(q.records('WRLD'))
    for (ka, va), (kb, vb) in zip([x for x in world_r.parts if x[0] != b'OFST'], w.parts):
        assert ka == kb and (va == vb or ka == b'NAM0' or ka in WORLD_FORM), ka
    print('%d of %d cells put right: %s' % (len(todo), len(winner), sorted({before[k][0].name for k in todo})))
    print('masters', masters, '-', os.path.getsize(out), 'bytes, read back and right')


if __name__ == '__main__':
    main()
