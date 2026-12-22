# Which placed references point at a reference in ANY way other than "enable parent" (linked ref, activate parent,
# teleport ...). python links.py <plugin:HEXID | EditorID> [...]
import struct, sys
import rd, esm
for a in sys.argv[1:]:
    key = rd.find(a)
    print('## links to', a)
    for k, (fid, typ, edid, full, off) in esm.winners(('REFR', 'ACHR', 'ACRE')).items():
        nd = esm.raw_in(fid, key)
        if nd is None or k == key:
            continue
        b = esm.blob(fid)
        size, flags = struct.unpack_from('<II', b, off + 4)
        if not flags & 0x40000 and nd not in b[off + 24: off + 24 + size]:
            continue
        _, flags, _, subs = esm.record(fid, off)
        hit = [t.decode() for t, d in subs if nd in d and t != b'XESP']
        if hit:
            base = esm.first(subs, b'NAME')
            scr = ''
            print('  %s %s:%06X %s via %s base=%s in %s%s' % (typ, k[0], k[1], edid, hit, esm.name_of(rd.fk(fid, base)),
                  rd.cell_of(fid, off), ' STARTS DISABLED' if flags & 0x800 else ''))
