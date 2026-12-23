# traits.py -- the eight changed traits, two perks off the list, the glasses, and the bonus packs' menu.   [ID FO-029 FO-035 FO-038 FO-040]
#
# Makes the records build_plugin.py puts into "It Never Gets Old - Core Rules.esp". Decided by Tefa 2026-12-23 ("yes to all"),
# docs/traits-and-kit-proposal.md parts 1 to 4. The numbers stand in TRAITS below, and only there.
#
# How: a trait keeps its id, name and picture; its needs and its old steps go, new steps and a new text come. Every step is
# one that perks of this list already use, with the same number of things it is told about (TOLD, read off those perks:
# perk_reach.py effects). The two perks off the list and the menu quest are the winning records with one byte changed.
# Nine effects of glasses gave Perception to whoever has Four Eyes. Perception is a fixed budget now, so that line asks for a
# second rank nobody can have: the glasses then do what they do today for a player without the trait. The "headgear" one
# has a second line, +1 Perception without the trait: that one is now for everybody.
# The add-on hands out Educated's points (core-rules/ngo_perk_page.cpp); here it only gets its new text.
# NOTE Here and Now ("a level at once") hands out the missing experience; at night an Early Bird gets a tenth less of it.
import struct
import esm

NV, OWB, TTW = 'falloutnv.esm', 'oldworldblues.esm', 'taleoftwowastelands.esm'
FOUR_EYES, GAME_HOUR, MORE_CARRY = (NV, 0x135EC4), (NV, 0x000038), (NV, 0x031023)      # the last: "Increased Carry Weight"
CARRY_WEIGHT, CARRIED_NOW = 13, 46
OFF_THE_LIST = [('Tag', (NV, 0x031DBD)), ('NVDLC03TraitLogansLoophole', (OWB, 0x01276E))]
PACK_MENU = ('TTWPreorderMenuQuest', (TTW, 0x001BE7))
GLASSES_TOO = [(TTW, 0x079056), (TTW, 0x079057)]        # the two night vision goggles: worn on the eyes, no effect of their own
GLASSES_EFFECTS = 9                                     # how many effects ask for Four Eyes; another number = look again

IS, NOT, LESS, ATLEAST, OR = 0x00, 0x20, 0x80, 0x60, 0x01
VALUE, GLOBAL, WEARS, INDOORS, HEALTH_SHARE, HAS_PERK = 14, 74, 182, 300, 431, 449
NAMES_A_RECORD = (WEARS, GLOBAL, HAS_PERK)
DAMAGE, LIMB_DAMAGE, EXPERIENCE, PRICE, SPREAD, RELOAD, RUN = 0, 6, 9, 17, 34, 37, 42
TOLD = {DAMAGE: 3, LIMB_DAMAGE: 3, EXPERIENCE: 1, PRICE: 2, SPREAD: 2, RELOAD: 2, RUN: 1}

GLASSES, HOARDER_CARRY = 'NGOGlassesList', 'NGOTraitHoarderCarry'       # our own two records
# trait -> (its record, the text, [(step, times, [(compare, value, question, about), ...]) ...], abilities)
TRAITS = {
    'SmallFrame': ((NV, 0x135EC6),
        "Due to your small size you run 10% faster, but your limbs are crippled 25% more easily.",
        [(RUN, 1.10, []), (LIMB_DAMAGE, 1.25, [])], []),
    'FourEyes': (FOUR_EYES,
        "While wearing any type of glasses, your shots spread 10% less. Without glasses, they spread 10% more.",
        [(SPREAD, 0.90, [(IS, 1, WEARS, GLASSES)]), (SPREAD, 1.10, [(NOT, 1, WEARS, GLASSES)])], []),
    'GoodNatured': ((NV, 0x137AFE),
        "You're Good Natured at heart, more prone to solving problems with your mind than violence. Everything you buy costs "
        "10% less, but you do 5% less damage.",
        [(PRICE, 0.90, []), (DAMAGE, 0.95, [])], []),
    'NVDLC03TraitSkilled': ((OWB, 0x012B86),
        "You're skilled, but not experienced. You reload 15% faster, but you suffer -10% from experience gained from now on.",
        [(RELOAD, 1.15, []), (EXPERIENCE, 0.90, [])], []),
    'NVDLC03TraitClaustrophobia': ((OWB, 0x0133AE),
        "You have a fear of enclosed spaces (probably because of the mutants that live there). You do 10% more damage when "
        "outside, but 10% less when indoors.",
        [(DAMAGE, 1.10, [(IS, 0, INDOORS, None)]), (DAMAGE, 0.90, [(IS, 1, INDOORS, None)])], []),
    'NVDLC03TraitEarlyBird': ((OWB, 0x012767),
        "Hey early risers! You gain 20% more experience from 6 am to 12 pm, but 10% less from 6 pm to 6 am when you're not "
        "at your best.",
        [(EXPERIENCE, 1.20, [(ATLEAST, 6, GLOBAL, GAME_HOUR), (LESS, 12, GLOBAL, GAME_HOUR)]),
         (EXPERIENCE, 0.90, [(ATLEAST | OR, 18, GLOBAL, GAME_HOUR), (LESS, 6, GLOBAL, GAME_HOUR)])], []),
    'NVDLC03TraitHoarder': ((OWB, 0x01276D),
        "You gain +25 lbs. to your carrying capacity, but you do 10% less damage any time you are carrying less than 100 pounds.",
        [(DAMAGE, 0.90, [(LESS, 100, VALUE, CARRIED_NOW)])], [HOARDER_CARRY]),
    'NVDLC03TraitHotBlooded': ((OWB, 0x01276B),
        "When your health drops below 50% you do 15% more damage, but your shots spread 20% more.",
        [(DAMAGE, 1.15, [(LESS, 0.5, HEALTH_SHARE, None)]), (SPREAD, 1.20, [(LESS, 0.5, HEALTH_SHARE, None)])], []),
}
NEW_TEXT = {        # the winning record with only its text changed
    'Educated': ((NV, 0x031DD8), "With the Educated perk, you gain 1 extra skill point every time you advance in level, until it has "
                                 "given 23 of them. Take it by level 27, or the last ones are lost."),
}


def sub(t, d):
    return t + struct.pack('<H', len(d)) + d


class Maker:
    """builds our records; raw() numbers an id the way our own file does, new() gives out an id of our own"""

    def __init__(self, masters, new_id):
        self.masters, self.new, self.report, self.mine = masters, new_id, [], {}
        self.wins = esm.winners(('PERK', 'ENCH', 'ARMO', 'QUST'))

    def raw(self, key):
        return self.mine[key] if isinstance(key, str) else (self.masters.index(key[0]) << 24) | key[1]

    def record(self, typ, formid, subs, flags=0, tail=b'\0' * 8):
        body = b''.join(sub(t, d) for t, d in subs)
        return typ + struct.pack('<III', len(body), flags & ~0x40000, formid) + tail + body

    def winning(self, key, name, ids=True):
        """-> (fields, flags, tail) of the winning record, the ids inside it re-numbered for our file (ids=False: left alone)"""
        fid, typ, edid, full, off = self.wins[key]
        if edid != name:
            raise SystemExit('%s is now called %s' % (name, edid))
        _, flags, _, subs = esm.record(fid, off)
        out, before = [], b''
        for t, d in subs:
            at = {b'EFID': 0, b'SCRI': 0}.get(t)
            if t == b'CTDA' and struct.unpack_from('<I', d, 8)[0] in NAMES_A_RECORD:
                at = 12
            elif t == b'DATA' and before[:1] in (b'\0', b'\1'):             # a perk's step that names a quest or an ability
                at = 0
            before = d if t == b'PRKE' else b''
            if ids and at is not None:
                it = esm.key_of(fid, struct.unpack_from('<I', d, at)[0])
                if it[0] not in self.masters:
                    raise SystemExit('%s points at %s:%06X, which our file cannot name' % ((name,) + it))
                d = d[:at] + struct.pack('<I', self.raw(it)) + d[at + 4:]
            out.append((t, d))
        return out, flags, esm.blob(fid)[off + 16: off + 24]

    def condition(self, compare, value, question, about):
        about = 0 if about is None else about if isinstance(about, int) else self.raw(about)
        return b'CTDA', struct.pack('<IfIIIII', compare, value, question, about, 0, 0, 0)

    def trait(self, name):
        key, text, steps, abilities = TRAITS[name]
        subs, flags, tail = self.winning(key, name, ids=False)               # nothing with an id in it is kept
        keep = {t: d for t, d in subs if t in (b'EDID', b'FULL', b'ICON', b'MICO')}
        data = next(d for t, d in subs if t == b'DATA')
        if data[0] != 1 or data[3] != 1:
            raise SystemExit('%s is no longer a trait you can take' % name)
        out = [(b'EDID', keep[b'EDID']), (b'FULL', keep[b'FULL']), (b'DESC', text.encode('cp1252') + b'\0')]
        out += [(t, keep[t]) for t in (b'ICON', b'MICO') if t in keep] + [(b'DATA', data)]
        for a in abilities:
            out += [(b'PRKE', b'\1\0\0'), (b'DATA', struct.pack('<I', self.raw(a))), (b'PRKF', b'')]
        for step, times, asks in steps:
            out += [(b'PRKE', b'\2\0\0'), (b'DATA', bytes((step, 3, TOLD[step])))]                  # 3 = multiply
            if asks:
                out += [(b'PRKC', b'\0')] + [self.condition(*a) for a in asks]                       # 0 = asked about the trait's owner
            out += [(b'EPFT', b'\1'), (b'EPFD', struct.pack('<f', times)), (b'PRKF', b'')]
        self.report.append('PERK %-28s %d new steps, new text' % (name, len(steps) + len(abilities)))
        return self.record(b'PERK', self.raw(key), out, flags, tail)

    def text(self, name):
        key, text = NEW_TEXT[name]
        subs, flags, tail = self.winning(key, name)
        self.report.append('PERK %-28s new text' % name)
        return self.record(b'PERK', self.raw(key), [(t, text.encode('cp1252') + b'\0' if t == b'DESC' else d) for t, d in subs], flags, tail)

    def one_byte(self, typ, name, key, at, before, after, what):
        """the winning record with one byte of its first DATA changed"""
        subs, flags, tail = self.winning(key, name)
        i = next(i for i, (t, d) in enumerate(subs) if t == b'DATA')
        d = subs[i][1]
        if d[at] != before:
            raise SystemExit('%s: byte %d of its DATA is %02X, expected %02X' % (name, at, d[at], before))
        subs[i] = (b'DATA', d[:at] + bytes((after,)) + d[at + 1:])
        self.report.append('%s %-28s %s' % (typ.decode(), name, what))
        return self.record(typ, self.raw(key), subs, flags, tail)

    def glasses(self):
        """-> (the effects of glasses without Four Eyes' Perception, the keys of every pair of glasses)"""
        effects, asking = [], struct.pack('<I', self.raw(FOUR_EYES))
        for key, (fid, typ, edid, full, off) in sorted(self.wins.items()):
            if typ != 'ENCH' or not any(t == b'CTDA' and struct.unpack_from('<I', d, 8)[0] == HAS_PERK and
                                        esm.key_of(fid, struct.unpack_from('<I', d, 12)[0]) == FOUR_EYES for t, d in esm.record(fid, off)[3]):
                continue
            subs, flags, tail = self.winning(key, edid)
            for i, (t, d) in enumerate(subs):
                if t == b'CTDA' and struct.unpack_from('<I', d, 8)[0] == HAS_PERK and d[12:16] == asking:
                    compare, value = struct.unpack_from('<If', d)
                    if (compare, value) == (IS, 1):
                        new = struct.pack('<If', IS, 2)                      # "has the second rank": never
                    elif (compare, value) == (IS, 0):
                        new = struct.pack('<If', ATLEAST, 0)                 # "with or without it": always
                    else:
                        raise SystemExit('%s asks for Four Eyes in a new way' % edid)
                    subs[i] = (t, new + d[8:])
            effects.append((key, self.record(b'ENCH', self.raw(key), subs, flags, tail)))
            self.report.append('ENCH %-28s no Perception from Four Eyes any more' % edid)
        if len(effects) != GLASSES_EFFECTS:
            raise SystemExit('%d effects ask for Four Eyes, expected %d' % (len(effects), GLASSES_EFFECTS))
        worn, theirs = [], {k for k, _ in effects}
        for key, (fid, typ, edid, full, off) in sorted(self.wins.items()):
            if typ != 'ARMO':
                continue
            subs = esm.record(fid, off)[3]
            effect, body = esm.first(subs, b'EITM'), esm.first(subs, b'BMDT')
            if key in GLASSES_TOO or effect and esm.key_of(fid, struct.unpack('<I', effect)[0]) in theirs:
                if body[4] & 0x40:                                           # cannot be worn by the player
                    continue
                if key[0] not in self.masters:
                    raise SystemExit('%s are glasses from a file ours cannot name' % edid)
                worn.append(key)
        return [r for _, r in effects], worn


def make(masters, new_id):
    """-> ({group label: [records]}, report lines). new_id() gives out the next id of our own"""
    m = Maker(masters, new_id)
    m.mine = {GLASSES: new_id(), HOARDER_CARRY: new_id()}
    effects, worn = m.glasses()
    carry = m.record(b'SPEL', m.raw(HOARDER_CARRY), [
        (b'EDID', HOARDER_CARRY.encode() + b'\0'), (b'FULL', b'Hoarder\0'), (b'SPIT', struct.pack('<IIII', 4, 0, 0, 0)),      # 4 = an ability
        (b'EFID', struct.pack('<I', m.raw(MORE_CARRY))), (b'EFIT', struct.pack('<IIIIi', 25, 0, 0, 0, CARRY_WEIGHT))])
    m.report.append('SPEL %-28s +25 to carry (new)' % HOARDER_CARRY)
    m.report.append('FLST %-28s %d pairs of glasses and goggles (new)' % (GLASSES, len(worn)))
    perks = [m.trait(n) for n in TRAITS] + [m.text(n) for n in NEW_TEXT]
    perks += [m.one_byte(b'PERK', n, k, 3, 1, 0, 'can no longer be taken') for n, k in OFF_THE_LIST]
    return {b'ENCH': effects, b'SPEL': [carry], b'PERK': perks,
            b'QUST': [m.one_byte(b'QUST', *PACK_MENU, 0, 0x11, 0x10, 'no longer starts with the game: the four bonus packs are gone')],
            b'FLST': [m.record(b'FLST', m.raw(GLASSES), [(b'EDID', GLASSES.encode() + b'\0')] + [(b'LNAM', struct.pack('<I', m.raw(k))) for k in worn])]}, m.report
