# Reader helpers for the skill-book reachability check (2026-12-22). Read-only, no game.
#   python rd.py ref <plugin:HEXID | EditorID> [...]     one record: flags, base, enable parent, cell, script
#   python rd.py who <plugin:HEXID | EditorID> [...]     which script-bearing records name it (raw form id search)
#   python rd.py src <plugin:HEXID | EditorID> [regex]   script source of a record (all lines, or lines near regex)
#   python rd.py placed <EditorID of a base record>      every placed copy of that base, with cell and flags
import os, re, struct, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import esm

def find(s):
    if ':' in s:
        o, l = s.split(':')
        return (o.lower(), int(l, 16))
    r = esm.con.execute('select owner,local from records where edid=? collate nocase order by file desc limit 1',
                        (s,)).fetchone()
    if not r:
        raise SystemExit('no record ' + s)
    return (r[0].lower(), r[1])

def win(key):
    r = esm.con.execute('select file,type,edid,full,offset from records where owner=? collate nocase and local=? '
                        'order by file desc limit 1', key).fetchone()
    return r

def cell_of(fid, off):
    c = esm.con.execute("select edid,full,owner,local from records where file=? and type='CELL' and offset<? "
                        "order by offset desc limit 1", (fid, off)).fetchone()
    w = esm.con.execute("select edid,full,offset from records where file=? and type='WRLD' and offset<? "
                        "order by offset desc limit 1", (fid, off)).fetchone()
    ic = esm.con.execute("select max(offset) from records where file=? and type='CELL' and offset<?", (fid, off)).fetchone()[0]
    world = ''
    if w and c:
        # the cell is an exterior one when a WRLD record sits between the file start and the cell, and no interior follows
        world = ' (world %s "%s")' % (w[0], w[1] or '')
    return ('CELL %s "%s" %s:%06X' % (c[0] or '', c[1] or '', c[2].lower(), c[3]) if c else '?') + world

def fk(fid, d):
    return esm.key_of(fid, struct.unpack('<I', d[:4])[0])

def show(key):
    r = win(key)
    if not r:
        print('%s:%06X not found' % key); return
    fid, typ, edid, full, off = r
    t, flags, raw, subs = esm.record(fid, off)
    fl = [n for b, n in ((0x20, 'DELETED'), (0x400, 'persistent'), (0x800, 'STARTS DISABLED'), (0x40, 'quest item?')) if flags & b]
    print('%s %s:%06X edid=%s name="%s" winner=%s flags=%08X %s' % (typ, key[0], key[1], edid, full or '', esm.files[fid][1], flags, fl))
    if typ in ('REFR', 'ACHR', 'ACRE'):
        print('   in', cell_of(fid, off))
    for st, d in subs:
        if st == b'NAME' and typ in ('REFR', 'ACHR', 'ACRE'):
            print('   base:', esm.name_of(fk(fid, d)), '%s:%06X' % fk(fid, d))
        elif st == b'XESP':
            print('   enable parent:', esm.name_of(fk(fid, d)), '%s:%06X' % fk(fid, d), 'OPPOSITE of parent' if d[4] & 1 else 'same as parent')
        elif st == b'SCRI':
            print('   script:', esm.name_of(fk(fid, d)), '%s:%06X' % fk(fid, d))
        elif st == b'XLOC':
            print('   lock level', d[0], 'key', esm.name_of(fk(fid, d[4:8])) if d[4:8] != b'\0\0\0\0' else None)
        elif st == b'XOWN':
            print('   owner:', esm.name_of(fk(fid, d)))
        elif st == b'XTEL':
            print('   door to:', esm.name_of(fk(fid, d)), '%s:%06X' % fk(fid, d))
        elif st == b'CNTO':
            print('   holds: %s x%d' % (esm.name_of(fk(fid, d)), struct.unpack_from('<i', d, 4)[0]))
        elif st == b'ACBS' and typ in ('NPC_', 'CREA'):
            f = struct.unpack_from('<I', d)[0]
            print('   actor flags %08X: %s' % (f, [n for b, n in ((2, 'ESSENTIAL'), (8, 'respawn'), (0x10, 'auto-calc'), (0x80, 'pc level mult')) if f & b]))
        elif st == b'XCNT':
            print('   count', struct.unpack('<i', d)[0])

TYPES = ('SCPT', 'QUST', 'INFO', 'TERM', 'PERK', 'PACK', 'ACTI', 'MESG', 'NOTE', 'DIAL')
def who(key, also_refs=False):
    types = TYPES + (('REFR', 'ACHR', 'ACRE') if also_refs else ())
    for k, (fid, typ, edid, full, off) in esm.winners(types).items():
        nd = esm.raw_in(fid, key)
        if nd is None or k == key:
            continue
        flags, d = esm.raw_data(fid, off)
        if flags & 0x20 or nd not in d:
            continue
        extra = ''
        if typ in ('REFR', 'ACHR', 'ACRE'):
            _, _, _, subs = esm.record(fid, off)
            x = esm.first(subs, b'XESP')
            if not (x and x[:4] == nd):
                continue
            extra = 'child, ' + ('OPPOSITE' if x[4] & 1 else 'same') + ' base=' + esm.name_of(fk(fid, esm.first(subs, b'NAME')))
        if typ == 'INFO':
            extra = info_ctx(k)
        print('  %s %s:%06X %s [%s] %s' % (typ, k[0], k[1], edid, esm.files[fid][1], extra))

def info_ctx(k):
    fid, typ, edid, full, off = win(k)
    _, _, _, subs = esm.record(fid, off)
    q = esm.first(subs, b'QSTI')
    out = 'quest=' + (esm.name_of(fk(fid, q)) if q else '?')
    # the topic: the DIAL record whose group holds this INFO = last DIAL before it in the file
    dl = esm.con.execute("select edid,full from records where file=? and type='DIAL' and offset<? order by offset desc limit 1", (fid, off)).fetchone()
    out += ' topic=%s "%s"' % (dl if dl else ('?', ''))
    return out

def src(key, rx=None):
    fid, typ, edid, full, off = win(key)
    _, flags, _, subs = esm.record(fid, off)
    print('## %s %s:%06X %s [%s]' % (typ, key[0], key[1], edid, esm.files[fid][1]))
    if typ == 'INFO':
        print('##', info_ctx(key))
        for t, d in subs:
            if t == b'NAM1': print('   says:', esm.zstr(d))
            if t == b'CTDA':
                op, val, func = d[0], struct.unpack_from('<f', d, 4)[0], struct.unpack_from('<I', d, 8)[0]
                p1 = struct.unpack_from('<I', d, 12)[0]; p2 = struct.unpack_from('<I', d, 16)[0]
                def nm(p):
                    try:
                        k2 = esm.key_of(fid, p); return esm.name_of(k2) if k2 and p > 0x800 else str(p)
                    except Exception:
                        return str(p)
                print('   cond: func %d (%s, %s) op %02X val %g' % (func, nm(p1), nm(p2), op, val))
    text = '\n'.join(d.decode('latin-1') for t, d in subs if t == b'SCTX')
    lines = text.splitlines()
    if rx:
        r = re.compile(rx, re.I)
        keep = set()
        for i, l in enumerate(lines):
            if r.search(l):
                keep.update(range(max(0, i - 6), min(len(lines), i + 5)))
        last = -2
        for i in sorted(keep):
            if i != last + 1: print('   ...')
            print('%5d %s' % (i + 1, lines[i])); last = i
    else:
        for i, l in enumerate(lines): print('%5d %s' % (i + 1, l))

def placed(key):
    for k, (fid, typ, edid, full, off) in esm.winners(('REFR', 'ACHR', 'ACRE')).items():
        nd = esm.raw_in(fid, key)
        if nd is None:
            continue
        b = esm.blob(fid)
        size, flags = struct.unpack_from('<II', b, off + 4)
        if not flags & 0x40000 and nd not in b[off + 24: off + 24 + size]:
            continue
        _, flags, _, subs = esm.record(fid, off)
        nm = esm.first(subs, b'NAME')
        if nm and nm[:4] == nd:
            show(k)

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'ref':
        for a in sys.argv[2:]: show(find(a))
    elif cmd == 'who':
        for a in sys.argv[2:]:
            print('## who names', a); who(find(a), True)
    elif cmd == 'src':
        src(find(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else None)
    elif cmd == 'placed':
        for a in sys.argv[2:]:
            print('## placed copies of', a); placed(find(a))
