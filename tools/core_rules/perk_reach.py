# perk_reach.py -- every trait and playable perk of the installed list against a character who starts at 0.  [ID FO-029]
#
#   python perk_reach.py                 what each one needs; the traits with everything they do
#   python perk_reach.py show <id> ...   the same, and everything these perks do (ids as in the plugins: Educated, Tag)
#   python perk_reach.py effects         which effect steps ("entry points") perks use in this list, with examples:
#                                        a step that is in this table is one a new trait can be built from
#   python perk_reach.py pick            at which level-ups there is NO perk to take, for ten ways of spending points,
#                                        and the earliest level each perk can be had against the level it is listed for
#
# Reads the installed plugins through esm.py; no game running, nothing written. The rules it counts with are the ones in
# docs/core-rules.md: SPECIAL and skills from 0, 3 SPECIAL points at the start, 1 more AFTER each level-up screen, 6
# skill points per level-up, a skill never over 10 x its governing stat, one perk per level-up from level 2.
# Left out on purpose: books, bobbleheads, quests, boosts. A real character is therefore never later than this says.
import collections
import math
import operator
import struct
import sys

import esm

sys.stdout.reconfigure(encoding='utf-8')

AV = dict(esm.AV)
AV.update({12: 'ActionPoints', 13: 'CarryWeight', 14: 'CritChance', 15: 'HealRate', 16: 'Health', 17: 'MeleeDamage', 18: 'DR',
           19: 'PoisonRes', 20: 'RadRes', 21: 'SpeedMult', 52: 'FireRes', 54: 'RadLevel', 73: 'Dehydration', 74: 'Hunger',
           75: 'Sleep', 76: 'DT'})
FN = {14: 'AV', 277: 'BaseAV', 449: 'HasPerk', 495: 'PermAV', 72: 'IsID', 80: 'Level', 70: 'IsSex', 131: 'PCIsSex', 58: 'Stage',
      59: 'StageDone', 53: 'ScriptVar', 79: 'QuestVar', 74: 'Global', 56: 'QuestRunning', 182: 'Equipped', 300: 'Indoors',
      431: 'HealthShare', 109: 'WeaponSkill', 108: 'WeaponKind', 286: 'Sneaking'}
FN_VALUE, FN_PERK, FN_SEX = (14, 277, 495), 449, (70, 131)
OP = ['==', '!=', '>', '>=', '<', '<=']
OPS = dict(zip(OP, (operator.eq, operator.ne, operator.gt, operator.ge, operator.lt, operator.le)))
W = esm.winners(('PERK', 'SPEL', 'MGEF'))

SPECIAL = ['Strength', 'Perception', 'Endurance', 'Charisma', 'Intelligence', 'Agility', 'Luck']
GOVERNS = {'Melee Weapons': 'Strength', 'Energy Weapons': 'Perception', 'Explosives': 'Perception', 'Lockpick': 'Perception',
           'Survival': 'Endurance', 'Unarmed': 'Endurance', 'Barter': 'Charisma', 'Speech': 'Charisma',
           'Medicine': 'Intelligence', 'Repair': 'Intelligence', 'Science': 'Intelligence', 'Guns': 'Agility', 'Sneak': 'Agility'}
OFF_THE_LIST = {'IntenseTraining', 'DLC03NoWeakness', 'DLC03AlmostPerfect', 'Tag', 'NVDLC03TraitLogansLoophole'}      # our plugin makes these not takeable
START_POINTS, SKILL_POINTS, LEVEL_CAP, STAT_MAX, SKILL_MAX = 3, 6, 50, 10, 100

Perk = collections.namedtuple('Perk', 'key id name trait level ranks playable needs does text plugin')
Need = collections.namedtuple('Need', 'either fn arg op value text')             # either: OR with the next line


def need(fid, d):
    kind, value, fn, p1, _ = struct.unpack_from('<BxxxfIII', d)
    if kind & 4:
        value = 'G%08X' % struct.unpack_from('<I', d, 4)[0]
    if fn in FN_VALUE:
        arg = AV.get(p1, p1)
    elif fn in (449, 72, 58, 59, 74, 56, 182):
        arg = esm.name_of(esm.key_of(fid, p1)).split(' ')[1]
    else:
        arg = p1
    op = OP[(kind >> 5) & 7] if (kind >> 5) & 7 < len(OP) else '?'
    return Need(kind & 1, fn, arg, op, value, '%s(%s)%s%s' % (FN.get(fn, 'f%d' % fn), arg, op, value if isinstance(value, str) else '%g' % value))


def ability(key):
    if key not in W:
        return ['?']
    fid, out, effect = W[key][0], [], None
    for t, d in esm.record(fid, W[key][4])[3]:
        if t == b'EFID':
            effect = esm.key_of(fid, struct.unpack('<I', d)[0])
        elif t == b'EFIT':
            size, _, seconds, _, av = struct.unpack_from('<IIIIi', d)
            out.append('%d %s(%s)%s' % (size, W[effect][2] if effect in W else effect, AV.get(av, av), ' %ds' % seconds if seconds else ''))
        elif t == b'CTDA' and out:
            out[-1] += ' if ' + need(fid, d).text
    return out


def perks():
    for key, (fid, typ, edid, full, off) in W.items():
        if typ != 'PERK':
            continue
        _, flags, _, subs = esm.record(fid, off)
        if flags & 0x20:                                                          # deleted
            continue
        needs, data, does = [], None, []                                          # does: [kind, rank, data, conditions, value]
        for t, d in subs:
            if t == b'DATA' and data is None:
                data = d
            elif data is None and t == b'CTDA':
                needs.append(need(fid, d))
            elif t == b'PRKE':
                does.append([d[0], d[1], None, [], None])
            elif does and t == b'DATA':
                does[-1][2] = d
            elif does and t == b'CTDA':
                does[-1][3].append(need(fid, d).text)
            elif does and t == b'EPFD':
                does[-1][4] = struct.unpack('<f', d[:4])[0] if len(d) == 4 else d.hex()
        yield Perk(key, edid, full, data[0], data[1], data[2], data[3], needs, does, esm.zstr(esm.first(subs, b'DESC')), esm.files[fid][1])


def listing(wanted=()):
    for p in sorted(perks(), key=lambda p: (p.level, p.id or '')):
        if not (p.trait or p.playable) or (wanted and p.id not in wanted):
            continue
        print('%s | %s | %s | level %d | ranks %d | %s' % ('TRAIT' if p.trait else 'perk', p.id, p.name, p.level, p.ranks, p.plugin))
        print('   needs:', ' '.join(('OR-next ' if n.either else '') + n.text for n in p.needs) or 'nothing')
        if not (p.trait or wanted):
            continue
        print('   text:', p.text.replace('\r', ' ').replace('\n', ' '))
        for kind, _, data, conditions, value in p.does:
            if kind == 1:
                print('   ability:', '; '.join(ability(esm.key_of(W[p.key][0], struct.unpack('<I', data[:4])[0]))))
            elif kind == 0:
                print('   quest stage:', data.hex())
            else:
                print('   step %d, function %d, value %s' % (data[0], data[1], value if isinstance(value, str) else '%g' % (value or 0)), conditions)


def effects():
    table = collections.defaultdict(list)
    for p in perks():
        for kind, _, data, conditions, value in p.does:
            if kind == 2:
                table[data[0]].append('%s %s%s' % (p.name or p.id, value if isinstance(value, str) else '%.2f' % (value or 0),
                                                   ' if ' + ' '.join(conditions[:2]) if conditions else ''))
    for step in sorted(table):
        print('step %2d, used %2d times: %s' % (step, len(table[step]), ' | '.join(table[step][:3])[:200]))


# ---- the count: can a perk be taken at every level-up ----
def holds(n, stats, sex, own):
    if n.fn in FN_VALUE:
        have = stats.get(n.arg, 0)                                                # karma and the like: 0
    elif n.fn == FN_PERK:
        have = 1 if n.arg in own else 0
    elif n.fn in FN_SEX:
        return (sex == n.arg) == (n.value == 1)
    else:
        have = 0
    return OPS[n.op](have, 0 if isinstance(n.value, str) else n.value)


def takeable(p, stats, level, sex, own):
    if p.level > level or own.get(p.id, 0) >= p.ranks:
        return False
    group = []
    for n in p.needs:
        group.append(holds(n, stats, sex, own))
        if not n.either:
            if not any(group):
                return False
            group = []
    return not group or any(group)


def dry_levels(pool, next_stat, skill_order, sex):
    stats, own, dry, bank = dict.fromkeys(SPECIAL + list(GOVERNS), 0), {}, [], 0
    for _ in range(START_POINTS):
        stats[next_stat(stats)] += 1
    for level in range(2, LEVEL_CAP + 1):
        bank += SKILL_POINTS
        while bank:
            room = [k for k in skill_order(stats) if stats[k] < min(SKILL_MAX, STAT_MAX * stats[GOVERNS[k]])]
            if not room:
                break
            stats[room[0]] += 1
            bank -= 1
        can = [p for p in pool if takeable(p, stats, level, sex, own)]
        if can:                                                                   # the worst order: what is free goes first
            p = min(can, key=lambda p: (len(p.needs), p.level))
            own[p.id] = own.get(p.id, 0) + 1
        else:
            dry.append(level)
        if sum(stats[s] for s in SPECIAL) < STAT_MAX * len(SPECIAL):
            stats[next_stat(stats)] += 1
    return dry


def earliest(p):
    stats, skills, group = {}, {}, []
    for n in p.needs:                                                             # of an OR group the first line is counted
        if n.fn in FN_VALUE and n.op in ('>=', '>') and not isinstance(n.value, str) and n.value > 0 and n.arg in SPECIAL + list(GOVERNS):
            group.append((n.arg, int(n.value + (n.op == '>'))))
        if not n.either:
            if group:
                name, value = group[0]
                (stats if name in SPECIAL else skills)[name] = value
            group = []
    for name, value in skills.items():
        stats[GOVERNS[name]] = max(stats.get(GOVERNS[name], 0), math.ceil(value / STAT_MAX))
    by_stats = sum(stats.values()) - START_POINTS + 2                             # own points at level L's perk page: 3 + (L - 2)
    by_skills = math.ceil(sum(skills.values()) / SKILL_POINTS) + 1
    return max(p.level, by_stats, by_skills), stats, skills


def pick():
    pool = [p for p in perks() if p.playable and not p.trait and p.level > 0 and p.id not in OFF_THE_LIST]
    print(len(pool), 'perks in the count')
    even = lambda s: min(SPECIAL, key=lambda k: (s[k], SPECIAL.index(k)))
    first = lambda *names: lambda s: next((k for k in names if s[k] < STAT_MAX), even(s))
    for name, order in (('spreads the points evenly', even), ('Strength first', first('Strength')), ('Luck first', first('Luck')),
                        ('Agility, then Perception', first('Agility', 'Perception')), ('Charisma first', first('Charisma'))):
        for how, skills in (('skills evenly', lambda s: sorted(GOVERNS, key=lambda k: s[k])),
                            ('one skill at a time', lambda s: sorted(GOVERNS, key=lambda k: -s[k]))):
            print('%-26s %-20s nothing to take at level: male %s, female %s' % (name, how, dry_levels(pool, order, skills, 0) or 'never',
                                                                               dry_levels(pool, order, skills, 1) or 'never'))
    rows = sorted(((earliest(p), p) for p in pool), key=lambda r: (r[1].level - r[0][0], r[1].name))
    late = [r for r in rows if r[0][0] > r[1].level]
    print('\n%d of %d perks can be had later than the level they are listed for; %d by more than 5 levels; the latest of all: level %d' % (
        len(late), len(rows), sum(r[0][0] - r[1].level > 5 for r in late), max(r[0][0] for r in rows)))
    for (level, stats, skills), p in late:
        print('  %-24s listed %2d, earliest %2d   %s' % (p.name, p.level, level, ', '.join('%s %d' % x for x in list(stats.items()) + list(skills.items()))))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else ''
    if what == 'pick':
        pick()
    elif what == 'effects':
        effects()
    elif what == 'show' and sys.argv[2:]:
        listing(sys.argv[2:])
    elif not what:
        listing()
    else:
        sys.exit(__doc__ or 'perk_reach.py [show <id> ... | effects | pick]')
