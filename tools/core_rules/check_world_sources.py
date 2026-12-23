# check_world_sources.py -- is the add-on's list of the world's SPECIAL points (WORLD[] in core-rules/ngo_core_rules.cpp)
# what the game's records really say?   [ID FO-036]
# For every line of the list: the ability exists under that id in that file, its winning record is an ability that
# never ends, and it gives exactly that stat that many points and nothing else to a SPECIAL stat. Then the other way
# round: every OTHER lasting ability that adds to a SPECIAL stat is printed, so a source nobody listed is seen (those
# printed today are boosts that come and go: Nerd Rage, Solar Powered, traits, companions).
# Reads the list out of the .cpp itself, so the two cannot drift apart. Needs no running game.
#   python check_world_sources.py        exit 0 = every line as the records say
import os, re, struct, sys
import esm

STAT = {'AV_STRENGTH': 5, 'AV_PERCEPTION': 6, 'AV_ENDURANCE': 7, 'AV_CHARISMA': 8, 'AV_INTELLIGENCE': 9, 'AV_AGILITY': 10,
        'AV_LUCK': 11}
ABILITY = 4                                              # SPIT type
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'core-rules', 'ngo_core_rules.cpp')).read()
listed = [(int(i, 16), f.lower(), STAT[s], int(p), n) for i, f, s, p, n in
          re.findall(r'\{\s*(0x[0-9A-Fa-f]+),\s*"([^"]+)",\s*(AV_[A-Z]+),\s*(\d+),\s*"([^"]+)"\s*\},', src)]

mgef = {}
for key, (fid, typ, edid, full, off) in esm.winners(('MGEF',)).items():
    _, _, _, subs = esm.record(fid, off)
    d = esm.first(subs, b'DATA')
    mgef[key] = (edid or '', struct.unpack_from('<i', d, 64)[0] if d and len(d) >= 68 else None)


def special_effects(fid, off):
    """-> (spell type, [(stat, signed points, duration)]) of a SPEL record"""
    _, flags, _, subs = esm.record(fid, off)
    spit = esm.first(subs, b'SPIT')
    out, cur = [], None
    for t, d in subs:
        if t == b'EFID':
            cur = esm.key_of(fid, struct.unpack('<I', d)[0])
        if t == b'EFIT' and cur:
            mag, area, dur, rng, av = struct.unpack_from('<IIIIi', d)
            name, own = mgef.get(cur, ('', None))
            a = av if av in STAT.values() else own
            if a in STAT.values():
                out.append((a, -mag if 'Dam' in name or 'Reduc' in name else mag, dur))
    return (struct.unpack_from('<I', spit)[0] if spit else -1), out


spells = esm.winners(('SPEL',))
ok = True


def say(good, text):
    global ok
    ok &= good
    print(('ok   ' if good else 'FAIL ') + text)


say(len(listed) == 18, '%d sources are listed (7 bobbleheads, 7 implants, 2 ant perks, 2 spines = 18)' % len(listed))
for local, owner, stat, points, name in listed:
    rec = spells.get((owner, local))
    if not rec:
        say(False, '%s: no ability %06X in %s' % (name, local, owner)); continue
    fid, typ, edid, full, off = rec
    kind, effs = special_effects(fid, off)
    say(edid == name, '%s: the record under %06X in %s is called %s' % (name, local, owner, edid))
    say(kind == ABILITY, '%s: it is a lasting ability' % name)
    say(effs == [(stat, points, 0)], '%s: gives %s (the list says stat %d +%d, never ending)' % (name, effs, stat, points))

known = {(owner, local) for local, owner, stat, points, name in listed}
print('\nOther lasting abilities that add to a SPECIAL stat (not counted as world points; check that none is a source):')
for key, (fid, typ, edid, full, off) in sorted(spells.items()):
    if key in known:
        continue
    kind, effs = special_effects(fid, off)
    if kind == ABILITY and any(p > 0 for a, p, d in effs):
        print('     %-18s %-36s %s' % (key[0], edid, ', '.join('%s %+d' % (esm.AV[a], p) for a, p, d in effs)))
# lever 19: the starter kit's five things and the quest that ends the vault, against the winning records
kit = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'core-rules', 'ngo_starter_kit.cpp'), encoding='utf-8').read()
things = esm.winners(('ALCH', 'MISC', 'AMMO', 'QUST'))
found = [(things[('falloutnv.esm', int(i, 16))][2], int(n)) for i, n in re.findall(r'\{ (0x[0-9A-F]{6}),\s*(\d+), "', kit)]
say(found == [('Stimpak', 5), ('WaterPurified', 3), ('Ammo10mm', 30), ('Lockpick', 5), ('Caps001', 50)], 'the starter kit is %s' % found)
quest = int(re.search(r'QUEST_ESCAPE\s*=\s*(0x[0-9A-F]+)', kit).group(1), 16)
say(things[('fallout3.esm', quest)][2] == 'CG04', 'the quest that ends the vault, %06X of fallout3.esm, is CG04' % quest)
print('RESULT:', 'all as the records say' if ok else 'FAILED')
sys.exit(0 if ok else 1)
