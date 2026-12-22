import sys, re
import esm
rx = re.compile(sys.argv[1], re.I)
for key, (fid, typ, edid, full, off) in esm.winners(('SCPT', 'QUST', 'INFO', 'TERM', 'PERK')).items():
    flags, data = esm.raw_data(fid, off)
    if flags & 0x20 or b'SCTX' not in data: continue
    _, _, _, subs = esm.record(fid, off)
    src = '\n'.join(d.decode('latin-1') for t, d in subs if t == b'SCTX')
    for l in src.splitlines():
        if rx.search(l): print('%s|%s|%s|%s' % (esm.files[fid][1], typ, edid or '%06X' % key[1], l.strip()[:160]))
