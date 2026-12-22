# who names these records (by EditorID), walking up through leveled lists. python users.py <EditorID> [...]
import sys, struct
import esm
TYPES = ('CONT','NPC_','CREA','LVLI','LVLN','LVLC','RCPE','SCPT','QUST','INFO','TERM','PERK','FLST','ACTI','CHAL','MESG','NOTE','ALCH','MISC','BOOK','SPEL','ENCH','AVIF','DIAL','FACT','PACK')
W = esm.winners(TYPES)
datas = {}
def data(k):
    if k not in datas:
        fid, typ, edid, full, off = W[k]
        datas[k] = esm.raw_data(fid, off)
    return datas[k]
def find(edid):
    r = esm.con.execute('select owner,local from records where edid=? collate nocase limit 1', (edid,)).fetchone()
    return (r[0].lower(), r[1])
def users(target):
    out = []
    for k, (fid, typ, edid, full, off) in W.items():
        nd = esm.raw_in(fid, target)
        if nd is None or k == target: continue
        flags, d = data(k)
        if not flags & 0x20 and nd in d:
            out.append(k)
    return out
seen = set()
def walk(target, depth):
    for k in users(target):
        fid, typ, edid, full, off = W[k]
        extra = ''
        if typ == 'CONT':
            _, _, _, subs = esm.record(fid, off)
            dd = esm.first(subs, b'DATA')
            extra = 'RESPAWNS' if dd and dd[0] & 2 else ''
        if typ == 'LVLI':
            _, _, _, subs = esm.record(fid, off)
            extra = 'none=%d' % (esm.first(subs, b'LVLD') or b'\0')[0]
        print('%s%s %s "%s" [%s] %s' % ('  ' * depth, typ, edid, full or '', esm.files[fid][1], extra))
        if typ.startswith('LVL') and k not in seen and depth < 6:
            seen.add(k); walk(k, depth + 1)
for e in sys.argv[1:]:
    print('##', e); walk(find(e), 1)
