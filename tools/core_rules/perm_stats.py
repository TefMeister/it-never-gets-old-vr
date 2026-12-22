# Every script line that changes a SPECIAL stat or a skill for good, and every perk/trait ability that does.
import re, struct, sys
import esm
NAMES = 'strength|perception|endurance|charisma|intelligence|agility|luck|barter|bigguns|energyweapons|explosives|lockpick|medicine|meleeweapons|repair|science|guns|smallguns|sneak|speech|survival|unarmed'
RX = re.compile(r'\b(modav|modactorvalue|setav|setactorvalue|forceav|forceactorvalue|modpcskill|modpcattribute|advskill|advancepcskill|modpcs|modpca|rewardxp|addperk|setpcskill)\b[^;\n]*', re.I)
RX2 = re.compile(r'\b(' + NAMES + r')\b', re.I)
mode = sys.argv[1]
if mode == 'scripts':
    for key, (fid, typ, edid, full, off) in esm.winners(('SCPT', 'QUST', 'INFO', 'TERM', 'PACK', 'PERK')).items():
        flags, data = esm.raw_data(fid, off)
        if flags & 0x20 or b'SCTX' not in data: continue
        _, _, _, subs = esm.record(fid, off)
        src = '\n'.join(d.decode('latin-1') for t, d in subs if t == b'SCTX')
        for m in RX.finditer(src):
            line = m.group(0).strip()
            cmd = m.group(1).lower()
            if cmd in ('rewardxp', 'addperk'): continue
            if RX2.search(line) or 'skill' in cmd or 'attribute' in cmd:
                print('%s|%s|%s|%s|%s' % (key[0], typ, edid or '%06X' % key[1], full or '', line.replace('\r', '').replace('\0', '')))
else:
    # abilities: SPEL whose effects carry a SPECIAL or skill actor value; who grants them (perks)
    mgef = {}
    for key, (fid, typ, edid, full, off) in esm.winners(('MGEF',)).items():
        _, _, _, subs = esm.record(fid, off)
        d = esm.first(subs, b'DATA')
        mgef[key] = (edid, struct.unpack_from('<i', d, 64)[0] if d and len(d) >= 68 else None)   # actor value
    for key, (fid, typ, edid, full, off) in esm.winners(('SPEL',)).items():
        _, flags, _, subs = esm.record(fid, off)
        spit = esm.first(subs, b'SPIT')
        st = struct.unpack_from('<I', spit)[0] if spit else -1
        effs, cur = [], None
        for t, d in subs:
            if t == b'EFID': cur = esm.key_of(fid, struct.unpack('<I', d)[0])
            if t == b'EFIT' and cur:
                mag, area, dur, rng, av = struct.unpack_from('<IIIIi', d)
                a = av if av in esm.AV else mgef.get(cur, (None, None))[1]
                if a in esm.AV: effs.append('%s %+d%s' % (esm.AV[a], mag if 'Dam' not in (mgef.get(cur, ('',))[0] or '') and 'Reduc' not in (mgef.get(cur, ('',))[0] or '') else -mag, '' if dur == 0 else ' for %ds' % dur))
        if effs and st == 4:
            print('%s|%s|%s|%s' % (key[0], edid, full or '', '; '.join(effs)))
