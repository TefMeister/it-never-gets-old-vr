# check_clinic.py -- is the add-on's list of the implant clinic's dialogue lines (CLINIC_LINES[] in
# core-rules/ngo_core_rules.cpp, lever 12) what the game's records really say?   [ID FO-036]
# For every line of the list: the winning record is a dialogue line of the clinic's doctor and carries exactly one
# condition "the player's own points of THAT stat == 10" (the refusal) or "< 10" (the offer). Then the other way
# round: every OTHER dialogue line anywhere that compares a SPECIAL stat's own points with 10 is printed, so a
# refusal nobody listed is seen. Reads the list out of the .cpp itself. Needs no running game.
#   python check_clinic.py        exit 0 = every line as the records say
import os, re, struct, sys
import esm

STAT = {'Strength': 5, 'Perception': 6, 'Endurance': 7, 'Charisma': 8, 'Intelligence': 9, 'Agility': 10, 'Luck': 11}
GET_BASE_AV, GET_IS_ID, DOCTOR = 277, 72, 0xEC7A3
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'core-rules', 'ngo_core_rules.cpp')).read()
body = src[src.index('CLINIC_LINES[]'):]
body = body[:body.index('\n\n') if '\n\n' in body[:1200] else 1200]
listed = {}
for a, b, name in re.findall(r'(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+)[\s,};]*//\s*(\w+)', body):
    listed[int(a, 16)] = (STAT[name], 0); listed[int(b, 16)] = (STAT[name], 4)      # 0 "==", 4 "<"

ok = True
def say(good, text):
    global ok; ok &= good; print(('ok   ' if good else 'FAIL ') + text)

say(len(listed) == 14, '14 lines listed (two per stat): %d' % len(listed))
seen, others = set(), []
for key, (fid, typ, edid, full, off) in esm.winners(('INFO',)).items():
    _, _, _, subs = esm.record(fid, off)
    conds = [(d[0] >> 5, d[0] & 4, struct.unpack_from('<f', d, 4)[0], struct.unpack_from('<H', d, 8)[0],
              struct.unpack_from('<I', d, 12)[0]) for t, d in subs if t == b'CTDA']
    tens = [(op, stat) for op, glob, val, fn, stat in conds if fn == GET_BASE_AV and 5 <= stat <= 11 and not glob and val == 10]
    if key[0] == 'falloutnv.esm' and key[1] in listed:
        stat, op = listed[key[1]]; seen.add(key[1])
        doctor = any(fn == GET_IS_ID and p == DOCTOR for _, _, _, fn, p in conds)
        say(tens == [(op, stat)] and doctor, '%06X (winner %s): one condition "own stat %d %s 10", the doctor\'s line%s' %
            (key[1], esm.files[fid][1], stat, '==' if op == 0 else '<', '' if tens == [(op, stat)] else '   found: %r' % tens))
    elif tens:
        others.append('%s %06X (winner %s): %r' % (key[0], key[1], esm.files[fid][1], tens))
say(seen == set(listed), 'every listed line exists in FalloutNV.esm')
print('\nother dialogue lines that compare a SPECIAL stat\'s own points with 10 (operator, stat): %d' % len(others))
for o in others:
    print('     ' + o)
print('RESULT:', 'all as the records say' if ok else 'FAILED'); sys.exit(0 if ok else 1)
