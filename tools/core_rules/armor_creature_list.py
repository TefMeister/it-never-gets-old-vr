# armor_creature_list.py -- every armor and every creature of the installed list with its toughness.  [ID FO-046 FO-048]
# Read-only, needs no running game. The winning version of each record is read (our own plugin left out, as esm.py does).
#
#   python armor_creature_list.py armor [out.tsv]        every ARMO: slot, class, condition, DT, DR, weight, value
#   python armor_creature_list.py creature [out.tsv]     every CREA: kind, level, health, where its stats come from, DT/DR sources
import collections, struct, sys
import esm

BODY = 0x4
HEAD = 0x1 | 0x2 | 0x400 | 0x200 | 0x4000          # head, hair, hat, headband, mask: what a head hit can wear out
POWER, NONPLAYABLE, HEAVY, MEDIUM = 0x20, 0x40, 0x80, 0x40
KIND = {0: 'animal', 1: 'mutated animal', 2: 'mutated insect', 3: 'abomination', 4: 'super mutant', 5: 'feral ghoul',
        6: 'robot', 7: 'giant'}
USE_TRAITS, USE_STATS, USE_EFFECTS, USE_BASE_DATA, USE_INVENTORY = 0x1, 0x2, 0x8, 0x80, 0x100      # template flags
PC_LEVEL_MULT = 0x80
AV_DR, AV_DT = 18, 76
_cache = {}


def rec(key, wins):
    if key not in _cache:
        fid, typ, edid, full, off = wins[key]
        _cache[key] = esm.record(fid, off)[3]
    return _cache[key]


def refs(key, wins, tag, n=4):
    fid = wins[key][0]
    return [(esm.key_of(fid, struct.unpack_from('<I', d)[0]), d) for t, d in rec(key, wins) if t == tag and len(d) >= n]


def armor_rows():
    wins = esm.winners(('ARMO',))
    for key, (fid, typ, edid, full, off) in wins.items():
        subs = rec(key, wins)
        bm, data, dn = (esm.first(subs, t) for t in (b'BMDT', b'DATA', b'DNAM'))
        if not data or len(data) < 12:
            continue
        slots, gen = struct.unpack_from('<IB', bm) if bm else (0, 0)
        value, cond, weight = struct.unpack_from('<iif', data)
        dr = struct.unpack_from('<h', dn)[0] / 100 if dn else 0
        dt = struct.unpack_from('<f', dn, 4)[0] if dn and len(dn) >= 8 else 0
        slot = 'body' if slots & BODY else 'head' if slots & HEAD else 'other'
        yield dict(key=key, edid=edid or '', full=full or '', slot=slot, slots=slots, power=bool(gen & POWER),
                   playable=not gen & NONPLAYABLE, cond=cond, dt=dt, dr=dr, weight=weight, value=value,
                   file=esm.files[fid][1])


def creature_rows():
    wins = esm.winners(('CREA', 'LVLC', 'SPEL', 'MGEF', 'ARMO', 'LVLI'))
    armor = {r['key']: r for r in armor_rows()}

    def first_creature(key, seen=()):
        """a template may be a leveled list: follow its first entry (the list's members share a family)"""
        while key in wins and wins[key][1] == 'LVLC' and key not in seen:
            seen += (key,)
            nxt = [struct.unpack_from('<I', d, 4)[0] for t, d in rec(key, wins) if t == b'LVLO' and len(d) >= 8]
            if not nxt:
                return None
            key = esm.key_of(wins[key][0], nxt[0])
        return key if key in wins and wins[key][1] == 'CREA' else None

    def source(key, flag, depth=0):
        """the creature a part (stats, inventory, effects) is really read from; via = went through a leveled list"""
        acbs = esm.first(rec(key, wins), b'ACBS')
        tpl = refs(key, wins, b'TPLT')
        if depth > 12 or not acbs or not tpl or not struct.unpack_from('<H', acbs, 22)[0] & flag:
            return key, False
        nxt = first_creature(tpl[0][0])
        if nxt is None:
            return key, True
        got, via = source(nxt, flag, depth + 1)
        return got, via or wins[tpl[0][0]][1] == 'LVLC'

    for key, (fid, typ, edid, full, off) in wins.items():
        if typ != 'CREA':
            continue
        subs = rec(key, wins)
        acbs, own = esm.first(subs, b'ACBS'), esm.first(subs, b'DATA')
        if not acbs or not own:
            continue
        sk, via = source(key, USE_STATS)
        st = rec(sk, wins)
        a, d = esm.first(st, b'ACBS'), esm.first(st, b'DATA')
        health = struct.unpack_from('<h', d, 4)[0]
        damage = struct.unpack_from('<h', d, 8)[0]
        flags, level = struct.unpack_from('<I', a)[0], struct.unpack_from('<h', a, 8)[0]
        dt = dr = 0
        why = []
        ik, _ = source(key, USE_INVENTORY)
        for k, raw in refs(ik, wins, b'CNTO', 8):
            if k in armor and (armor[k]['dt'] or armor[k]['dr']):
                r = armor[k]
                why.append('wears %s (DT %g DR %g condition %d)' % (r['edid'], r['dt'], r['dr'], r['cond']))
                dt += r['dt']; dr += r['dr']
        ek, _ = source(key, USE_EFFECTS)
        for k, raw in refs(ek, wins, b'SPLO'):
            if k not in wins or wins[k][1] != 'SPEL':
                continue
            effect = None
            for t, x in rec(k, wins):
                if t == b'EFID':
                    effect = esm.key_of(wins[k][0], struct.unpack('<I', x)[0])
                elif t == b'EFIT' and effect in wins and len(x) >= 20:
                    mag, av = struct.unpack_from('<I', x)[0], struct.unpack_from('<i', x, 16)[0]
                    if av in (AV_DR, AV_DT):
                        why.append('ability %s (%s %d)' % (wins[k][2], 'DT' if av == AV_DT else 'DR', mag))
                        if av == AV_DT:
                            dt += mag
                        else:
                            dr += mag
        tk, _ = source(key, USE_TRAITS)              # the kind and the name have template parts of their own
        kind = esm.first(rec(tk, wins), b'DATA')[0]
        nk, _ = source(key, USE_BASE_DATA)
        full = wins[nk][3] or full
        yield dict(key=key, edid=edid or '', full=full or '', kind=KIND.get(kind, str(kind)), health=health, level=level,
                   pcmult=bool(flags & PC_LEVEL_MULT), damage=damage, dt=dt, dr=dr, why='; '.join(why),
                   stats='own' if sk == key else (wins[sk][2] or '?') + (' (via a leveled list)' if via else ''),
                   file=esm.files[fid][1])


if __name__ == '__main__':
    what = sys.argv[1]
    rows = list(armor_rows() if what == 'armor' else creature_rows())
    cols = [c for c in rows[0] if c != 'key']
    lines = ['id\t' + '\t'.join(cols)]
    for r in sorted(rows, key=lambda r: (r['slot'] if what == 'armor' else r['kind'], r['full'], r['edid'])):
        lines.append('%s:%06X\t' % r['key'] + '\t'.join('%g' % r[c] if isinstance(r[c], float) else str(r[c]) for c in cols))
    if len(sys.argv) > 2:
        open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    group = collections.Counter((r['slot'], r['power'], r['playable']) if what == 'armor' else r['kind'] for r in rows)
    print(len(rows), what, 'records;', dict(group))
