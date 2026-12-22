# check_plugin.py -- reads "It Never Gets Old - Core Rules.esp" back, on its own, and checks it against the masters.
# It walks the file with no help from the writer: header, masters, groups, every record's fields; for each perk it
# compares our copy with the master's record field by field and prints only the bytes that differ.
#
#   python check_plugin.py <path to the .esp>          exit 0 = every check passed
import struct, sys
import esm


def fields(data):
    i, out = 0, []
    while i + 6 <= len(data):
        t, s = struct.unpack_from('<4sH', data, i)
        out.append((t, data[i + 6: i + 6 + s])); i += 6 + s
    if i != len(data):
        raise SystemExit('FAIL: a record does not end on a field boundary')
    return out


b = open(sys.argv[1], 'rb').read()
typ, size, flags, formid = struct.unpack_from('<4sIII', b, 0)
assert typ == b'TES4', 'no TES4 header'
head = fields(b[24:24 + size])
masters = [d.split(b'\0')[0].decode().lower() for t, d in head if t == b'MAST']
version, count, next_id = struct.unpack('<fiI', esm.first(head, b'HEDR'))
print('header: version %.2f, %d records and groups, next new id %X, %d masters' % (version, count, next_id, len(masters)))
on_disk = {n for p, n in esm.files.values()}
bad = [m for m in masters if m not in on_disk]
ok = not bad
if bad:
    print('FAIL: masters not in the load order: %s' % bad)

by_edid = {}
for key, (fid, t, edid, full, off) in esm.winners(('GMST', 'PERK')).items():
    by_edid.setdefault((t, edid), []).append((key, fid, off))

i, seen = 24 + size, 0
while i < len(b):
    g, gsize, label = struct.unpack_from('<4sI4s', b, i)
    assert g == b'GRUP', 'expected a group at %d' % i
    j, end = i + 24, i + gsize
    while j < end:
        typ, size, flags, formid = struct.unpack_from('<4sIII', b, j)
        assert typ == label, 'a %s record in the %s group' % (typ, label)
        fs = fields(b[j + 24: j + 24 + size])
        edid = esm.zstr(esm.first(fs, b'EDID'))
        idx, local = formid >> 24, formid & 0xFFFFFF
        owner = masters[idx] if idx < len(masters) else '(ours)'
        seen += 1
        if typ == b'GMST':
            d = esm.first(fs, b'DATA')
            v = struct.unpack('<f', d)[0] if edid[0] == 'f' else struct.unpack('<i', d)[0]
            there = [k for k, f, o in by_edid.get(('GMST', edid), [])]
            if owner == '(ours)':
                good = not there
                note = 'new; no master has it' if good else 'FAIL: a master has it, should be an override'
            else:
                good = (owner, local) in there
                note = 'overrides %s' % owner if good else 'FAIL: no such record in %s' % owner
            ok &= good
            print('  GMST %-28s = %-6g %s' % (edid, v, note))
        else:
            m = [(k, f, o) for k, f, o in by_edid.get(('PERK', edid), []) if k == (owner, local)]
            if not m:
                ok = False; print('  PERK %s FAIL: not found in %s' % (edid, owner)); j += 24 + size; continue
            _, mflags, _, msubs = esm.record(m[0][1], m[0][2])
            diffs = []
            if len(msubs) != len(fs):
                ok = False; diffs.append('FAIL: %d fields, the master has %d' % (len(fs), len(msubs)))
            for n, ((t1, d1), (t2, d2)) in enumerate(zip(msubs, fs)):
                if t1 != t2 or len(d1) != len(d2):
                    ok = False; diffs.append('FAIL: field %d differs in kind or length' % n)
                elif d1 != d2:
                    diffs.append('field %d %s: %s -> %s' % (n, t1.decode(), d1.hex(), d2.hex()))
            if len([d for d in diffs if not d.startswith('FAIL')]) != 1:
                ok = False; diffs.append('FAIL: expected exactly one changed field')
            print('  PERK %-28s %s' % (edid, '; '.join(diffs)))
        j += 24 + size
    assert j == end, 'group %s does not end where it says' % label
    i = end
assert i == len(b), 'bytes left over after the last group'
if seen + 2 != count:
    ok = False; print('FAIL: the header says %d, counted %d' % (count, seen + 2))
print('RESULT: %s' % ('every check passed' if ok else 'FAILED'))
sys.exit(0 if ok else 1)
