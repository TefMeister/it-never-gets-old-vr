# check_traits.py -- reads the changed traits, the glasses and our own new records back for check_plugin.py, on its own.
#
# It does not import the maker (traits.py). What must be there is written down here a second time, in words, from the decided
# table (docs/traits-and-kit-proposal.md part 1), and each record is decoded field by field into the same words. [ID FO-029]
import functools
import struct
import esm

STEP = {0: 'damage', 6: 'limb damage', 9: 'experience', 17: 'buying price', 34: 'spread', 37: 'reload speed', 42: 'run speed'}
ASK = {14: 'value', 74: 'global', 182: 'wears', 300: 'indoors', 431: 'health share', 449: 'has perk'}
HOW = {0: '==', 1: '!=', 2: '>', 3: '>=', 4: '<', 5: '<='}
SAME_STEP_IN = {0: 'NVDLC03TraitHotBlooded', 6: 'SmallFrame', 9: 'NVDLC03TraitSkilled', 17: 'MasterTrader', 34: 'TriggerDiscipline', 37: 'RapidReload',
                42: 'TravelLight'}              # a perk of the masters that uses the step: told about the same things

TRAITS = {
    'SmallFrame': (['run speed x1.1', 'limb damage x1.25'], ['10% faster', '25% more easily']),
    'FourEyes': (['spread x0.9 if wears NGOGlassesList == 1', 'spread x1.1 if wears NGOGlassesList != 1'], ['10% less', '10% more']),
    'GoodNatured': (['buying price x0.9', 'damage x0.95'], ['costs 10% less', '5% less damage']),
    'NVDLC03TraitSkilled': (['reload speed x1.15', 'experience x0.9'], ['15% faster', '-10% from experience']),
    'NVDLC03TraitClaustrophobia': (['damage x1.1 if indoors == 0', 'damage x0.9 if indoors == 1'], ['10% more damage when outside', '10% less when indoors']),
    'NVDLC03TraitEarlyBird': (['experience x1.2 if global GameHour >= 6 and global GameHour < 12',
                               'experience x0.9 if global GameHour >= 18 or global GameHour < 6'], ['20% more experience from 6 am to 12 pm', '10% less from 6 pm to 6 am']),
    'NVDLC03TraitHoarder': (['ability NGOTraitHoarderCarry', 'damage x0.9 if value 46 < 100'], ['+25 lbs', '10% less damage', 'less than 100 pounds']),
    'NVDLC03TraitHotBlooded': (['damage x1.15 if health share 0 < 0.5', 'spread x1.2 if health share 0 < 0.5'], ['below 50%', '15% more damage', 'spread 20% more']),
}
TEXT_ONLY = {'Educated': ['1 extra skill point', 'given 23', 'level 27']}
GLASSES = {'EnchFourEyesGlasses', 'EnchFourEyesHat', 'EnchClothingLuckyShades', 'DLC03LagBoltsShadesEffect', 'DLC04EnchClothingDesmondGlasses',
           'DLC04EnchClothingLabGoggles', 'NVDLC03ScienceGlassesOE', 'NVDLC03MadScienceGlassesOE', 'NVDLC03LobotomiteGogglesOE'}
NEW = {'NGOTraitHoarderCarry', 'NGOGlassesList'}
MOVES_POINTS = set(range(5, 12)) | set(range(32, 46))        # SPECIAL and skills: no trait step or ability of ours may touch them


def names(raw, masters, mine):
    """the name of the record a raw id in our file means"""
    if raw >> 24 >= len(masters):
        return mine.get(raw, 'ours %06X?' % (raw & 0xFFFFFF))
    return esm.name_of((masters[raw >> 24], raw & 0xFFFFFF)).split(' ')[1]


def ask(d, masters, mine):
    how, value, fn, about, _, on, _ = struct.unpack('<IfIIIII', d)
    if on or how & 0x1E:
        return 'asks about somebody else'
    if fn in (74, 182, 449):
        about = names(about, masters, mine)
    return '%s%s %s %g' % (ASK.get(fn, 'f%d' % fn), '' if fn == 300 else ' %s' % about, HOW[how >> 5], value), how & 1


def steps(fs, masters, mine):
    """a perk's steps in words; the number of things each step is told about comes along"""
    out, told, i = [], {}, 0
    while i < len(fs):
        t, d = fs[i]; i += 1
        if t != b'PRKE':
            continue
        kind, data = d[0], fs[i][1]
        if kind == 1:
            out.append('ability ' + names(struct.unpack('<I', data)[0], masters, mine))
            continue
        step, how, told[data[0]] = data
        asks, link, times = '', ' if ', None
        while fs[i][0] != b'PRKF':
            t, d = fs[i]; i += 1
            if t == b'PRKC' and d != b'\0':
                asks += ' (asked about thing %d)' % d[0]
            elif t == b'CTDA':
                text, either = ask(d, masters, mine)
                asks += link + text
                link = ' or ' if either else ' and '
            elif t == b'EPFD':
                times = struct.unpack('<f', d)[0]
        out.append('%s %s%g%s' % (STEP.get(step, step), {3: 'x', 2: '+', 1: '='}.get(how, '?'), times, asks))
    return out, told


def trait(name, ours, theirs, masters, mine, fail):
    """ours, theirs: fields. Everything but the needs, the text and the steps must be the master's own"""
    want, said = TRAITS[name]
    got, told = steps(ours, masters, mine)
    if got != want:
        fail('%s does %s, meant %s' % (name, got, want))
    for step, n in told.items():
        if n != told_elsewhere(step):
            fail('%s: the step "%s" is told about %d things, elsewhere about %d' % (name, STEP[step], n, told_elsewhere(step)))
    first = ours.index(next(x for x in ours if x[0] == b'PRKE'))
    if any(t == b'CTDA' for t, d in ours[:first]):
        fail('%s still asks for something before it can be taken' % name)
    for t in (b'EDID', b'FULL', b'ICON', b'DATA'):
        if esm.first(ours, t) != esm.first(theirs, t):
            fail('%s: its %s changed' % (name, t.decode()))
    text(name, ours, said, fail)
    return '; '.join(got)


@functools.lru_cache(None)
def told_elsewhere(step):
    row = next(v for v in esm.winners(('PERK',)).values() if v[2] == SAME_STEP_IN[step])
    return next(fs[2] for (t, p), (t2, fs) in pairs(esm.record(row[0], row[4])[3]) if t == b'PRKE' and p[0] == 2 and fs[0] == step)


def pairs(subs):
    return zip(subs, subs[1:])


def text(name, ours, said, fail):
    words = esm.zstr(esm.first(ours, b'DESC'))
    for s in said:
        if s not in words:
            fail('%s: its text does not say "%s"' % (name, s))
    if any(w in words for w in ('PER', 'AGL', 'attributes', 'S.P.E.C.I.A.L', 'every skill')):
        fail('%s: its text still speaks of points' % name)


def glasses(name, ours, theirs, fail):
    """only what asks for Four Eyes may differ, and nobody may get anything from the trait"""
    n = 0
    for (t, o), (t2, m) in zip(ours, theirs):
        if t != b'CTDA' or struct.unpack_from('<I', m, 8)[0] != 449:
            continue
        n += 1
        how, value = struct.unpack_from('<If', o)
        gives = [v for v in (0, 1) if (v == value if how == 0 else v >= value)] if how in (0, 0x60) else 'a comparison nobody meant'
        if gives != ([] if struct.unpack_from('<f', m, 4)[0] == 1 else [0, 1]):
            fail('%s: its line for Four Eyes works for %s' % (name, gives))
        if o[8:] != m[8:]:
            fail('%s: more than the question changed' % name)
    if not n:
        fail('%s does not ask for Four Eyes' % name)


def new(typ, name, fs, masters, fail):
    if name not in NEW:
        fail('%s is a new record nobody meant' % name)
        return ''
    if typ == b'SPEL':
        lines = [(names(struct.unpack('<I', e)[0], masters, {}), struct.unpack('<IIIIi', d)) for (t, e), (t2, d) in pairs(fs) if t == b'EFID']
        if lines != [('IncreaseCarryWeight', (25, 0, 0, 0, 13))] or struct.unpack_from('<I', esm.first(fs, b'SPIT'))[0] != 4:
            fail('%s is not an ability that gives 25 to carry' % name)
        return '+25 to carry'
    worn = [struct.unpack('<I', d)[0] for t, d in fs if t == b'LNAM']
    keys = {(masters[r >> 24], r & 0xFFFFFF) for r in worn}
    armor = esm.winners(('ARMO', 'ENCH'))
    asked = {k for k, v in armor.items() if v[1] == 'ENCH' and v[2] in GLASSES}
    for k in keys:
        fid, t, edid, full, off = armor.get(k, (0, '', '', '', 0))
        e = t == 'ARMO' and esm.first(esm.record(fid, off)[3], b'EITM')
        if t != 'ARMO' or 'NightVisionGoggles' not in edid and (not e or esm.key_of(fid, struct.unpack('<I', e)[0]) not in asked):
            fail('%s in the list of glasses are no glasses' % (edid or k,))
    left = [v[2] for k, v in armor.items() if v[1] == 'ARMO' and k not in keys and not esm.first(esm.record(v[0], v[4])[3], b'BMDT')[4] & 0x40
            and (e := esm.first(esm.record(v[0], v[4])[3], b'EITM')) and esm.key_of(v[0], struct.unpack('<I', e)[0]) in asked]
    if left or len(keys) != len(worn):
        fail('glasses missing from the list, or in it twice: %s' % left)
    return '%d pairs of glasses' % len(worn)
