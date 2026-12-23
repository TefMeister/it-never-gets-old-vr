# toughness_table.py -- the proposed armor conditions and creature toughness, worked out for the installed list.  [ID FO-046 FO-048]
# The numbers are read out of core-rules/ngo_toughness.cpp, so this page and the game use the same ones; the sums are
# written here a second time on purpose, so "test" can compare them with the compiled add-on code.
#
#   python toughness_table.py page [out.md]     writes docs/toughness-proposal-lists.md (every armor, every creature)
#   python toughness_table.py test              runs core-rules/out/test/toughness_test.exe and compares  (exit 0 = equal)
import collections, os, re, struct, subprocess, sys, tempfile
import armor_creature_list as lists
import esm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
src = open(os.path.join(ROOT, 'core-rules', 'ngo_toughness.cpp'), encoding='utf-8').read()
N = {m.group(1): float(m.group(2)) for m in re.finditer(r'\b([A-Z_]+)\s*=\s*(-?[0-9]+(?:\.[0-9]+)?)f?\b(?!x)', src)}
HEADS = lists.HEAD


def condition(r):
    if r['slot'] == 'other' or r['cond'] <= 0:
        return r['cond']
    a, b = ('BODY_PER_DT', 'BODY_PER_DR') if r['slot'] == 'body' else ('HEAD_PER_DT', 'HEAD_PER_DR')
    base = (r['dt'] * N[a] + r['dr'] * N[b]) * (N['POWER_ARMOR_TIMES'] if r['power'] else 1)
    lead = max(0, r['cond'] - base) if r['cond'] < N['UNBREAKABLE_FROM'] else 0
    want = min(base + lead * N['KEPT_LEAD'], base * N['MOST_TIMES'])
    return max(int(N['LEAST_CONDITION']), int(want / N['CONDITION_STEP'] + 0.5) * int(N['CONDITION_STEP']))


def times(robot, energy, dt):
    if not robot:
        return N['CREATURE_TIMES'] + dt * N['TIMES_PER_DT']
    return (N['ROBOT_TIMES'] + dt * N['TIMES_PER_DT']) * (1 if energy else N['ROBOT_NORMAL_TIMES'])


def explosives():
    """every weapon of the installed list on the Explosives skill: (EditorID, does its own damage count as energy)"""
    for key, (fid, typ, edid, full, off) in esm.winners(('WEAP',)).items():
        d = esm.first(esm.record(fid, off)[3], b'DNAM')
        if d and len(d) >= 124 and struct.unpack_from('<i', d, 104)[0] == 35:
            yield edid, struct.unpack_from('<i', d, 120)[0] == 60


def test():
    rows = list(lists.armor_rows())
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as f:
        for r in rows:
            f.write('%r %r %d %d %d\n' % (r['dt'], r['dr'], r['slots'], 0x20 if r['power'] else 0, r['cond']))
    out = subprocess.run([os.path.join(ROOT, 'core-rules', 'out', 'test', 'toughness_test.exe'), f.name], capture_output=True, text=True, timeout=30)
    os.unlink(f.name)
    print(out.stderr.strip())
    got = [l.split() for l in out.stdout.splitlines()]
    made = [int(l[1]) for l in got if l[0] == 'A']
    bad = [(r['edid'], r['cond'], condition(r), m) for r, m in zip(rows, made) if condition(r) != m]
    shares = [l for l in got if l[0] == 'S']
    for _, creature, robot, w, dt, share in shares:
        want = 1.0 if creature == '0' else 1 / times(robot == '1', w in '24', float(dt))     # 2 energy weapon, 4 plasma grenade
        if abs(want - float(share)) > 1e-5:
            bad.append(('share', creature, robot, w, dt, share, want))
    if len(made) != len(rows) or len(shares) != 84 or ['W', '777'] not in got or out.returncode:
        bad.append(('the program did not answer for everything', len(made), len(rows), len(shares), out.returncode))
    kinds = dict(explosives())
    energy = sorted(e for e, yes in kinds.items() if yes)
    if not {'WeapGrenadePlasma', 'WeapMinePlasma'} <= set(energy) or any(kinds.get(e, True) for e in ('WeapGrenadeFrag', 'WeapGrenadePulse', 'WeapMinePulse')):
        bad.append(('the wrong explosives count as energy weapons', energy))
    print('%d explosives in the list, energy weapons against robots: %s' % (len(kinds), ', '.join(energy)))
    print('%d armors and %d damage shares compared; different: %d' % (len(made), len(shares), len(bad)))
    for b in bad[:20]:
        print('  ', b)
    return 1 if bad else 0


def page(path):
    out = ['# Every armor and creature with the proposed numbers (FO-046, FO-048)', '',
           'Made by `tools/core_rules/toughness_table.py page` from the installed list and the numbers in',
           '`core-rules/ngo_toughness.cpp`. A list to look things up in; the short proposal is `toughness-proposal.md`.', '']
    rows = [r for r in lists.armor_rows() if r['playable'] and r['slot'] != 'other' and r['full'] and r['cond'] > 0]
    for slot, title in (('body', 'Body armor'), ('head', 'Helmets and hats')):
        best = {}
        for r in rows:
            if r['slot'] == slot:
                best.setdefault((r['full'], r['cond'], condition(r)), r)
        out += ['## ' + title, '', '| Armor | Condition today | Proposed |', '| --- | --- | --- |']
        out += ['| %s%s | %d | %d |' % (r['full'], ' (power armor)' if r['power'] else '', r['cond'], condition(r))
                for r in sorted(best.values(), key=lambda r: (-condition(r), r['full']))] + ['']
    groups = collections.defaultdict(set)
    for r in lists.creature_rows():
        if r['full'] and r['health'] > 0:
            groups[(r['kind'] == 'robot', r['full'])].add((r['health'], r['dt']))
    for robot, title in ((False, 'Creatures'), (True, 'Robots and turrets')):
        out += ['## ' + title, '', '| Name | Health today | Acts like, energy weapons | Acts like, other weapons |', '| --- | --- | --- | --- |']
        for (rb, full), vals in sorted(groups.items(), key=lambda t: t[0][1]):
            if rb != robot:
                continue
            span = lambda f: '%d' % f[0] if f[0] == f[-1] else '%d to %d' % (f[0], f[-1])
            out.append('| %s | %s | %s | %s |' % (full, span(sorted(h for h, d in vals)),
                       span(sorted(round(h * times(robot, True, d)) for h, d in vals)), span(sorted(round(h * times(robot, False, d)) for h, d in vals))))
        out.append('')
    open(path, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    print('written', os.path.basename(path), len(out), 'lines')


if __name__ == '__main__':
    if sys.argv[1:2] == ['test']:
        sys.exit(test())
    page(sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'docs', 'toughness-proposal-lists.md'))
