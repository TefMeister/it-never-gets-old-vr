import json, sys
from collections import Counter
SK = ['Barter','Big Guns','Energy Weapons','Explosives','Lockpick','Medicine','Melee Weapons','Repair','Science','Guns','Sneak','Speech','Survival','Unarmed']
d = json.load(open(sys.argv[1], encoding='utf-8'))
for k, v in sorted(d.items(), key=lambda kv: kv[1]['skill']):
    print('=== %s | %s "%s" %s script=%s' % (SK[v['skill']], v['edid'], v['name'], k, v['script']))
    pl = [u for u in v['uses'] if u['how'] == 'placed']
    c = Counter((u['origin'], u['starts_disabled'], bool(u['enable_parent'])) for u in pl)
    print('  placed %d (copies %d):' % (len(pl), sum(u['count'] for u in pl)), dict(c))
    for u in pl:
        if u['starts_disabled'] or u['enable_parent'] or u['count'] != 1 or u['in_file'] != u['origin']:
            print('    !', u['ref'], u['ref_edid'], u['where'], 'x%d' % u['count'], 'disabled' if u['starts_disabled'] else '', u['enable_parent'] or '', u['in_file'])
    for u in v['uses']:
        if u['how'] != 'placed':
            x = {a: b for a, b in u.items() if a not in ('how', 'in_file')}
            print('  ', u['how'], json.dumps(x)[:700])
