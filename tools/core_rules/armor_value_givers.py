# armor_value_givers.py -- everything besides armor that gives Damage Resistance or Damage Threshold, which lever 13
# makes read 0: chems, food, perks, implants, enchantments.  [ID FO-031, core-rules.md section 12 row 20]
# Read-only, needs no running game.   python armor_value_givers.py
import struct
import esm

AV = {18: 'DR', 76: 'DT'}
TYPES = ('MGEF', 'SPEL', 'ALCH', 'ENCH', 'PERK', 'ARMO', 'WEAP')
W = esm.winners(TYPES)
REC = {k: esm.record(v[0], v[4])[3] for k, v in W.items()}


def effects(k):
    """[(DR or DT, strength, seconds)] of a record that carries magic effects"""
    out, eff = [], None
    for t, d in REC[k]:
        if t == b'EFID':
            eff = esm.key_of(W[k][0], struct.unpack('<I', d)[0])
        elif t == b'EFIT' and len(d) >= 20:
            mag, area, dur, kind, av = struct.unpack_from('<IIIIi', d)
            base = esm.first(REC.get(eff, []), b'DATA')
            flags = struct.unpack_from('<I', base)[0] if base else 0
            if av in AV:
                out.append((AV[av], -mag if flags & 0x4 else mag, dur))
    return out


giving = {k: effects(k) for k in W if W[k][1] in ('SPEL', 'ALCH', 'ENCH')}
giving = {k: v for k, v in giving.items() if v}
text = lambda v: ', '.join('%s %+d%s' % (a, m, ' for %d s' % s if s else '') for a, m, s in v)
print('## Chems, food, drink')
for k in sorted((k for k in giving if W[k][1] == 'ALCH'), key=lambda k: W[k][3] or ''):
    print('- %s (%s): %s' % (W[k][3], W[k][2], text(giving[k])))
print('## Perks and implants')
for k, (fid, typ, edid, full, off) in sorted(W.items(), key=lambda t: t[1][3] or ''):
    if typ != 'PERK':
        continue
    got, kind, entry = [], None, None
    for t, d in REC[k]:
        if t == b'PRKE':
            kind = d[0]
        elif t == b'DATA' and kind == 1 and len(d) == 4:
            s = esm.key_of(fid, struct.unpack('<I', d)[0])
            if s in giving:
                got.append('ability: ' + text(giving[s]))
    if got:
        data = esm.first(REC[k], b'DATA')
        print('- %s (%s)%s: %s' % (full, edid, '' if len(data) > 3 and data[3] else ' [not on the list]', '; '.join(got)))
print('## Perks that act on the threshold through a perk step of their own (entry point 0x38): NOT switched off by lever 13')
for k, (fid, typ, edid, full, off) in sorted(W.items(), key=lambda t: t[1][3] or ''):
    if typ == 'PERK':
        r, got = REC[k], []
        for i, (t, d) in enumerate(r):
            if t == b'DATA' and i and r[i - 1][0] == b'PRKE' and r[i - 1][1][0] == 2 and d[0] == 0x38:
                v = next((x for y, x in r[i:] if y == b'EPFD'), b'')
                got.append('%s %g' % ({1: 'set', 2: 'add', 3: 'times'}.get(d[1], 'way %d' % d[1]), struct.unpack('<f', v[:4])[0]) if len(v) >= 4 else '?')
        if got:
            print('- %s (%s): %s' % (full, edid, ', '.join(got)))
print('## Worn or held things with an enchantment')
for k, (fid, typ, edid, full, off) in sorted(W.items(), key=lambda t: t[1][3] or ''):
    if typ in ('ARMO', 'WEAP'):
        e = esm.first(REC[k], b'EITM')
        s = esm.key_of(fid, struct.unpack('<I', e)[0]) if e and len(e) == 4 else None
        if s in giving:
            print('- %s (%s): %s' % (full, edid, text(giving[s])))
print('## Abilities and other effects (%d)' % sum(W[k][1] == 'SPEL' for k in giving))
for k in sorted((k for k in giving if W[k][1] == 'SPEL'), key=lambda k: W[k][2] or ''):
    print('- %s: %s' % (W[k][2], text(giving[k])))
