# Every tree model in the loaded TTW VR order (the connector's record index + the plugin files), with how often each
# is placed and on which side (FO3 / NV). Read-only. Output: JSON + a printed table.
import json, os, re, sqlite3, struct, sys, zlib
from collections import defaultdict

DB = os.path.join(os.path.expanduser('~'), r'github-backups\_outside\fnv-mcp\bridge\state\fnv\records.sqlite')
OUT = sys.argv[1]
c = sqlite3.connect('file:' + DB + '?mode=ro', uri=True)
files = {i: (p, n.lower()) for i, p, n in c.execute('select id,path,name from files')}
FO3 = {'fallout3.esm', 'anchorage.esm', 'thepitt.esm', 'brokensteel.esm', 'pointlookout.esm', 'zeta.esm'}
NV = {'falloutnv.esm', 'deadmoney.esm', 'honesthearts.esm', 'oldworldblues.esm', 'lonesomeroad.esm',
      'gunrunnersarsenal.esm', 'caravanpack.esm', 'classicpack.esm', 'mercenarypack.esm', 'tribalpack.esm'}

blobs = {}
def blob(fid):
    if fid not in blobs:
        with open(files[fid][0], 'rb') as f:
            blobs[fid] = f.read()
    return blobs[fid]

def subrecords(fid, off, want):
    b = blob(fid)
    typ, size, flags, formid = struct.unpack_from('<4sIII', b, off)
    data = b[off + 24: off + 24 + size]
    if flags & 0x40000:
        data = zlib.decompress(data[4:])
    out, i, ext = {}, 0, None
    while i + 6 <= len(data):
        t, s = struct.unpack_from('<4sH', data, i)
        i += 6
        if t == b'XXXX':
            ext = struct.unpack_from('<I', data, i)[0]; i += s; continue
        if ext is not None:
            s, ext = ext, None
        if t in want and t not in out:
            out[t] = data[i:i + s]
        i += s
    return flags, out

def winners(types):
    w = {}
    for fid, owner, local, typ, edid, off in c.execute(
            'select file,owner,local,type,edid,offset from records where type in (%s)' % ','.join('?' * len(types)), types):
        k = (owner, local)
        if k not in w or fid > w[k][0]:
            w[k] = (fid, typ, edid, off)
    return w

TREE_RE = re.compile(r'(?<!s)tree|pine|evergreen|hardwood|oak|maple|willow|birch|josh|yucca|hedgerow|bush|juniper|redced|cedar|aspen|cypress|palm|mesquite|velvetash|creosote|canopy|tobacco|reeds|\.spt$', re.I)
SKIP_RE = re.compile(r'_lod|lod\\|stump|log\d|log\.|logpile|fallen|branchpile|roots?\b|debris|cactus|kaktus|agave|planter|pole|litter|street|architecture\\|clutter\\', re.I)

bases = {}
for (owner, local), (fid, typ, edid, off) in winners(('STAT', 'TREE')).items():
    flags, sr = subrecords(fid, off, {b'MODL'})
    if flags & 0x20 or b'MODL' not in sr:
        continue
    model = sr[b'MODL'].split(b'\0')[0].decode('latin-1')
    if not (TREE_RE.search(model) or TREE_RE.search(edid or '')) or SKIP_RE.search(model):
        continue
    bases[(owner, local)] = dict(edid=edid, model=model, type=typ, winner=files[fid][1])

print('tree bases', len(bases), file=sys.stderr)
# placed references: NAME = base form id; the base's load-order index is relative to the REFR's file's masters
masters_of = {}
for fid, path_ in ((i, files[i][0]) for i in files):
    b = blob(fid)
    hsize = struct.unpack_from('<I', b, 4)[0]
    data, i, ms = b[24:24 + hsize], 0, []
    while i + 6 <= len(data):
        t, s = struct.unpack_from('<4sH', data, i); i += 6
        if t == b'MAST':
            ms.append(data[i:i + s].split(b'\0')[0].decode('latin-1').lower())
        i += s
    masters_of[fid] = ms + [files[fid][1]]

count = defaultdict(lambda: {'FO3': 0, 'NV': 0, 'other': 0})
n = 0
for (owner, local), (fid, typ, edid, off) in winners(('REFR',)).items():
    flags, sr = subrecords(fid, off, {b'NAME'})
    if flags & 0x20 or b'NAME' not in sr:   # deleted
        continue
    base = struct.unpack('<I', sr[b'NAME'][:4])[0]
    ms = masters_of[fid]
    idx = base >> 24
    if idx >= len(ms):
        continue
    key = (ms[idx], base & 0xFFFFFF)
    if key in bases:
        side = 'FO3' if owner in FO3 else 'NV' if owner in NV else 'other'
        count[key][side] += 1
        n += 1
print('placed tree refs', n, file=sys.stderr)

models = defaultdict(lambda: {'bases': [], 'FO3': 0, 'NV': 0, 'other': 0})
for key, b in bases.items():
    m = models[b['model'].lower()]
    m['model'] = b['model']
    m['bases'].append('%s %s:%06X (%s)' % (b['edid'], key[0], key[1], b['winner']))
    for s in ('FO3', 'NV', 'other'):
        m[s] += count[key][s]
rows = sorted(models.values(), key=lambda m: -(m['FO3'] + m['NV'] + m['other']))
json.dump(rows, open(OUT, 'w', encoding='utf-8'), indent=1)
for m in rows:
    print('%5d %5d %5d  %s' % (m['FO3'], m['NV'], m['other'], m['model']))
