# check_addon_sites.py -- does every spot core-rules/ngo_core_rules.cpp touches hold what its settings table expects,
# in the unpacked FalloutNV.exe? Reads the numbers out of the .cpp itself, so the two cannot drift apart.
#   python check_addon_sites.py        exit 0 = all as expected
import os, re, struct, sys
import exe
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'core-rules', 'ngo_core_rules.cpp')).read()
num = {m.group(1): int(m.group(2), 16) for m in re.finditer(r'\b([A-Z_0-9]+)\s*=\s*(0x[0-9A-Fa-f]+)', src)}
arr = lambda name: [int(x, 16) for x in re.findall(r'0x[0-9A-Fa-f]+', re.search(name + r'\[\]\s*=\s*\{([^}]*)\}', src).group(1))]
ok = True
def say(good, text):
    global ok; ok &= good; print(('ok   ' if good else 'FAIL ') + text)
def call_target(site):
    o = exe.off(site)
    return site + 5 + struct.unpack_from('<i', exe.b, o + 1)[0] if exe.b[o] == 0xE8 else None
say(call_target(num['CALL_SKILL_POINT_PERKS']) == num['FN_PERK_ADJUST'], 'lever 2: the level-up screen calls the perk step there')
for site in arr('CHARGEN_CALLS'):
    say(call_target(site) == num['FN_CHARGEN_CREATE'], 'lever 3: %08X calls the tag / SPECIAL screen' % site)
say(sorted(exe.calls(num['FN_CHARGEN_CREATE'])) == sorted(arr('CHARGEN_CALLS')), 'lever 3: those are ALL the callers')
for slot, fn in (('SLOT_SPECIAL_BOOK', 'FN_SPECIAL_BOOK'), ('SLOT_LOVE_TESTER', 'FN_LOVE_TESTER')):
    say(struct.unpack_from('<I', exe.b, exe.off(num[slot]))[0] == num[fn], 'lever 4: %s holds the command' % slot)
    want = bytes(arr('START_SCREEN_BYTES')); o = exe.off(num[fn])
    say(exe.b[o:o + len(want)] == want, 'lever 4: %s begins with the bytes the jump expects' % fn)
for site, name in (('FN_MENU_MODE', 'MENU_MODE_BYTES'), ('BOOK_CHECK', 'BOOK_CHECK_BYTES')):
    want = bytes(arr(name)); o = exe.off(num[site])
    say(exe.b[o:o + len(want)] == want, '%s: the bytes are the game\'s own' % site)
for site in arr('DERIVE_SKILL_CALLS'):
    say(call_target(site) == num['FN_DERIVE_SKILL'], 'lever 8: %08X calls the skill sum' % site)
say(sorted(exe.calls(num['FN_DERIVE_SKILL'])) == sorted(arr('DERIVE_SKILL_CALLS')), 'lever 8: those are ALL the callers')
say(not exe.refs(num['FN_DERIVE_SKILL']), 'lever 8: nothing holds the skill sum\'s address as data (no caller we cannot see)')
for site, name in (('CHARGEN_FLOOR', 'CHARGEN_FLOOR_BYTES'), ('FN_ACTOR_BASE', 'ACTOR_BASE_BYTES')):
    want = bytes(arr(name)); o = exe.off(num[site])
    say(exe.b[o:o + len(want)] == want, '%s: the bytes are the game\'s own' % site)
o = exe.off(0x008C3305)      # Actor::AddSpell: add eax, 0x7c -> the ability list sits at base form + 0x7C, its first node 4 further
say(exe.b[o:o + 3] == b'\x83\xc0\x7c' and num['BASE_ABILITY_NODE'] == 0x7C + 4, 'lever 9: the ability list is where the add-on reads it')
o = exe.off(num['BOOK_CHECK'] + 7)
say(exe.b[o:o + 2] == b'\x0f\x8d', 'lever 7: a "jump if not less" follows the check')
print('RESULT:', 'all as expected' if ok else 'FAILED'); sys.exit(0 if ok else 1)
