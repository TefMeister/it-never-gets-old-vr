"""to_blend_data.py -- hand a finished swaying tree to Blender: python to_blend_data.py <swaying.nif> <out.json>"""
import json
import sys

import numpy as np

from branches import shapes
from check_sway import read_skin
from nifgeo import load

f = load(sys.argv[1])
joints, meshes = {}, []
for s in shapes(f):
    b = f.blocks[s['index']]
    who = [''] * len(s['v'])
    if b['Skin Instance'] >= 0:
        _, bones, data, *_ = read_skin(f, b)
        for n, d in zip(bones, data):
            for i in d[5]['i']:
                who[int(i)] = f.blocks[n]['Name']
            c = f.blocks[n]['Controller']
            if c >= 0:
                keys = f.blocks[f.blocks[f.blocks[c]['Interpolator']]['Data']]['Rotations']['keys']
                joints[f.blocks[n]['Name']] = dict(at=f.blocks[n]['Translation'], loop=f.blocks[c]['Stop Time'],
                                                   keys=[[k['time'], *k['value']] for k in keys])
    meshes.append(dict(name=s['name'], tex=s['tex'], alpha=bool(s['alpha']), v=s['v'].round(4).tolist(),
                       t=np.asarray(s['t']).tolist(), uv=s['uv'].round(5).tolist(), who=who))
json.dump(dict(joints=joints, meshes=meshes), open(sys.argv[2], 'w'))
