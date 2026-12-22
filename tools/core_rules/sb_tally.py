import json, sys, struct
from collections import defaultdict, Counter
import esm
SK = ['Barter','Big Guns','Energy Weapons','Explosives','Lockpick','Medicine','Melee Weapons','Repair','Science','Guns','Sneak','Speech','Survival','Unarmed']
d = json.load(open(sys.argv[1], encoding='utf-8'))
# placements of every container / person that holds a book
holders = {}
for k, v in d.items():
    for u in v['uses']:
        if u['how'] in ('CONT', 'NPC_', 'CREA'):
            o, l = u['rec'].split(':'); holders[(o, int(l, 16))] = []
crate = esm.con.execute("select owner,local from records where edid='NVDLC02ReinforcedBoxWorkbenchCRAFTING'").fetchone()
crate = (crate[0].lower(), crate[1]); holders[crate] = []
needle = {fid: {esm.raw_in(fid, k): k for k in holders if esm.raw_in(fid, k)} for fid in esm.files}
for key, (fid, typ, edid, full, off) in esm.winners(('REFR', 'ACHR', 'ACRE')).items():
    b = esm.blob(fid)
    size, flags = struct.unpack_from('<II', b, off + 4)
    if not flags & 0x40000 and not any(nd in b[off+24:off+24+size] for nd in needle[fid]):
        continue
    _, flags, _, subs = esm.record(fid, off)
    nm = esm.first(subs, b'NAME')
    if nm and nm[:4] in needle[fid] and not flags & 0x20:
        cell = esm.con.execute("select edid,full from records where file=? and type='CELL' and offset<? order by offset desc limit 1", (fid, off)).fetchone()
        holders[needle[fid][nm[:4]]].append(('%s:%06X' % key, edid, cell, bool(flags & 0x800), bool(esm.first(subs, b'XESP'))))
tot = defaultdict(Counter)
for k, v in d.items():
    s = SK[v['skill']]
    for u in v['uses']:
        if u['how'] == 'placed':
            tot[s]['loose' + (' (switched on later)' if u['enable_parent'] or u['starts_disabled'] else '')] += u['count']
        elif u['how'] in ('CONT', 'NPC_', 'CREA'):
            o, l = u['rec'].split(':'); pl = holders[(o, int(l, 16))]
            if 'Test' in (u['edid'] or ''): continue
            tot[s]['in a container' if u['how'] == 'CONT' else 'on a person'] += u['count'] * len(pl)
            print(s, '|', u['how'], u['edid'], u.get('name'), 'x%d' % u['count'], 'placed', len(pl), pl[:3])
        elif u['how'] == 'RCPE':
            tot[s]['Old World Blues recipe'] += 1
        elif u['how'] in ('QUST', 'INFO', 'SCPT'):
            tot[s]['script: ' + (u['edid'] or u['rec'])] += 1
print('Honest Hearts workbench crates placed:', len(holders[crate]), holders[crate][:4])
print()
for s in SK:
    c = tot[s]; print('%-15s total %3d  %s' % (s, sum(c.values()), dict(c)))
