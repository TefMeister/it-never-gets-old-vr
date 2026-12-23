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
for site, fn, what in (('CALL_ARROW_SHOWN', 'FN_TILE_NONZERO', 'lever 10: the arrow click asks "is it shown" there'),
                       ('CALL_SKILL_ROW_BASE', 'FN_TILE_SET_INT', 'lever 10: the skill row\'s base value is written there'),
                       ('CALL_ATTR_ROW_SHOWN', 'FN_CHARGEN_SHOW', 'lever 11: the SPECIAL row\'s number is drawn there')):
    say(call_target(num[site]) == num[fn], what)
for site, name in (('FN_LIST_ITEM', 'LIST_ITEM_BYTES'), ('FN_TILE_GET', 'TILE_GET_BYTES'),
                   ('FN_TILE_SET_FLOAT', 'TILE_SET_FLOAT_BYTES'), ('FN_TRAIT_ID', 'TRAIT_ID_BYTES')):
    want = bytes(arr(name)); o = exe.off(num[site])
    say(exe.b[o:o + len(want)] == want, '%s: the bytes are the game\'s own' % site)
def has(addr, want, what):
    o = exe.off(addr); say(exe.b[o:o + len(want)] == want, what)
has(num['CALL_ARROW_SHOWN'] - 8, b'\x68' + struct.pack('<I', num['TRAIT_VISIBLE']), 'lever 10: the arrow check asks for the "shown" field')
has(0x00785BBE, b'\x83\xc1' + bytes([num['LEVELUP_SKILL_LIST']]), 'lever 10: the skill rows\' list is where the add-on looks it up')
has(0x00785BC1, b'\xe8', 'lever 10: the game looks the row\'s skill up with a call there'); say(call_target(0x00785BC1) == num['FN_LIST_ITEM'], 'lever 10: ... with the same function the add-on uses')
has(num['CALL_SKILL_ROW_BASE'] - 9, b'\xa1' + struct.pack('<I', 0x011D9FE4), 'lever 10: the value written there is the row\'s base value')
has(0x0045CD6A, b'\x8b\x40' + bytes([num['TILE_PARENT']]), 'lever 10: a screen part\'s parent is where the add-on reads it')
has(0x007538C5, b'\x83\xc1' + bytes([num['CHARGEN_ATTR_LIST']]), 'lever 11: the SPECIAL rows\' list is where the add-on looks it up')
say(call_target(0x007538C8) == num['FN_LIST_ITEM'], 'lever 11: ... with the same function')
say(num['CHARGEN_EXTRA_TRAIT'] in [struct.unpack_from('<I', exe.b, exe.off(r))[0] for r in exe.refs(num['CHARGEN_EXTRA_TRAIT'])] and
    any(num['FN_CHARGEN_SHOW'] <= r < num['FN_CHARGEN_SHOW'] + 228 for r in exe.refs(num['CHARGEN_EXTRA_TRAIT'])),
    'lever 11: the function that draws the number reads the "extra value" field')
say(num['LEVELUP_MENU_PTR'] in [struct.unpack_from('<I', exe.b, exe.off(r))[0] for r in exe.refs(num['LEVELUP_MENU_PTR'])] and
    any(0x00784C80 <= r < 0x00784C80 + 1217 for r in exe.refs(num['LEVELUP_MENU_PTR'])), 'lever 10: the level-up screen keeps itself at that global')
# lever 13 (ngo_armor_pool.cpp) and levers 14 and 15 (ngo_toughness.cpp): the same questions for their own tables
folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'core-rules')
src = open(os.path.join(folder, 'ngo_armor_pool.cpp'), encoding='utf-8').read()
num = {m.group(1): int(m.group(2), 16) for m in re.finditer(r'\b([A-Z_0-9]+)\s*=\s*(0x[0-9A-Fa-f]+)', src)}
for site, name in (('HEALTH_CALL', 'HEALTH_CALL_BYTES'), ('FN_WORN_ARMOR', 'WORN_ARMOR_BYTES'), ('FN_ITEM_HEALTH', 'ITEM_HEALTH_BYTES'),
                   ('FN_DIFFICULTY', 'DIFFICULTY_BYTES')):
    has(num[site], bytes(arr(name)), 'lever 13: %s: the bytes are the game\'s own' % site)
owners = re.findall(r'\{ (0x[0-9A-F]+), (0x[0-9A-F]+), (0x[0-9A-F]+), "(\w+)" \}', src)
say(len(owners) == 4, 'lever 13: four kinds of actor in the table')
for table, whole, exact, who in owners:
    has(int(table, 16) + 8, struct.pack('<II', int(whole, 16), int(exact, 16)), 'lever 13: the %s\'s two value functions are in their slots' % who)
say(num['CREATURE_TABLE'] == int([o for o in owners if o[3] == 'creature'][0][0], 16), 'lever 15: "is it a creature" asks for the creature\'s table')
src = open(os.path.join(folder, 'ngo_toughness.cpp'), encoding='utf-8').read()
num = {m.group(1): int(m.group(2), 16) for m in re.finditer(r'\b([A-Z_0-9]+)\s*=\s*(0x[0-9A-Fa-f]+)', src)}
has(0x004839CB, b'\x83\x3d' + struct.pack('<I', num['FORM_MAP']), 'lever 14: the record lookup reads the list at that global')
has(0x00853150, b'\x8b\x51' + bytes([num['MAP_TABLE']]), 'lever 14: ... its chains are where the add-on reads them')
has(0x004B9BC1, b'\x3b\x51' + bytes([num['MAP_CHAINS']]), 'lever 14: ... and so is their number')
has(0x00853187, b'\x8b\x42\x08', 'lever 14: a link\'s record is its third field')
has(0x00512B1A, b'\xc7\x40' + bytes([num['ARMOR_HEALTH_PART']]) + struct.pack('<I', num['ARMOR_HEALTH_VTABLE']), 'lever 14: an armor\'s condition part is there, with that function table')
has(0x004BE18A, b'\xd9\x80' + struct.pack('<I', num['ARMOR_DT']), 'lever 14: an armor\'s DT is where the add-on reads it')
has(0x00480D1A, b'\x0f\xb6\x48' + bytes([num['ARMOR_KIND'] - 0x70]) + b'\x83\xe1' + bytes([num['KIND_POWER']]), 'lever 14: "is it power armor" is that bit')
has(0x0059F3AA, b'\x8a\x80' + struct.pack('<I', num['CREATURE_KIND']), 'lever 15: a creature\'s kind is there')
has(0x008D85EA, b'\x8b\x80' + struct.pack('<I', num['WEAPON_SKILL']), 'lever 15: a weapon\'s skill is there')
has(0x009B660A, b'\x8b\x80' + struct.pack('<I', num['WEAPON_RESIST']), 'lever 15: what resists a weapon\'s damage is there')
say(call_target(0x009B6443) == 0x009B6600, 'lever 15: ... and the game\'s own hit maths asks the hit\'s weapon for it')
has(0x009B5292, b'\x8b\x49' + bytes([num['HIT_WEAPON']]), 'lever 15: a hit\'s weapon is there')
src = open(os.path.join(folder, 'ngo_perk_page.cpp'), encoding='utf-8').read()
num = {m.group(1): int(m.group(2), 16) for m in re.finditer(r'\b([A-Z_0-9]+)\s*=\s*(0x[0-9A-Fa-f]+)', src)}
say(call_target(num['CALL_NEXT_PAGE']) == num['FN_SET_PAGE'], 'lever 16: Continue calls the page switch there')
say(sorted(exe.calls(num['FN_SET_PAGE'])) == [0x007850DD, 0x00785CF6, 0x00785D25] and not exe.refs(num['FN_SET_PAGE']),
    'lever 16: the page switch has three callers (made, Continue, Back), none hidden')
has(0x00785CEF, b'\x83\xc1\x01', 'lever 16: ... and that call goes one page FORWARD')
has(num['FN_PERK_OK'], bytes(arr('PERK_OK_BYTES')), 'lever 16: the perk test\'s bytes are the game\'s own')
say(call_target(0x007864EE) == num['FN_PERK_OK'], 'lever 16: the game greys its perk list with the same test')
has(0x0078508C, b'\xc7\x40' + bytes([num['MENU_PERK_PICKS']]) + b'\x01\0\0\0', 'lever 16: the screen starts with one pick, there')
has(0x007858B9, b'\x8b\x4c\x90' + bytes([num['MENU_PERK_PICKS'] - 4]), 'lever 16: the page switch reads the picks from there (page 1)')
has(0x00785099, b'\x81\xc1' + struct.pack('<I', num['MENU_PERK_LIST']), 'lever 16: the perks shown are listed there')
has(0x006AABFA, b'\x8a\x40' + bytes([num['PERK_MIN_LEVEL']]), 'lever 16: a perk\'s lowest level is there')
say(call_target(num['CALL_CLEAR_MARKS']) == num['FN_CLEAR_MARKS'] and exe.calls(num['FN_CLEAR_MARKS']) == [num['CALL_CLEAR_MARKS']]
    and not exe.refs(num['FN_CLEAR_MARKS']), 'lever 17: a click on a perk takes every mark off there, and nobody else does')
has(0x00785B26, b'\x81\xc1' + struct.pack('<I', num['MENU_PERK_ROWS']), 'lever 17: ... in the perk page\'s list, which sits there')
has(0x007878CB, b'\xc2\x04\0', 'lever 17: ... with one thing handed over, as ours takes it')
has(num['FN_IS_MARKED'], bytes(arr('IS_MARKED_BYTES')), 'lever 17: "is it marked": the bytes are the game\'s own')
has(num['FN_UNMARK'], bytes(arr('UNMARK_BYTES')), 'lever 17: "take one mark off": the bytes are the game\'s own')
say(call_target(0x00785AD9) == num['FN_IS_MARKED'] and call_target(0x007878C1) == num['FN_UNMARK'], 'lever 17: the click and the clearing use those two')
has(0x007878E9, b'\x83\xc0\x04', 'lever 17: the list\'s first row sits 4 further')
has(0x00784F34, b'\xb9' + struct.pack('<I', num['LEVELS_PER_PERK']), 'lever 17: "a perk every so many levels" is asked there')
has(0x0043D4E2, b'\x83\xc0' + bytes([num['SETTING_VALUE']]), 'lever 17: ... and a setting\'s value sits there')
rank = re.search(r'VT_PERK_RANK\s*=\s*(0x[0-9A-Fa-f]+) / 4', src)
has(0x00784FB7, b'\x8b\x90' + struct.pack('<I', int(rank.group(1), 16)), 'lever 18: the player is asked for a perk\'s rank there')
src = open(os.path.join(folder, 'ngo_starter_kit.cpp'), encoding='utf-8').read()
num = {m.group(1): int(m.group(2), 16) for m in re.finditer(r'\b([A-Z_0-9]+)\s*=\s*(0x[0-9A-Fa-f]+)', src)}
has(num['FN_ITEM_COUNT'], bytes(arr('ITEM_COUNT_BYTES')), 'lever 19: "how many does he carry": the bytes are the game\'s own')
say(call_target(0x00575624) == call_target(0x0059D967) == 0x004BF220 and call_target(0x0057563C) == call_target(0x0059D998) == 0x004C8F30,
    'lever 19: ... it counts with the same two steps as the condition "item count"')
say(call_target(0x0059E3AD) == 0x0059E400 and call_target(0x0059E40A) == 0x005A8080, 'lever 19: "is this quest completed" asks the quest\'s flags there')
has(0x005A808A, b'\x83\xc0' + bytes([num['QUEST_FLAGS']]), 'lever 19: ... which sit there')
has(0x0059E412, b'\x83\xe0' + bytes([num['QUEST_COMPLETED']]), 'lever 19: ... and "completed" is that one')
src = open(os.path.join(folder, 'ngo_chems.cpp'), encoding='utf-8').read()
num = {m.group(1): int(m.group(2), 16) for m in re.finditer(r'\b([A-Z_0-9]+)\s*=\s*(0x[0-9A-Fa-f]+)', src)}
for table, fn, who in re.findall(r'\{ (0x[0-9A-F]{8}), (0x[0-9A-F]{8}), "(\w+)" \}', src):
    say(struct.unpack_from('<I', exe.b, exe.off(int(table, 16) + 8))[0] == int(fn, 16), 'lever 20: the %s\'s third entry is the list of running effects' % who)
has(0x008C409C, b'\x81\xe9' + struct.pack('<I', num['ACTOR_EFFECTS']), 'lever 20: that part sits there in the actor')
has(0x0082BAA6, b'\xc7\x00' + struct.pack('<I', num['VALUE_EFFECT_TABLE']), 'lever 20: an effect that moves a value is made with that table')
has(0x0082BAE1, b'\x89\x41' + bytes([num['EFFECT_VALUE']]), 'lever 20: ... and keeps which value there')
has(0x00803D94, b'\x89\x41' + bytes([num['EFFECT_KIND']]), 'lever 20: an effect keeps its spell\'s kind there')
has(0x00803DD5, b'\xd9\x58' + bytes([num['EFFECT_SIZE']]), 'lever 20: ... its size there')
has(0x0082BD84, b'\xd9\x40' + bytes([num['EFFECT_SIZE']]) + b'\xd9\xe0', 'lever 20: ... which a harmful one turns round when it starts')
for at, reg, name in ((0x00804611, b'\x51', 'EFFECT_IN_FORCE'), (0x008045F3, b'\x48', 'EFFECT_APPLIED'), (0x00804602, b'\x42', 'EFFECT_ENDED_A'), (0x008045AC, b'\x51', 'EFFECT_ENDED_B')):
    has(at, b'\x0f\xb6' + reg + bytes([num[name]]), 'lever 20: the game asks an effect the same: %s' % name)
print('RESULT:', 'all as expected' if ok else 'FAILED'); sys.exit(0 if ok else 1)
