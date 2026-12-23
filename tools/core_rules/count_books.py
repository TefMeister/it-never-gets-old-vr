# count_books.py -- how many books of each skill one playthrough can get, on every route, with our plugin read back in.  [ID FO-030]
#
#   python skill_books.py <books.json>                         first: every copy in the installed list (about 15 s)
#   python count_books.py <books.json> <path to our .esp>      exit 0 = every skill stands at TARGET on every route
#
# What does not count, and why: modding-notes/2026-12-22-reader-skill-book-reachability.md (rooms without a door, one book
# counted twice, homes that exclude each other). Our changes are read out of the .esp itself, not out of the script that
# made it. Everything here is read from files; nothing was seen in the game.
import itertools, json, struct, sys
from collections import Counter
import esm

TARGET = 32
NO_DOOR = ('TTWTestRoy', 'Vault101Demo', 'NVDLC01Toolbox')                    # developers' rooms, nobody gets in
COUNTED_TWICE = {'taleoftwowastelands.esm:079080'}                           # the same Vault 101 Barter book as the one TTW's script hands out
CAMP = {'fallout3.esm:045F2C', 'fallout3.esm:045F32'}                        # the overpass camp: most likely never appears in TTW
HOME = {'MegatonPlayerHouse': 'Megaton', 'Tenpenny03Player': 'Tenpenny'}
ATTACK = ('Tenpenny02Attack', 'Tenpenny03Attack')                            # only when the ghouls are let into the tower
IGNACIO = 'falloutnv.esm:0E42C4'                                             # one ending of HELIOS One only
TEST_BOX = 'TestQABooks'                                                     # one of every book, in the testers' room TestQAItems (no door)
CHILD = 'DerekPacion'                                                        # holds a book, cannot be killed: not sure, so it may not count
SKILL = {'BookSkillBarter': 'Barter', 'BookSkillEnergyWeapons': 'Energy Weapons', 'BookSkillExplosives': 'Explosives', 'BookSkillGuns': 'Guns',
         'BookSkillLockpicking': 'Lockpick', 'BookSkillMedicine': 'Medicine', 'BookSkillMelee': 'Melee Weapons', 'BookSkillRepair': 'Repair',
         'BookSkillScience': 'Science', 'BookSkillSneak': 'Sneak', 'BookSkillSpeech': 'Speech', 'BookSkillSurvival': 'Survival',
         'BookSkillUnarmed': 'Unarmed', 'FFUndeworldParadiseLostBook': 'Speech'}


def our_records(path):
    """{record: (type, fields)} of our plugin"""
    b = open(path, 'rb').read()
    masters, out = [], {}

    def walk(i, end):
        while i < end:
            t, s, fl, raw = struct.unpack_from('<4sIII', b, i)
            if t == b'GRUP':
                walk(i + 24, i + s); i += s; continue
            j, fs = i + 24, []
            while j < i + 24 + s:
                ft, n = struct.unpack_from('<4sH', b, j); fs.append((ft, b[j + 6: j + 6 + n])); j += 6 + n
            if t == b'TES4':
                masters.extend(d.split(b'\0')[0].decode().lower() for ft, d in fs if ft == b'MAST')
            elif raw >> 24 < len(masters):
                out['%s:%06X' % (masters[raw >> 24], raw & 0xFFFFFF)] = (t.decode(), fs)
            i += 24 + s
    walk(0, len(b))
    name = lambda raw: esm.name_of((masters[raw >> 24], raw & 0xFFFFFF)).split()[1]
    return out, name


books = json.load(open(sys.argv[1], encoding='utf-8'))
ours, name = our_records(sys.argv[2])
ids = lambda rec, tag: [(name(struct.unpack_from('<I', d)[0]), d) for t, d in ours[rec][1] if t == tag and struct.unpack_from('<I', d)[0] >= 0x800]

# where every container and person with a book stands (ours included: a container may get its first book from us)
holders = {u['rec'] for v in books.values() for u in v['uses'] if u['how'] in ('CONT', 'NPC_', 'CREA')} | {r for r, (t, fs) in ours.items() if t in ('CONT', 'NPC_')}
stands = Counter()
for h in holders:
    key, found = (h.split(':')[0], int(h.split(':')[1], 16)), set()
    for fid in esm.order:
        raw = esm.raw_in(fid, key)
        if raw is None or esm.files[fid][1] in esm.OURS:
            continue
        b, field = esm.blob(fid), b'NAME\x04\x00' + raw
        at = b.find(field)
        while at >= 0:                      # the placed thing this field belongs to starts a little before it
            start = max(b.rfind(t, max(0, at - 4096), at) for t in (b'REFR', b'ACHR', b'ACRE'))
            if start >= 0 and start + 24 + struct.unpack_from('<I', b, start + 4)[0] > at:
                found.add(esm.key_of(fid, struct.unpack_from('<I', b, start + 12)[0]))
            at = b.find(field, at + 1)
    for ref in found:                       # what counts is the last version of it: still this holder, not deleted
        fid, off = next(r for r in esm.con.execute('select file,offset from records where owner=? and local=? order by file desc', ref) if esm.files[r[0]][1] not in esm.OURS)
        _, flags, _, subs = esm.record(fid, off)
        stands[h] += not flags & 0x20 and esm.key_of(fid, struct.unpack('<I', esm.first(subs, b'NAME')[:4])[0]) == key
packed = esm.con.execute("select count(*) from records where type in ('REFR','ACHR','ACRE') and flags & 0x40000").fetchone()[0]
print('people and containers with a book: %d, placed %d times%s' % (len(holders), sum(stands.values()), '; !! %d placed things are packed and were not looked into' % packed if packed else ''))

copies, held = [], {}                       # (skill, condition or None); condition = (what, value) a playthrough must have
for v in books.values():
    skill = SKILL.get(v['edid'])
    for u in v['uses'] if skill else ():
        if u['how'] == 'placed':
            room = u['where'].split(' ')[0]
            if room in NO_DOOR or u['ref'] in COUNTED_TWICE:
                continue
            what = ids(u['ref'], b'NAME')[0][0] if u['ref'] in ours else v['edid']
            if what in SKILL:
                copies += [(SKILL[what], ('camp', True) if u['ref'] in CAMP else ('home', HOME[room]) if room in HOME else ('attack', True) if room in ATTACK else None)] * u['count']
        elif u['how'] in ('CONT', 'NPC_', 'CREA'):
            held.setdefault(u['rec'], (u['edid'], []))[1].extend([skill] * u['count'])
        elif u['how'] == 'INFO' and u['rec'] == IGNACIO:
            if IGNACIO not in ours or any(n in SKILL for n, d in ids(IGNACIO, b'SCRO')):
                copies.append((skill, ('helios', 'everyone')))
        elif u['how'] in ('RCPE', 'QUST', 'INFO', 'SCPT'):
            copies.append((skill, None))
for rec, (t, fs) in ours.items():
    if t in ('CONT', 'NPC_'):
        held[rec] = (esm.zstr(esm.first(fs, b'EDID')), [SKILL[n] for n, d in ids(rec, b'CNTO') if n in SKILL for _ in range(struct.unpack_from('<i', d, 4)[0])])
for rec, (edid, skills) in held.items():
    if edid == TEST_BOX:
        continue
    copies += [(s, ('child', True) if edid == CHILD else None) for s in skills] * stands[rec]

skills, bad = sorted(set(SKILL.values())), 0
print('%-34s %s' % ('route', ' '.join('%-5s' % s[:5] for s in skills)))
for camp, child in ((False, False), (True, True)):
    for home, attack, helios in itertools.product(('Megaton', 'Tenpenny'), (False, True), ('everyone', 'other')):
        route = dict(home=home, attack=attack, helios=helios, camp=camp, child=child)
        n = Counter(s for s, c in copies if c is None or route[c[0]] == c[1])
        if not camp:
            bad += sum(n[s] != TARGET for s in skills)
        print('%-34s %s' % ('%s%s%s%s' % (home, ', ghouls let in' if attack else '', ', HELIOS all' if helios == 'everyone' else '', ' +camp' if camp else ''), ' '.join('%-5d' % n[s] for s in skills)))
print('the Honest Hearts crates can still hold a skill book:', 'honesthearts.esm:00E921' not in ours or
      any(name(struct.unpack_from('<I', d, 4)[0]).startswith(('BookSkill', 'SublistSkillBooks')) for t, d in ours['honesthearts.esm:00E921'][1] if t == b'LVLO'))
print('RESULT:', 'every skill has %d books on every route (the camp not counted)' % TARGET if not bad else '%d numbers are not %d' % (bad, TARGET))
sys.exit(1 if bad else 0)
