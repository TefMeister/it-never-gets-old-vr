# Door-graph reachability of every cell that holds a skill book copy or a holder of one. Read-only, no game.
#   python reach.py ../../../reports/core-rules/skill-books.json
# A cell counts as reachable when a chain of load doors (XTEL) leads to it from an exterior cell of a worldspace
# that itself is reached by doors from the two main worlds, or is one of them. This is a static door check only:
# script teleports (MoveTo) are not seen, so "not reached" means "look at it", not "proven unreachable".
import bisect, json, struct, sys
from collections import defaultdict, deque
import rd, esm

d = json.load(open(sys.argv[1], encoding='utf-8'))

# cell tables per file: offsets of CELL and WRLD records, to place any record
cells, worlds = defaultdict(list), defaultdict(list)
for fid, owner, local, typ, edid, full, off in esm.con.execute(
        "select file,owner,local,type,edid,full,offset from records where type in ('CELL','WRLD') order by file,offset"):
    (cells if typ == 'CELL' else worlds)[fid].append((off, (owner.lower(), local), edid or '', full or ''))
def cell_at(fid, off):
    lst = cells[fid]
    i = bisect.bisect_right(lst, (off, ('~', 0), '', '')) - 1
    return lst[i][1] if i >= 0 else None
def world_at(fid, off):
    lst = worlds[fid]
    i = bisect.bisect_right(lst, (off, ('~', 0), '', '')) - 1
    return lst[i][1] if i >= 0 else None

# interior flag + names of every cell (winner)
cinfo = {}
for key, (fid, typ, edid, full, off) in esm.winners(('CELL',)).items():
    _, flags, _, subs = esm.record(fid, off)
    dd = esm.first(subs, b'DATA')
    interior = bool(dd and dd[0] & 1)
    cinfo[key] = [edid or '', full or '', interior, None]
# worldspace of exterior cells: from the file where the cell is first defined
for fid in cells:
    for off, key, edid, full in cells[fid]:
        if key in cinfo and not cinfo[key][2] and cinfo[key][3] is None:
            cinfo[key][3] = world_at(fid, off)
wname = {k: (e or '') for k, (fid, typ, e, full, off) in esm.winners(('WRLD',)).items()}

# every placed reference: its cell; doors: XTEL target
ref_cell, doors = {}, []
for key, (fid, typ, edid, full, off) in esm.winners(('REFR', 'ACHR', 'ACRE')).items():
    b = esm.blob(fid)
    size, flags = struct.unpack_from('<II', b, off + 4)
    if flags & 0x20:
        continue
    ref_cell[key] = cell_at(fid, off)
    if typ != 'REFR':
        continue
    if flags & 0x40000 or b'XTEL' in b[off + 24: off + 24 + size]:
        _, flags, _, subs = esm.record(fid, off)
        x = esm.first(subs, b'XTEL')
        if x:
            doors.append((key, rd.fk(fid, x), bool(flags & 0x800), esm.first(subs, b'XESP') is not None))

def node(c):
    """graph node of a cell: interiors by themselves, exteriors merged per worldspace"""
    if c is None or c not in cinfo:
        return None
    return c if cinfo[c][2] else ('WORLD', cinfo[c][3])

g = defaultdict(set)
for src, dst, dis, par in doors:
    a, bb = node(ref_cell.get(src)), node(ref_cell.get(dst))
    if a and bb and a != bb:
        g[a].add(bb)          # standing at door src takes you to where door dst stands

seeds = [('WORLD', k) for k, e in wname.items() if e in ('WastelandNV', 'Wasteland')]
seen, dq = set(seeds), deque(seeds)
while dq:
    n = dq.popleft()
    for m in g[n]:
        if m not in seen:
            seen.add(m); dq.append(m)
print('door graph: %d doors, %d nodes reached from the Mojave and Capital Wasteland worlds' % (len(doors), len(seen)))
print('worlds reached:', sorted(wname.get(n[1], '?') for n in seen if n[0] == 'WORLD'))
print('worlds NOT reached by doors:', sorted(e for k, e in wname.items() if ('WORLD', k) not in seen))

def describe(refkey):
    c = ref_cell.get(refkey)
    n = node(c)
    if c is None or c not in cinfo:
        return 'cell ?', False
    e, f, interior, w = cinfo[c]
    where = ('interior %s "%s"' % (e, f)) if interior else ('exterior %s in world %s' % (e or '(unnamed)', wname.get(w, '?')))
    return where, n in seen

SK = esm.AV
bad = []
for k, v in d.items():
    for u in v['uses']:
        if u['how'] == 'placed':
            o, l = u['ref'].split(':')
            where, ok = describe((o, int(l, 16)))
            if not ok:
                bad.append((SK.get(v['skill'], v['skill']), v['edid'], u['ref'], where))
print('\nBOOK COPIES IN CELLS NOT REACHED BY DOORS: %d' % len(bad))
for b_ in sorted(bad, key=lambda x: (x[3], str(x[0]))):
    print('  %-15s %-22s %s  %s' % b_)

if len(sys.argv) > 2:
    print('\nextra references:')
    for a in sys.argv[2:]:
        key = rd.find(a)
        print('  %s -> %s reached=%s' % ((a,) + describe(key)))
