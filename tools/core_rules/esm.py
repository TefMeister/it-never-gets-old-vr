# Shared reader for the core-rules scans: the fnv-mcp record index (records.sqlite) + the plugin files themselves.
# Read-only. Needs no running game. Form ids are handled as (owner plugin name in lower case, local id).
import mmap, os, sqlite3, struct, zlib

DB = os.path.join(os.path.expanduser('~'), 'github-backups', '_outside', 'fnv-mcp', 'bridge', 'state', 'fnv',
                  'records.sqlite')
con = sqlite3.connect('file:' + DB + '?mode=ro', uri=True)
files = {i: (p, n.lower()) for i, p, n in con.execute('select id,path,name from files')}
OURS = {'it never gets old - core rules.esp'}   # our own plugins: in the index once they were ticked for a start
order = sorted(files)                      # load order = ascending file id

_blobs = {}
def blob(fid):
    if fid not in _blobs:
        with open(files[fid][0], 'rb') as f:
            _blobs[fid] = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)     # read as needed: the files are gigabytes together
    return _blobs[fid]

def _masters(fid):
    b = blob(fid)
    hsize = struct.unpack_from('<I', b, 4)[0]
    data, i, ms = b[24:24 + hsize], 0, []
    while i + 6 <= len(data):
        t, s = struct.unpack_from('<4sH', data, i); i += 6
        if t == b'MAST':
            ms.append(data[i:i + s].split(b'\0')[0].decode('latin-1').lower())
        i += s
    return ms + [files[fid][1]]
masters_of = {fid: _masters(fid) for fid in files}

def key_of(fid, raw):
    """raw form id as written in file fid -> (owner, local), or None"""
    ms = masters_of[fid]
    idx = raw >> 24
    if raw == 0:
        return None
    if idx >= len(ms):
        idx = len(ms) - 1
    return (ms[idx], raw & 0xFFFFFF)

def raw_in(fid, key):
    """(owner, local) -> the 4 bytes that name it inside file fid, or None when fid cannot name it"""
    ms = masters_of[fid]
    if key[0] not in ms:
        return None
    return struct.pack('<I', (ms.index(key[0]) << 24) | key[1])

def record(fid, off):
    """-> (type, flags, raw formid, [(subrecord type, bytes), ...])"""
    b = blob(fid)
    typ, size, flags, formid = struct.unpack_from('<4sIII', b, off)
    data = b[off + 24: off + 24 + size]
    if flags & 0x40000:
        data = zlib.decompress(data[4:])
    out, i, ext = [], 0, None
    while i + 6 <= len(data):
        t, s = struct.unpack_from('<4sH', data, i)
        i += 6
        if t == b'XXXX':
            ext = struct.unpack_from('<I', data, i)[0]; i += s; continue
        if ext is not None:
            s, ext = ext, None
        out.append((t, data[i:i + s]))
        i += s
    return typ.decode('latin-1'), flags, formid, out

def raw_data(fid, off):
    b = blob(fid)
    typ, size, flags, formid = struct.unpack_from('<4sIII', b, off)
    data = b[off + 24: off + 24 + size]
    if flags & 0x40000:
        data = zlib.decompress(data[4:])
    return flags, data

def winners(types):
    """winning (last loaded) version of every record of these types: {(owner, local): (fid, type, edid, full, off)}"""
    w = {}
    ours = {fid for fid, (p, n) in files.items() if n in OURS}      # "what the game says" is always read without our own plugins
    q = 'select file,owner,local,type,edid,full,offset from records where type in (%s)' % ','.join('?' * len(types))
    for fid, owner, local, typ, edid, full, off in con.execute(q, list(types)):
        k = (owner.lower(), local)
        if fid in ours:
            continue
        if k not in w or fid > w[k][0]:
            w[k] = (fid, typ, edid, full, off)
    return w

def first(subs, t):
    for st, d in subs:
        if st == t:
            return d
    return None

def zstr(d):
    return d.split(b'\0')[0].decode('latin-1') if d else ''

_names = {}
def name_of(key):
    """EditorID + name of any record, for printing"""
    if key not in _names:
        r = con.execute('select type,edid,full,file from records where owner=? and local=? '
                        'order by file desc limit 1', key).fetchone()
        _names[key] = r
    r = _names[key]
    return '%s %s "%s"' % (r[0], r[1] or '?', r[2] or '') if r else '%s:%06X' % key

FO3 = {'fallout3.esm', 'anchorage.esm', 'thepitt.esm', 'brokensteel.esm', 'pointlookout.esm', 'zeta.esm'}
NV = {'falloutnv.esm', 'deadmoney.esm', 'honesthearts.esm', 'oldworldblues.esm', 'lonesomeroad.esm',
      'gunrunnersarsenal.esm', 'caravanpack.esm', 'classicpack.esm', 'mercenarypack.esm', 'tribalpack.esm'}

# actor value numbers of the engine (FalloutNV)
AV = {5: 'Strength', 6: 'Perception', 7: 'Endurance', 8: 'Charisma', 9: 'Intelligence', 10: 'Agility', 11: 'Luck',
      32: 'Barter', 33: 'Big Guns', 34: 'Energy Weapons', 35: 'Explosives', 36: 'Lockpick', 37: 'Medicine',
      38: 'Melee Weapons', 39: 'Repair', 40: 'Science', 41: 'Guns', 42: 'Sneak', 43: 'Speech', 44: 'Survival',
      45: 'Unarmed'}
