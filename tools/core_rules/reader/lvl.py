# Decode a container or leveled list all the way down. python lvl.py <EditorID> [...]
# LVLF flags: 1 = calculate from all levels <= player's level, 2 = calculate for each item in count, 4 = use all.
import struct, sys
import rd, esm

def walk(key, depth, count=1, seen=()):
    r = rd.win(key)
    if not r:
        print('  ' * depth + '?? %s:%06X' % key); return
    fid, typ, edid, full, off = r
    _, flags, _, subs = esm.record(fid, off)
    pad = '  ' * depth
    if typ in ('LVLI', 'LVLN', 'LVLC'):
        none = (esm.first(subs, b'LVLD') or b'\0')[0]
        lf = (esm.first(subs, b'LVLF') or b'\0')[0]
        glob = esm.first(subs, b'LVLG')
        fl = [n for b, n in ((1, 'all levels'), (2, 'EACH (rolled once per item of count)'), (4, 'USE ALL')) if lf & b]
        n = sum(1 for t, d in subs if t == b'LVLO')
        print('%sx%d %s %s [%s] chance none=%d%% flags=%s entries=%d%s' % (pad, count, typ, edid, esm.files[fid][1], none, fl or ['pick ONE'], n,
              ' global=' + esm.name_of(rd.fk(fid, glob)) if glob and glob != b'\0\0\0\0' else ''))
        if key in seen:
            print(pad + '  (loop)'); return
        for t, d in subs:
            if t == b'LVLO':
                lvl = struct.unpack_from('<h', d, 0)[0]
                k2 = rd.fk(fid, d[4:8])
                cnt = struct.unpack_from('<h', d, 8)[0]
                r2 = rd.win(k2)
                if r2 and r2[1] in ('LVLI', 'LVLN', 'LVLC'):
                    print('%s  level>=%d:' % (pad, lvl))
                    walk(k2, depth + 2, cnt, seen + (key,))
                else:
                    print('%s  level>=%d x%d %s' % (pad, lvl, cnt, esm.name_of(k2)))
    elif typ in ('CONT', 'NPC_', 'CREA'):
        dd = esm.first(subs, b'DATA')
        print('%s%s %s "%s" [%s]%s' % (pad, typ, edid, full or '', esm.files[fid][1], ' RESPAWNS' if typ == 'CONT' and dd and dd[0] & 2 else ''))
        for t, d in subs:
            if t == b'CNTO':
                k2 = rd.fk(fid, d[:4]); cnt = struct.unpack_from('<i', d, 4)[0]
                r2 = rd.win(k2)
                if r2 and r2[1] in ('LVLI',):
                    walk(k2, depth + 1, cnt)
                else:
                    print('%s  x%d %s' % (pad, cnt, esm.name_of(k2)))
            if t == b'SCRI':
                print('%s  script: %s' % (pad, esm.name_of(rd.fk(fid, d))))

for a in sys.argv[1:]:
    walk(rd.find(a), 0)
