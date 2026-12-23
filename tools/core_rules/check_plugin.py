# check_plugin.py -- reads "It Never Gets Old - Core Rules.esp" back, on its own, and checks it against the masters.
# It walks the file with no help from the writer: header, masters, groups inside groups, every record's fields. Each
# record that stands in for a master's record is compared with the winning one field by field; only the changes written
# down in CHANGES below may be there, and all of them must be.
#
#   python check_plugin.py <path to the .esp>          exit 0 = every check passed
import struct, sys
import check_traits
import esm

# record -> what may differ: (kind of field, ids or bytes before, after); '+' = one more field, '-' = one field less. [] = an exact copy
PERK = [('DATA', None, None)]
CHANGES = {
    'IntenseTraining': PERK, 'DLC03NoWeakness': PERK, 'DLC03AlmostPerfect': PERK, 'Tag': PERK, 'NVDLC03TraitLogansLoophole': PERK,
    'TTWPreorderMenuQuest': [('DATA', None, None)], 'NVDLC02DaturaHide': [('EFIT', None, None)],
    'ScavengerBarnFootlocker': [('CNTO', 'BookSkillSneak', 'BookSkillSurvival')],
    'NukaColaPlant01FilingCabinet': [('CNTO', 'BookSkillSneak', 'BookSkillSpeech')],
    'MailboxDestroyedGuns': [('CNTO', '+', 'BookSkillBarter')], 'FFWaste04DriversFootlocker': [('CNTO', '+', 'BookSkillBarter')],
    'MailboxDestroyedUnarmed': [('CNTO', '+', 'BookSkillMelee')], 'DClawFootlocker01': [('CNTO', '+', 'BookSkillMelee')],
    'DerekPacion': [('CNTO', 'BookSkillMelee', 'MagazineNVMeleeWeapons')],
    'NVDLC02WorkbenchStorageCRAFTING': [('LVLO', 'SublistSkillBooksNoncombatl100', '-'), ('LVLO', 'BookSkillScience', '-')],
    'fallout3.esm:094570': [('NAME', 'BookSkillScience', 'BookSkillEnergyWeapons')],
    'fallout3.esm:04BDFC': [('NAME', 'BookSkillBarter', 'BookGeneric02b')], 'fallout3.esm:04DDA0': [('NAME', 'BookSkillSpeech', 'BookGeneric02b')],
    'falloutnv.esm:0E42C4': [('SCTX', None, None), ('SCRO', 'BookSkillScience', 'MagazineNVScience')],
    'Tenpenny03Player': [], 'Tenpenny02Attack': [], 'Tenpenny03Attack': [], 'VMS03IgnacioDivertedPower': [],
}
CHANGES.update({name: [('DESC', None, None)] for name in check_traits.TEXT_ONLY})
ID_AT = {b'EFID': 0, b'SCRI': 0, b'CNTO': 0, b'NAME': 0, b'SCRO': 0, b'LVLO': 4}          # where the item's id sits in a field
# kind of group -> what its label must name: 6 and 9 the room, 7 the topic, 2 and 3 the last two decimal digits of the room's id
ok = True


def fail(text):
    global ok
    ok = False
    print('FAIL: ' + text)


def fields(data):
    i, out = 0, []
    while i + 6 <= len(data):
        t, s = struct.unpack_from('<4sH', data, i)
        out.append((t, data[i + 6: i + 6 + s])); i += 6 + s
    if i != len(data):
        raise SystemExit('FAIL: a record does not end on a field boundary')
    return out


def key(raw, masters):
    return (masters[raw >> 24] if raw >> 24 < len(masters) else '(ours)', raw & 0xFFFFFF)


def plain(t, d, masters):
    """a field with its item's id replaced by the item's own name, so files that number their masters differently compare"""
    at = ID_AT.get(t)
    if at is None:
        return (t, None, d)
    k = key(struct.unpack_from('<I', d, at)[0], masters)
    return (t, 'none' if k[1] == 0 else esm.name_of(k).split()[1] if ':' not in esm.name_of(k).split()[0] else '%s:%06X' % k, d[:at] + d[at + 4:])


def walk(b, i, end, chain):
    """every record with the groups it sits in: (offset, [(kind, label), ...]); counts the groups too"""
    while i < end:
        t, s, label, kind = struct.unpack_from('<4sI4si', b, i)
        if t == b'GRUP':
            if i + s > end:
                raise SystemExit('FAIL: a group runs past the one it sits in')
            yield 'group', i, chain
            yield from walk(b, i + 24, i + s, chain + [(kind, label)])
            i += s
        else:
            yield 'record', i, chain
            i += 24 + s
    if i != end:
        raise SystemExit('FAIL: a group does not end where it says')


def winner(k):
    rows = esm.con.execute('select file,type,edid,offset from records where owner=? and local=? order by file desc', k).fetchall()
    return next((r for r in rows if esm.files[r[0]][1] not in esm.OURS), None)


def our_own(b, end):
    """the records that are new with us: raw id -> name"""
    out = {}
    for what, i, chain in walk(b, 24 + end, len(b), []):
        t, size, flags, formid = struct.unpack_from('<4sIII', b, i)
        if what == 'record' and formid >> 24 >= len(masters):
            out[formid] = esm.zstr(esm.first(fields(b[i + 24: i + 24 + size]), b'EDID'))
    return out


b = open(sys.argv[1], 'rb').read()
typ, size, flags, formid = struct.unpack_from('<4sIII', b, 0)
assert typ == b'TES4', 'no TES4 header'
head = fields(b[24:24 + size])
masters = [d.split(b'\0')[0].decode().lower() for t, d in head if t == b'MAST']
version, count, next_id = struct.unpack('<fiI', esm.first(head, b'HEDR'))
print('header: version %.2f, %d records and groups, next new id %X, %d masters' % (version, count, next_id, len(masters)))
if [m for m in masters if m not in {n for p, n in esm.files.values()}]:
    fail('a master is not in the load order')

mine = our_own(b, size)
if len(set(mine.values())) != len(mine) or any(not 0x800 <= r & 0xFFFFFF < next_id for r in mine):
    fail('our own records: a name twice, or an id outside what the header says')
seen, done, last = 0, set(), None
settings = {}
for k, (fid, t, edid, full, off) in esm.winners(('GMST',)).items():
    settings.setdefault(edid, []).append(k)
for what, i, chain in walk(b, 24 + size, len(b), []):
    seen += 1
    if what == 'group':
        continue
    typ, size, flags, formid = struct.unpack_from('<4sIII', b, i)
    fs, k = fields(b[i + 24: i + 24 + size]), key(formid, masters)
    edid = esm.zstr(esm.first(fs, b'EDID'))
    kinds = [x[0] for x in chain]
    want = {b'CELL': [0, 2, 3], b'REFR': [0, 2, 3, 6, 9], b'INFO': [0, 7]}.get(typ, [0])
    if kinds != want or chain[0][1] != {b'REFR': b'CELL', b'INFO': b'DIAL'}.get(typ, typ):
        fail('%s %s:%06X sits in the wrong groups %s' % ((typ.decode(),) + k + (chain,)))
    if typ in (b'CELL', b'DIAL'):
        last = formid
        if typ == b'CELL' and [struct.unpack('<i', x[1])[0] for x in chain[1:]] != [k[1] % 10, k[1] // 10 % 10]:
            fail('room %s is filed in the wrong block' % edid)
    if typ in (b'REFR', b'INFO') and any(struct.unpack('<I', x[1])[0] != last for x in chain if x[0] in (6, 7, 9)):
        fail('%s %06X is not under the room or topic just before it' % (typ.decode(), k[1]))
    if typ == b'GMST':
        d = esm.first(fs, b'DATA')
        v = struct.unpack('<f', d)[0] if edid[0] == 'f' else struct.unpack('<i', d)[0]
        good = k in settings.get(edid, []) if k[0] != '(ours)' else edid not in settings
        print('  GMST %-32s = %-6g %s' % (edid, v, 'overrides ' + k[0] if good and k[0] != '(ours)' else 'new' if good else ''))
        if not good:
            fail('%s does not match a setting of the masters' % edid)
        continue
    if k[0] == '(ours)':
        print('  %s %-32s %s (new)' % (typ.decode(), edid, check_traits.new(typ, edid, fs, masters, fail)))
        done.add(edid)
        continue
    row = winner(k)
    if not row or row[1] != typ.decode():
        fail('%s %s:%06X stands in for nothing' % ((typ.decode(),) + k)); continue
    name = edid if edid in CHANGES else '%s:%06X' % k
    if name not in CHANGES and edid not in check_traits.TRAITS and edid not in check_traits.GLASSES:
        fail('%s is not a record we meant to change' % (edid or name)); continue
    _, mflags, _, msubs = esm.record(row[0], row[3])
    if (mflags ^ flags) & ~0x40000:
        fail('%s: the record\'s flags changed' % name)
    if edid in check_traits.TRAITS:
        print('  PERK %-32s %s' % (edid, check_traits.trait(edid, fs, msubs, masters, mine, fail)))
        done.add(edid)
        continue
    if edid in check_traits.GLASSES:
        check_traits.glasses(edid, fs, msubs, fail)
        CHANGES[edid] = [('CTDA', None, None) for (t, d), (t2, d2) in zip(fs, msubs) if t == b'CTDA' and d != d2]
        name = edid
    theirs, ours = [plain(t, d, esm.masters_of[row[0]]) for t, d in msubs], [plain(t, d, masters) for t, d in fs]
    diffs, x = [], 0
    grow = len(ours) - len(theirs)
    for t, item, rest in list(theirs):
        o = ours[x] if x < len(ours) else (b'', None, b'')
        if (t, item, rest) == o:
            x += 1
        elif grow < 0:
            diffs.append((t.decode(), item, '-')); grow += 1
        elif grow > 0 and x + 1 < len(ours) and ours[x + 1] == (t, item, rest):
            diffs.append((o[0].decode(), '+', o[1])); grow -= 1; x += 2
        else:
            if t != o[0]:
                fail('%s: the fields no longer line up' % name)
            if item is not None and rest != o[2]:
                fail('%s: more than the item changed in a %s' % (name, t.decode()))
            diffs.append((t.decode(), item, o[1])); x += 1
    if x != len(ours) or grow or diffs != CHANGES[name]:
        fail('%s: found %s, meant %s' % (name, diffs, CHANGES[name]))
    if any(o[1] and ':' in o[1] and int(o[1].split(':')[1], 16) >= 0x800 for o in ours):        # below 0x800: the engine's own, like the player
        fail('%s names something no file has' % name)
    done.add(name)
    print('  %s %-32s %s' % (typ.decode(), name, '; '.join('%s: %s -> %s' % d if d[1] else d[0] + ' changed' for d in diffs) or 'an exact copy'))
    if name in check_traits.TEXT_ONLY:
        check_traits.text(name, fs, check_traits.TEXT_ONLY[name], fail)
    elif name == 'TTWPreorderMenuQuest':
        a, o = esm.first(msubs, b'DATA'), esm.first(fs, b'DATA')
        if a[0] ^ o[0] != 1 or o[0] & 1 or a[1:] != o[1:]:
            fail('the bonus packs\' menu still starts with the game')
    elif name == 'NVDLC02DaturaHide':
        a, o = esm.first(msubs, b'EFIT'), esm.first(fs, b'EFIT')
        if struct.unpack_from('<III', a) != (1, 0, 60) or struct.unpack_from('<III', o) != (3, 0, 120) or a[12:] != o[12:]:
            fail('Datura Hide is not 3 points for 2 minutes in place of 1 for 1')
    elif typ == b'PERK':
        a, o = esm.first(msubs, b'DATA'), esm.first(fs, b'DATA')
        if bytes(a[:3]) + b'\0' + bytes(a[4:]) != o:
            fail('%s: something other than "can be taken" changed' % name)
meant = set(CHANGES) | set(check_traits.TRAITS) | check_traits.GLASSES | check_traits.NEW
if meant - done:
    fail('missing: %s' % sorted(meant - done))
if seen != count:
    fail('the header says %d, counted %d' % (count, seen))
print('RESULT: %s' % ('every check passed' if ok else 'FAILED'))
sys.exit(0 if ok else 1)
