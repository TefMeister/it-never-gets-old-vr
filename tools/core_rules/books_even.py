# books_even.py -- the same number of skill books for every skill: 32, on every route.   [ID FO-030]
#
# Makes the records build_plugin.py puts into "It Never Gets Old - Core Rules.esp". Tefa 2026-12-23: "even out the skill
# books: the same number for every skill". Why these copies: engine-research/2026-12-22-reader/2026-12-22-reader-skill-books-
# same-number-per-skill.md. The count afterwards: count_books.py.
#
# How: no new object is placed in the world (nothing can float or sit inside a wall). A copy that only some players can
# reach becomes something that teaches nothing; the skill gets its copy back in a container every player can reach.
# Each record is the winning record copied whole with only the item changed. Nothing downloaded is edited.
# NOT touched: the two copies in the overpass camp (FFEnclaveCamp38: Barter, Melee Weapons). They most likely never appear in
# TTW; they lie outdoors, and changing them would mean carrying a copy of the whole wasteland's record. One look in the game
# decides (board, FO-030); if they do appear, those two skills stand at 33.
import struct
import esm

NV, DC, HH = 'falloutnv.esm', 'fallout3.esm', 'honesthearts.esm'
BARTER, ENERGY, MELEE, SCIENCE, SPEECH, SNEAK, SURVIVAL = ((NV, i) for i in (0x034042, 0x034041, 0x034040, 0x03403C, 0x034044, 0x034045, 0x160227))
PLAIN_BOOK = (NV, 0x0FC9C0)              # "Pre-War Book", a plain one (not the kind the Arlington library buys)
SCIENCE_MAGAZINE, MELEE_MAGAZINE = (NV, 0x0EC4B1), (NV, 0x0EC4AA)      # Programmer's Digest, Taeles of Chivalrie: for a minute, nothing for good

# containers: (EditorID, record, book taken out or None, book put in)
CONTAINERS = [
    ('ScavengerBarnFootlocker',      (NV, 0x04588F), SNEAK, SURVIVAL),
    ('NukaColaPlant01FilingCabinet', (NV, 0x04F52B), SNEAK, SPEECH),
    ('MailboxDestroyedGuns',         (NV, 0x070BA7), None, BARTER),    # the gas station's mailbox
    ('FFWaste04DriversFootlocker',   (NV, 0x01DD0B), None, BARTER),
    ('MailboxDestroyedUnarmed',      (NV, 0x070BA6), None, MELEE),     # Springvale's mailbox
    ('DClawFootlocker01',            (NV, 0x0C3293), None, MELEE),
]
# lying copies: (placed copy, its room, what it was, what it becomes)
PLACED = [
    ((DC, 0x094570), (DC, 0x0170E7), SCIENCE, ENERGY),        # Tenpenny suite's science theme: the same book as in the Megaton house
    ((DC, 0x04BDFC), (DC, 0x02263D), BARTER, PLAIN_BOOK),     # Tenpenny Tower as it is during the ghouls' attack: that route only
    ((DC, 0x04DDA0), (DC, 0x02263E), SPEECH, PLAIN_BOOK),
]
DEREK = (DC, 0x031EC7)                                        # a child who cannot be killed held a Grognak
IGNACIO_TOPIC, IGNACIO_LINE = (NV, 0x0E42BF), (NV, 0x0E42C4)  # his Science book: one of the HELIOS One endings only
CRATE_LIST, CRATE_BOOKS = (HH, 0x00E921), (NV, 0x0389AE)      # Honest Hearts workbench crates: books by pure luck
RECORDS = len(CONTAINERS) + 2 * len(PLACED) + 1 + 1 + 2       # what build_plugin.py must end up adding


class Copier:
    def __init__(self, masters):
        self.masters, self.report, self.count = masters, [], 0
        self.wins = {}
        for owner, local in {k for _, k, _, _ in CONTAINERS} | {k for r in PLACED for k in r[:2]} | {DEREK, IGNACIO_TOPIC, IGNACIO_LINE, CRATE_LIST}:
            rows = esm.con.execute('select file,type,offset from records where owner=? and local=? order by file desc', (owner, local))
            self.wins[(owner, local)] = next(r for r in rows if esm.files[r[0]][1] not in esm.OURS)

    def raw(self, key):
        return (self.masters.index(key[0]) << 24) | key[1]

    def copy(self, key, change):
        """the winning record with change(fields) applied; ids are re-numbered when its file counts its masters differently"""
        fid, typ, off = self.wins[key]
        _, flags, _, subs = esm.record(fid, off)
        theirs = esm.masters_of[fid]
        if theirs != self.masters[:len(theirs)]:
            if typ != 'LVLI':
                raise SystemExit('%s:%06X (%s): its file numbers its masters differently, only lists are re-numbered here' % (key + (typ,)))
            subs = [(t, d[:4] + struct.pack('<I', self.raw(esm.key_of(fid, struct.unpack_from('<I', d, 4)[0]))) + d[8:]) if t == b'LVLO' else
                    (t, self.plain_condition(d)) if t == b'COED' else (t, d) for t, d in subs]
        body = b''.join(t + struct.pack('<H', len(d)) + d for t, d in change(subs))
        self.count += 1
        tail = esm.blob(fid)[off + 16: off + 24]
        return typ.encode() + struct.pack('<III', len(body), flags & ~0x40000, self.raw(key)) + tail + body

    @staticmethod
    def plain_condition(d):
        if d[:8] != b'\0' * 8:
            raise SystemExit('a list entry has an owner: its id would need re-numbering')
        return d

    def swap(self, tag, old, new, times=1):
        """change(fields): the 4 id bytes at the front of the one field that names `old`"""
        a, b = struct.pack('<I', self.raw(old)), struct.pack('<I', self.raw(new))

        def change(subs):
            at = [i for i, (t, d) in enumerate(subs) if t == tag and d[:4] == a]
            if len(at) != times:
                raise SystemExit('expected %d field(s) %s naming %s, found %d' % (times, tag.decode(), esm.name_of(old), len(at)))
            return [(t, b + d[4:]) if i in at else (t, d) for i, (t, d) in enumerate(subs)]
        return change

    def add(self, item):
        """change(fields): one more of `item`, after the last thing the container holds"""
        def change(subs):
            last = max(i for i, (t, d) in enumerate(subs) if t in (b'CNTO', b'COED'))
            return subs[:last + 1] + [(b'CNTO', struct.pack('<Ii', self.raw(item), 1))] + subs[last + 1:]
        return change


def grup(label, kind, body):
    return b'GRUP' + struct.pack('<I', 24 + len(body)) + label + struct.pack('<iII', kind, 0, 0) + body


def make(masters):
    """-> ({top group label: bytes}, how many records, how many groups, report lines)"""
    c, same = Copier(masters), lambda subs: subs
    name = lambda key: esm.name_of(key).split('"')[1]
    conts = b''
    for edid, key, old, new in CONTAINERS:
        conts += c.copy(key, c.swap(b'CNTO', old, new) if old else c.add(new))
        c.report.append('CONT %-28s %s' % (edid, '%s -> %s' % (name(old), name(new)) if old else '+ ' + name(new)))
    out = {b'CONT': grup(b'CONT', 0, conts), b'NPC_': grup(b'NPC_', 0, c.copy(DEREK, c.swap(b'CNTO', MELEE, MELEE_MAGAZINE)))}

    def no_books(subs):
        gone = {struct.pack('<I', c.raw(k)) for k in (CRATE_BOOKS, SCIENCE)}
        at = [i for i, (t, d) in enumerate(subs) if t == b'LVLO' and d[4:8] in gone]
        if len(at) != 2 or any(i + 1 < len(subs) and subs[i + 1][0] == b'COED' for i in at):
            raise SystemExit('the crate list no longer has exactly two plain book entries')
        return [s for i, s in enumerate(subs) if i not in at]
    out[b'LVLI'] = grup(b'LVLI', 0, c.copy(CRATE_LIST, no_books))
    groups, blocks = 3, {}
    for ref, room, old, new in PLACED:
        label = struct.pack('<I', c.raw(room))
        cell = c.copy(room, same) + grup(label, 6, grup(label, 9, c.copy(ref, c.swap(b'NAME', old, new))))      # 9: not persistent, checked below
        if esm.record(c.wins[ref][0], c.wins[ref][2])[1] & 0x400:
            raise SystemExit('%06X is persistent now: it belongs in the other child group' % ref[1])
        # rooms are filed by the last two decimal digits of their id
        blocks.setdefault(room[1] % 10, {}).setdefault(room[1] // 10 % 10, []).append(cell)
        groups += 2
        c.report.append('REFR %06X in %-15s %s -> %s' % (ref[1], esm.name_of(room).split()[1], name(old), name(new)))
    body = b''
    for block, subblocks in sorted(blocks.items()):
        body += grup(struct.pack('<i', block), 2, b''.join(grup(struct.pack('<i', s), 3, b''.join(cells)) for s, cells in sorted(subblocks.items())))
        groups += 1 + len(subblocks)
    out[b'CELL'] = grup(b'CELL', 0, body)

    def ignacio(subs):
        subs, n = c.swap(b'SCRO', SCIENCE, SCIENCE_MAGAZINE)(subs), 0
        for i, (t, d) in enumerate(subs):
            if t == b'SCTX' and b'BookSkillScience' in d:          # the script's text says the same as its item list
                subs[i], n = (t, d.replace(b'BookSkillScience', b'MagazineNVScience')), n + 1
        if n != 1:
            raise SystemExit('Ignacio\'s script text is not what it was')
        return subs
    out[b'DIAL'] = grup(b'DIAL', 0, c.copy(IGNACIO_TOPIC, same) + grup(struct.pack('<I', c.raw(IGNACIO_TOPIC)), 7, c.copy(IGNACIO_LINE, ignacio)))
    groups += 3                                                     # CELL, DIAL and the topic's own
    c.report += ['NPC_ DerekPacion                  %s -> %s' % (name(MELEE), name(MELEE_MAGAZINE)),
                 'INFO Ignacio Rivas, HELIOS One    %s -> %s' % (name(SCIENCE), name(SCIENCE_MAGAZINE)),
                 'LVLI Honest Hearts crate list     two book entries taken out']
    if c.count != RECORDS:
        raise SystemExit('made %d records, meant %d' % (c.count, RECORDS))
    return out, c.count, groups, c.report
