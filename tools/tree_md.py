# trees.json -> the job list (markdown) for FO-024, swaying branches
import json, re, sys
rows = json.load(open(sys.argv[1], encoding='utf-8'))
out = sys.argv[2]
FALSE = re.compile(r'BusHulk|Spinebreaker', re.I)
spt = [r for r in rows if r['model'].lower().endswith('.spt')]
nif = [r for r in rows if not r['model'].lower().endswith('.spt') and not FALSE.search(r['model'])
       and r['FO3'] + r['NV'] + r['other'] > 0]
tot = sum(r['FO3'] + r['NV'] + r['other'] for r in nif)
L = []
L.append('# Every tree and bush to give swaying branches (FO-024)\n')
L.append('Made 2026-12-08 from the `TTW VR - MCP` load order (27 plugins: the base game, both DLC sets, TTW, YUP, the far-view '
         'plugins, Vurt\'s WFO and the TTW DC Flora Overhaul Forested Edition), by reading every still object\'s and tree '
         'record\'s winning model and counting every placed copy (deleted ones left out). Tefa, 2026-12-08: "can you get all '
         'the trees that need doing that for FO3 and NV, and that will be our next job however long that takes". '
         '**A mod added later to the list that brings its own trees adds rows: run the list again** '
         '(`tools/tree_list.py`, then `tools/tree_md.py`).\n')
L.append('How each is done (route 3, chosen 2026-12-08): in Blender, together, the branch part of the model is cut into '
         'its branches, each with its pivot where it meets the trunk; our in-game add-on sways each branch a little every '
         'frame on its own uneven rhythm. The first one is a trial on one Forested Edition pine (see the board).\n')
L.append('**%d models, %d placed copies** (FO3 side %d, NV side %d, added by flora mods %d). FO3 = placed by Fallout3.esm '
         'and its DLC, NV = by FalloutNV.esm and its DLC, mods = placed by a mod\'s own plugin (Vurt\'s WFO, the Forested '
         'Edition, TTW).\n' % (len(nif), tot, sum(r['FO3'] for r in nif), sum(r['NV'] for r in nif), sum(r['other'] for r in nif)))
L.append('Left out: the engine\'s own SpeedTree plants (%s: %d placed copies), which should already move in the wind (the engine's own SpeedTree wind; NOT checked in this game yet: look at one before counting them done); cacti, '
         'agave, stumps, logs, planters, poles and far-view (LOD) models.\n' % (
             ', '.join(r['model'].strip('\\') for r in spt), sum(r['FO3'] + r['NV'] + r['other'] for r in spt)))
L.append('| # | model | FO3 | NV | mods | running share | record(s) |')
L.append('| --- | --- | ---: | ---: | ---: | ---: | --- |')
run = 0
for i, r in enumerate(nif, 1):
    n = r['FO3'] + r['NV'] + r['other']
    run += n
    recs = '; '.join(r['bases'][:3]) + (' (+%d more)' % (len(r['bases']) - 3) if len(r['bases']) > 3 else '')
    L.append('| %d | `%s` | %d | %d | %d | %d %% | %s |' % (i, r['model'], r['FO3'], r['NV'], r['other'],
                                                          round(100 * run / tot), recs.replace('|', '/')))
open(out, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
k80 = next(i for i in range(1, len(nif) + 1) if sum(x['FO3'] + x['NV'] + x['other'] for x in nif[:i]) >= 0.8 * tot)
k95 = next(i for i in range(1, len(nif) + 1) if sum(x['FO3'] + x['NV'] + x['other'] for x in nif[:i]) >= 0.95 * tot)
print(len(nif), 'models', tot, 'copies; 80 %% in the first %d, 95 %% in the first %d' % (k80, k95))
