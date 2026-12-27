"""pick.py -- which of the surveyed trees get joints, and how many. Writes trees.tsv, the list build_mod.py works from.

    python pick.py <survey.tsv> <folder from collect.py> <trees.tsv>

Only trees and bushes with leaves or needles (Tefa 2026-12-27). What is a leaf was decided by looking at every see-through
texture once (2026-12-27, 126 of them); a new flora mod brings new names: look at them and add them here.
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

LEAVES = '''vurt_pineatlas01 vurt_conifer vurt_aspleaves02 vurt_aspleaves01 vurt_wtreeleaves treejoshleaf dlc04canopy01 vurtdwfir01
vurtdwfir02 fir02 nvhoneymesquiteflowers_1 nvhoneymesquiteleaves_1 nvdlc02treeleafzv nvdlc02treeleaf2 nvdlc02treeleaf2zv nvdlc02treeleaf
nvdlc02westernredcedarneedleszm westernredcedarneedlesz_1 vurt_needles051 vurt_jtreetop42x vurt_mojbush02 vurt_ffleavesg2
vurt_bushpine vurt_cbush vurt_cbush2 vurt_cbush3 vurt_cbush4 v_reeds vurt_juniperbranch2 vurt_juniperleaves2 vurt_juniperleaves3
vurt_needlesyel nvqueenpalmfrond nvsagopalmfrond_1 nvdatepalmfrond vurt_valeaves1 nvitaliancypressneedles01 nvitaliancypressneedles02
vurt_yuccaflower vurt_junip1 vurt_bristneedles1 nvficusleaves01 nvficusleaves02 vurt_jacobspine vurt_cleaves vurt_mojavepine
vurt_greybranchpineside vurt_greybranchpine vurt_saleaves02 vurt_ujleavesyellow vurt_naturalpine7b vurt_naturalpine7 vurt_naturalpine6
v_pinelush01 vurt_barebarkpinetop vurt_wgpine042 vurt_sadeadleaves vurt_desertwleaves vurt_desertwleaves2 vurt_bristlepinetop
nvgraybirchleaves01 nvgraybirchleaves02 vurt_bconeatlas vurt_pinetop v_bristbranch2 vurt_mesquiteleaves02
vurt_yuccaleavesc vurt_yuccaleavesc1 vurt_yuccaleavesd vurt_yuccabarkalpha21'''.split()
STIFF = {'yucca', 'cacti', 'coyotetobacco'}     # rosettes and cactuses: stiff, on the ground, nothing to bend
FLOWERPOT = 'vurt_yucca.nif'                    # the pot swayed
LEAF_SHARE = 0.10       # of the see-through faces: less than this and the tree counts as bare (its own job, FO-097)
MOST_DRAWS = 6          # every draw costs time in every picture, for every copy in view
AS_SEEN = {'treedead01dc.nif': 9, 'treewastelandevergreen04dc.nif': 7}    # on in Tefa's game since 2026-12-27 with a joint for every branch: not changed before the word on them
SMALL = 300.0           # units (4.3 m): on a bush this low nobody can tell 17 joints from 100
SMALL_JOINTS = 17
WORST_GAP = 10.0        # a branch that starts further than this from any trunk would tear off it


def leaf_share(path):
    from branches import shapes
    from nifgeo import load
    leaf = clear = 0
    for s in shapes(load(path)):
        if s['alpha']:
            clear += len(s['t'])
            leaf += len(s['t']) * (os.path.basename(s['tex'].replace('\\', '/')).lower().rsplit('.', 1)[0] in LEAVES)
    return leaf / clear if clear else 0.0


def why_not(model, d, share):
    name = model.split('\\')[-1]
    if d['ctrl'] == '1':
        return 'moves already (the game made it so)'
    if name == FLOWERPOT or any(w in name for w in STIFF) and 'branchy' not in name:
        return 'a stiff plant, not a tree'
    if share < LEAF_SHARE:
        return 'no leaves'
    if int(d['branches']) == 0:
        return 'no branches'
    if float(d['gap']) > WORST_GAP:
        return 'branches hang loose'
    return ''


def main():
    survey, src, out = sys.argv[1:]
    rows = [l.rstrip('\n').split('\t') for l in open(survey, encoding='utf-8')]
    rows = [dict(zip(rows[0], r)) for r in rows[1:]]
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        share = list(pool.map(leaf_share, [os.path.join(src, r['model'].replace('\\', os.sep)) for r in rows]))
    tally = {}
    with open(out, 'w', encoding='utf-8', newline='\n') as o:
        o.write('# model\tcopies placed\tjoints at most (0 = one per branch)\tdraws at most\tleft out because\n')
        for d, s in zip(rows, share):
            no = why_not(d['model'], d, s)
            joints = SMALL_JOINTS if float(d['height']) < SMALL else 0
            o.write('\t'.join([d['model'], d['placed'], '' if no else str(joints), '' if no else str(AS_SEEN.get(d['model'].split('\\')[-1], MOST_DRAWS)), no]) + '\n')
            t = tally.setdefault(no or 'GETS JOINTS', [0, 0])
            t[0] += 1; t[1] += int(d['placed'])
    for k, (n, c) in sorted(tally.items(), key=lambda x: -x[1][1]):
        print('%4d trees, %6d copies: %s' % (n, c, k))


if __name__ == '__main__':
    main()
