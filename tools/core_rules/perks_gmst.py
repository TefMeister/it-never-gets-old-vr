import struct, sys, re
import esm
spel = {k: v for k, v in esm.winners(('SPEL',)).items()}
abil = {}
for l in open('../../reports/core-rules/abilities.txt', encoding='utf-8', errors='replace'):
    p = l.rstrip('\n').split('|'); abil[p[1]] = p[3]
print('## PERKS that are playable or traits, or grant a SPECIAL/skill ability')
for key, (fid, typ, edid, full, off) in sorted(esm.winners(('PERK',)).items(), key=lambda kv: kv[1][2] or ''):
    _, flags, _, subs = esm.record(fid, off)
    if flags & 0x20: continue
    d = None; grants = []; nxt = None
    for t, dd in subs:
        if t == b'DATA' and d is None and len(dd) in (4, 5): d = dd
        if t == b'PRKE': nxt = dd[0]
        elif t == b'DATA' and nxt == 1 and len(dd) == 4:
            k = esm.key_of(fid, struct.unpack('<I', dd)[0])
            if k in spel and spel[k][2] in abil: grants.append('%s: %s' % (spel[k][2], abil[spel[k][2]]))
            nxt = None
    if not d: continue
    trait, lvl, ranks, playable = d[0], d[1], d[2], d[3]
    if grants or re.search(r'intense|comprehen|educated|tag|almost|weakness|implant|swift|retention|skilled', edid or '', re.I):
        print('%-34s %-28s %s lvl%-2d ranks%-2d %s [%s] %s' % (edid, full, 'TRAIT' if trait else ('playable' if playable else 'given   '), lvl, ranks, '', esm.files[fid][1], ' / '.join(grants)))
print('## GMST')
for key, (fid, typ, edid, full, off) in sorted(esm.winners(('GMST',)).items(), key=lambda kv: kv[1][2] or ''):
    if not re.search(r'skill|levelup|special|maxcharacterlevel|perk|book|avd|xp|tag', edid or '', re.I): continue
    _, _, _, subs = esm.record(fid, off)
    d = esm.first(subs, b'DATA')
    v = struct.unpack('<f', d)[0] if edid[0] == 'f' else struct.unpack('<i', d)[0] if edid[0] in 'ib' else esm.zstr(d)[:40]
    if edid[0] != 's': print('  %-44s %s [%s]' % (edid, v, esm.files[fid][1]))
print('## AVIF skills')
for key, (fid, typ, edid, full, off) in sorted(esm.winners(('AVIF',)).items(), key=lambda kv: kv[1][2] or ''):
    if re.search(r'^AV(Barter|Big|Energy|Explos|Lock|Medic|Melee|Repair|Science|Guns|Small|Sneak|Speech|Survival|Unarmed|Throw)', edid or ''):
        print('  ', edid, full, esm.files[fid][1])
