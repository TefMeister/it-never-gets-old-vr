# clinic_varscan.py -- which COMPILED scripts touch a given variable of a given quest (source text can be missing or
# differ from what runs)?   [ID FO-036]   Read-only, no game.
#   python clinic_varscan.py <plugin:HEXID of the quest> <variable index> [...]
# Compiled form of "quest.var": 'r' <ref index, 2 bytes> then 's' or 'f' <variable index, 2 bytes>; the ref index
# counts the record's SCRO/SCRV fields from 1. Every winning record AND every losing version is read (a line that an
# override removed is printed with "LOSER").
import os, re, struct, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import esm

o, l = sys.argv[1].split(':')
quest = (o.lower(), int(l, 16))
want = [int(x) for x in sys.argv[2:]]
TYPES = ('SCPT', 'QUST', 'INFO', 'TERM', 'PERK', 'PACK', 'IDLE', 'MESG')
W = esm.winners(TYPES)
q = 'select file,owner,local,type,edid,offset from records where type in (%s)' % ','.join('?' * len(TYPES))
hits = 0
skipped = set()
for fid, owner, local, typ, edid, off in esm.con.execute(q, list(TYPES)):
    nd = esm.raw_in(fid, quest)
    if nd is None:
        continue
    try:
        flags, data = esm.raw_data(fid, off)
    except Exception as e:      # a plugin that changed on disk since the index was made
        skipped.add(esm.files[fid][1]); continue
    if flags & 0x20 or nd not in data or b'SCDA' not in data:
        continue
    _, _, _, subs = esm.record(fid, off)
    # a record can hold several scripts (INFO: begin + end; QUST: one per stage; TERM: one per menu item); refs restart
    # at every SCHR
    refs, blocks = [], []
    for t, d in subs:
        if t == b'SCHR':
            refs = []; blocks.append([None, refs, ''])
        elif t == b'SCDA' and blocks:
            blocks[-1][0] = d
        elif t in (b'SCRO', b'SCRV') and blocks:
            refs.append(esm.key_of(fid, struct.unpack('<I', d)[0]) if t == b'SCRO' else None)
        elif t == b'SCTX' and blocks:
            blocks[-1][2] = d.decode('latin-1')
    k = (owner.lower(), local)
    loser = '' if W.get(k, (None,))[0] == fid else '  LOSER (winner: %s)' % (esm.files[W[k][0]][1] if k in W else '?')
    for code, refs, src in blocks:
        if not code:
            continue
        for m in re.finditer(rb'r(..)([sf])(..)', code, re.S):
            ri = struct.unpack('<H', m.group(1))[0]; vi = struct.unpack('<H', m.group(3))[0]
            if 1 <= ri <= len(refs) and refs[ri - 1] == quest and vi in want:
                # the statement this sits in: look back for the opcode (0x15 = set, 0x16 = if, 0x17 = elseif)
                back = code[max(0, m.start() - 8):m.start()]
                op = 'SET' if b'\x15\x00' in back[-6:] else 'read'
                hits += 1
                print('%s %s:%06X %s [%s]%s  var#%d  %s  at byte %d   code=%s' % (
                    typ, k[0], k[1], edid or '', esm.files[fid][1], loser, vi, op, m.start(),
                    code[max(0, m.start() - 6):m.start() + 30].hex()))
print('%d compiled use(s) of variable(s) %s of %s:%06X' % (hits, want, quest[0], quest[1]))
if skipped:
    print('NOT READ (file changed since the index was made): ' + ', '.join(sorted(skipped)))
