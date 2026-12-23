# build_plugin.py -- writes "It Never Gets Old - Core Rules.esp", our own plugin for the core rules.   [ID FO-029 FO-030]
#
# What it carries (docs/core-rules.md section 10; everything else is the add-on's job, core-rules/):
#   - level cap 50;
#   - a skill book's own value 1 (Comprehension's perk adds 1: read 2026-12-22, entry point 11 "add 1");
#   - the same number of skill books for every skill, 32 (books_even.py; 16 records);
#   - skill points per level-up 6 (the setting; the engine's own sum is replaced by the add-on);
#   - Almost Perfect and No Weakness can no longer be taken; Intense Training can no longer be taken (the sum is 70 without it);
#   - eight traits that moved SPECIAL or skill points do something else, Educated's new text, Logan's Loophole and Tag! off the
#     list, the glasses, the bonus packs' menu off (traits.py; 23 records);
#   - Datura Hide protects 3 points for 2 minutes (chems.py; 1 record).
# NOT here any more (2026-12-22, F-513): "skills start at 0, SPECIAL hands out no skill points, no tag bonus". The 14
# skill bases, the two multipliers and the tag bonus are the sum EVERY non-player character is made from: with them at
# 0 a Raider read Guns 0 instead of 34. The add-on does it for the player alone now (its lever 8). Never put them back.
# How: settings are written as overrides where a master already has the record, as new records where only the engine
# knows the name (the game matches settings by name). The three perks are TTW's own records copied whole with one
# byte changed, so the master list is TTW's own list + TTW itself and every id inside the copies stays valid.
# Nothing downloaded is edited. Needs no running game. Read the result back with check_plugin.py.
#
#   python build_plugin.py [out folder]     default: build/ beside the repo's tools (not committed: the .esp is built)
import os, struct, sys
import books_even
import esm
import chems
import traits

NAME = 'It Never Gets Old - Core Rules.esp'
AUTHOR = b'It Never Gets Old\0'
DESC = (b'Core rules: level cap 50, a skill book teaches 1, 32 books for every skill, eight traits changed, five perks off the list. '
        b'Everything else is the add-on ngo_core_rules.dll, which this needs.\0')
HEDR_VERSION = 1.34
FIRST_NEW_ID = 0x800

LEVEL_CAP = 50
SKILL_POINTS_PER_LEVEL = 6
SETTINGS = [('iMaxCharacterLevel', LEVEL_CAP), ('iLevelUpSkillPointsBase', SKILL_POINTS_PER_LEVEL), ('fBookPerkBonus', 1.0)]
NEVER = ('fAVD',)       # settings whose names begin like this make every non-player character: never ours to change
if any(name.startswith(NEVER) for name, value in SETTINGS):
    sys.exit('a setting of the skill sum is in the list again: it would zero every non-player character (F-513)')
PERK_NOT_TAKEABLE = ['DLC03AlmostPerfect', 'DLC03NoWeakness', 'IntenseTraining']   # Intense Training: Tefa 2026-12-22 "if intense training not needed drop it"        # DATA byte 3 = playable
PERK_RANKS = {}                                                     # DATA byte 2 = ranks
BASE = 'taleoftwowastelands.esm'                                     # whose master list ours copies


def sub(t, d):
    return t + struct.pack('<H', len(d)) + d


def rec(typ, formid, body, flags=0, tail=b'\0' * 8):
    return typ + struct.pack('<III', len(body), flags, formid) + tail + body


def grup(label, recs):
    body = b''.join(recs)
    return b'GRUP' + struct.pack('<I', 24 + len(body)) + label + struct.pack('<III', 0, 0, 0) + body


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', '..', 'build')
    base_fid = next(f for f, (p, n) in esm.files.items() if n == BASE)
    masters_lower = esm.masters_of[base_fid]                 # TTW's masters + TTW itself
    proper = {n: os.path.basename(p) for p, n in esm.files.values()}
    ours = len(masters_lower)                                # our own index in our file

    def raw(key):
        return (masters_lower.index(key[0]) << 24) | key[1]

    next_id, gmst, report = FIRST_NEW_ID, [], []
    def new_id():
        nonlocal next_id
        next_id += 1
        return (ours << 24) | (next_id - 1)

    known = {}
    for key, (fid, typ, edid, full, off) in esm.winners(('GMST',)).items():
        known.setdefault(edid, []).append(key)
    for name, value in SETTINGS:
        data = struct.pack('<f', value) if name[0] == 'f' else struct.pack('<i', value)
        keys = [k for k in known.get(name, []) if k[0] in masters_lower]
        if not keys:
            keys = [None]
        for k in keys:
            if k is None:
                fid_raw = new_id()
                where = 'new'
            else:
                fid_raw = raw(k); where = 'override of ' + k[0]
            gmst.append(rec(b'GMST', fid_raw, sub(b'EDID', name.encode() + b'\0') + sub(b'DATA', data)))
            report.append('GMST %-28s = %-5s %08X (%s)' % (name, value, fid_raw, where))

    perks = []
    for key, (fid, typ, edid, full, off) in esm.winners(('PERK',)).items():
        if edid not in PERK_NOT_TAKEABLE and edid not in PERK_RANKS:
            continue
        if esm.files[fid][1] != BASE:
            sys.exit('%s is now won by %s, not %s: the master list has to follow' % (edid, esm.files[fid][1], BASE))
        flags, data = esm.raw_data(fid, off)
        tail = esm.blob(fid)[off + 16: off + 24]
        i, out, done = 0, b'', False
        while i + 6 <= len(data):
            t, s = struct.unpack_from('<4sH', data, i)
            d = data[i + 6: i + 6 + s]
            if t == b'DATA' and not done and s in (4, 5):
                b = bytearray(d)
                before = (b[2], b[3])
                if edid in PERK_NOT_TAKEABLE:
                    b[3] = 0
                if edid in PERK_RANKS:
                    b[2] = PERK_RANKS[edid]
                report.append('PERK %-28s ranks %d -> %d, takeable %d -> %d  %08X' %
                              (edid, before[0], b[2], before[1], b[3], raw(key)))
                d, done = bytes(b), True
            out += sub(t, d)
            i += 6 + s
        if not done or i != len(data):
            sys.exit('%s: could not find its DATA field, nothing written' % edid)
        perks.append(rec(b'PERK', raw(key), out, flags & ~0x40000, tail))
    if len(perks) != len(PERK_NOT_TAKEABLE) + len(PERK_RANKS):
        sys.exit('a perk is missing from the masters, nothing written')

    books, book_records, book_groups, book_report = books_even.make(masters_lower)
    more, more_report = traits.make(masters_lower, new_id)
    more[b'PERK'] = perks + more[b'PERK']
    more[b'GMST'] = gmst
    drinks, chem_report = chems.make(masters_lower)
    more.update(drinks)
    plain = sum(len(v) for v in more.values())
    count = plain + len(more) + book_records + book_groups                # every record + every group
    head = sub(b'HEDR', struct.pack('<fiI', HEDR_VERSION, count, next_id)) + sub(b'CNAM', AUTHOR) + sub(b'SNAM', DESC)
    for m in masters_lower:
        head += sub(b'MAST', proper[m].encode() + b'\0') + sub(b'DATA', b'\0' * 8)
    order = (b'GMST', b'ENCH', b'SPEL', b'CONT', b'NPC_', b'ALCH', b'LVLI', b'CELL', b'DIAL', b'QUST', b'FLST', b'PERK')        # the order the game's own files use
    if set(order) != set(books) | set(more):
        sys.exit('a group of records has no place in the file, nothing written')
    blob = rec(b'TES4', 0, head) + b''.join(books[t] if t in books else grup(t, more[t]) for t in order)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, NAME)
    with open(path, 'wb') as f:
        f.write(blob)
    print('\n'.join(report + book_report + more_report + chem_report))
    print('masters: ' + ', '.join(proper[m] for m in masters_lower))
    print('written: %s (%d bytes, %d records)' % (NAME, len(blob), plain + book_records))


main()
