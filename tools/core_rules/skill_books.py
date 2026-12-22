# Every skill book in the loaded order and every way the game hands one out. Read-only, no game running.
#   python skill_books.py <out.json>
# A skill book = a BOOK record whose DATA names a skill (byte 1 is not -1).
import json, struct, sys
from collections import defaultdict
import esm

OUT = sys.argv[1]
# BOOK DATA holds the skill's own index (0 = Barter ... 13 = Unarmed), not an actor value number
SK = ['Barter', 'Big Guns', 'Energy Weapons', 'Explosives', 'Lockpick', 'Medicine', 'Melee Weapons', 'Repair', 'Science',
      'Guns', 'Sneak', 'Speech', 'Survival', 'Unarmed']
books = {}
for key, (fid, typ, edid, full, off) in esm.winners(('BOOK',)).items():
    _, flags, _, subs = esm.record(fid, off)
    d = esm.first(subs, b'DATA')
    if flags & 0x20 or not d:
        continue
    bflags, skill, value, weight = struct.unpack_from('<BbIf', d)
    if skill == -1:
        continue
    books[key] = dict(edid=edid, name=full, skill=skill, skill_name=SK[skill] if 0 <= skill < len(SK) else str(skill), flags=bflags,
                      value=value, winner=esm.files[fid][1], script=None, uses=[])
    s = esm.first(subs, b'SCRI')
    if s:
        books[key]['script'] = esm.name_of(esm.key_of(fid, struct.unpack('<I', s)[0]))
print('skill books (records):', len(books), file=sys.stderr)

# the 4 bytes that name each book, per file
needle = {fid: {esm.raw_in(fid, k): k for k in books if esm.raw_in(fid, k)} for fid in esm.files}

# cells, to say where a placed copy lies: REFR position in the file -> the last CELL record before it
cells = defaultdict(list)
for fid, owner, local, edid, full, off in esm.con.execute(
        "select file,owner,local,edid,full,offset from records where type='CELL' order by file,offset"):
    cells[fid].append((off, edid or '', full or ''))
import bisect
def cell_at(fid, off):
    lst = cells[fid]
    i = bisect.bisect_right(lst, (off, '~', '~')) - 1
    return ('%s "%s"' % (lst[i][1], lst[i][2])) if i >= 0 else '?'

# 1. placed copies
n = 0
for key, (fid, typ, edid, full, off) in esm.winners(('REFR',)).items():
    b = esm.blob(fid)
    size, flags = struct.unpack_from('<II', b, off + 4)
    if flags & 0x40000:
        _, flags, _, subs = esm.record(fid, off)
    else:
        chunk = b[off + 24: off + 24 + size]
        if not any(nd in chunk for nd in needle[fid]):
            continue
        _, flags, _, subs = esm.record(fid, off)
    nm = esm.first(subs, b'NAME')
    if not nm or nm[:4] not in needle[fid] or flags & 0x20:
        continue
    bk = needle[fid][nm[:4]]
    xesp = esm.first(subs, b'XESP')
    parent = esm.name_of(esm.key_of(fid, struct.unpack('<I', xesp[:4])[0])) if xesp else None
    cnt = esm.first(subs, b'XCNT')
    books[bk]['uses'].append(dict(how='placed', ref='%s:%06X' % key, ref_edid=edid, where=cell_at(fid, off),
                                  in_file=esm.files[fid][1], origin=key[0],
                                  count=struct.unpack('<i', cnt)[0] if cnt else 1,
                                  starts_disabled=bool(flags & 0x800), enable_parent=parent,
                                  persistent=bool(flags & 0x400)))
    n += 1
print('placed copies:', n, file=sys.stderr)

# 2. everything else that names a book: containers, people, creatures, leveled lists, recipes, scripts, perks ...
TYPES = ('CONT', 'NPC_', 'CREA', 'LVLI', 'RCPE', 'SCPT', 'QUST', 'INFO', 'TERM', 'PERK', 'FLST', 'ACTI', 'PACK',
         'CHAL', 'MESG', 'NOTE', 'COBJ', 'ALCH', 'MISC', 'FURN', 'DIAL')
for key, (fid, typ, edid, full, off) in esm.winners(TYPES).items():
    flags, data = esm.raw_data(fid, off)
    if flags & 0x20:
        continue
    hit = [k for nd, k in needle[fid].items() if nd in data]
    if not hit:
        continue
    _, _, _, subs = esm.record(fid, off)
    for bk in hit:
        nd = esm.raw_in(fid, bk)
        use = dict(how=typ, rec='%s:%06X' % key, edid=edid, name=full, in_file=esm.files[fid][1], origin=key[0])
        if typ in ('CONT', 'NPC_', 'CREA'):
            use['count'] = sum(struct.unpack_from('<i', d, 4)[0] for t, d in subs if t == b'CNTO' and d[:4] == nd)
            if typ == 'CONT':
                dd = esm.first(subs, b'DATA')
                use['respawns'] = bool(dd and dd[0] & 2)
        elif typ == 'LVLI':
            use['entries'] = [(struct.unpack_from('<h', d, 0)[0], struct.unpack_from('<h', d, 8)[0])
                              for t, d in subs if t == b'LVLO' and d[4:8] == nd]
            use['chance_none'] = (esm.first(subs, b'LVLD') or b'\0')[0]
        elif typ == 'RCPE':
            use['makes'] = any(t == b'RCOD' and d[:4] == nd for t, d in subs)
            # ingredients / outputs in file order: RCIL then RCQY, RCOD then RCQY
            use['needs'] = []
            last = None
            for t, d in subs:
                if t in (b'RCIL', b'RCOD'):
                    last = [t.decode(), esm.name_of(esm.key_of(fid, struct.unpack('<I', d[:4])[0])), 1]
                    use['needs'].append(last)
                elif t == b'RCQY' and last:
                    last[2] = struct.unpack('<I', d[:4])[0]
        else:
            # scripts: keep the source lines that sit near an item command, to read by eye
            src = b'\n'.join(d for t, d in subs if t == b'SCTX').decode('latin-1')
            use['lines'] = [l.strip() for l in src.splitlines()
                            if any(w in l.lower() for w in ('additem', 'placeatme', 'book', 'removeitem'))][:12]
        books[bk]['uses'].append(use)

json.dump({'%s:%06X' % k: v for k, v in books.items()}, open(OUT, 'w', encoding='utf-8'), indent=1)
for k, v in sorted(books.items(), key=lambda kv: (kv[1]['skill'], kv[1]['edid'] or '')):
    how = defaultdict(int)
    for u in v['uses']:
        how[u['how']] += 1
    print('%-16s %-34s %-42s %s' % (v['skill_name'], v['edid'], v['name'], dict(how)))
