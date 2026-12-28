"""blend_tree.py -- a finished swaying tree as a Blender file with its joints, and a look at it moving. No window:

    blender -b --factory-startup -P blend_tree.py -- <data.json> <texture folder> <out.blend> <out.png> [frames folder]

Every joint is one bone; its motion is an ordinary rotation curve that repeats, so it can be tuned by hand in Blender.
The picture: the tree; the same view with what moved between two moments painted red.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

data, texdir, blend, png = sys.argv[sys.argv.index('--') + 1:][:4]
frames = (sys.argv[sys.argv.index('--') + 1:] + [None])[4]
J = json.load(open(data))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 24
sc.frame_end = 24 * 12
files = {n.lower(): os.path.join(r, n) for r, _, ns in os.walk(texdir) for n in ns}

arm = bpy.data.objects.new('Joints', bpy.data.armatures.new('Joints'))
sc.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT')
for n, j in J['joints'].items():
    b = arm.data.edit_bones.new(n)
    b.head = j['at']
    b.tail = Vector(j['at']) + Vector((0, 1, 0)) * 20       # along +Y with no roll: the bone's axes are the world's
    b.roll = 0
bpy.ops.object.mode_set(mode='POSE')
act = bpy.data.actions.new('Sway')
arm.animation_data_create().action = act
for n, j in J['joints'].items():
    pb = arm.pose.bones[n]
    pb.rotation_mode = 'QUATERNION'
    for t, w, x, y, z in j['keys']:
        pb.rotation_quaternion = (w, x, y, z)
        pb.keyframe_insert('rotation_quaternion', frame=1 + t * sc.render.fps, group=n)
curves = act.fcurves if hasattr(act, 'fcurves') else [c for l in act.layers for s in l.strips for bag in s.channelbags for c in bag.fcurves]
for c in curves:
    c.modifiers.new('CYCLES')
    for k in c.keyframe_points:
        k.interpolation = 'LINEAR'
bpy.ops.object.mode_set(mode='OBJECT')

for m in J['meshes']:
    me = bpy.data.meshes.new(m['name'])
    me.from_pydata(m['v'], [], m['t'])
    uv = me.uv_layers.new()
    for l in me.loops:
        u = m['uv'][l.vertex_index]
        uv.data[l.index].uv = (u[0], 1 - u[1])
    mat = bpy.data.materials.new(m['tex'])
    mat.use_nodes = True
    nt = mat.node_tree
    b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value = 1
    path = files.get(os.path.basename(m['tex'].replace('\\', '/')).lower())
    if path:
        i = nt.nodes.new('ShaderNodeTexImage')
        i.image = bpy.data.images.load(path)
        nt.links.new(i.outputs[0], b.inputs['Base Color'])
        if m['alpha']:
            c = nt.nodes.new('ShaderNodeMath')
            c.operation = 'GREATER_THAN'
            c.inputs[1].default_value = .5
            nt.links.new(i.outputs[1], c.inputs[0])
            nt.links.new(c.outputs[0], b.inputs['Alpha'])
    me.materials.append(mat)
    o = bpy.data.objects.new(m['name'], me)
    sc.collection.objects.link(o)
    groups = {}
    for i, pairs in enumerate(m['who']):
        for name, share in pairs:
            groups.setdefault(name, []).append((i, share))
    for name, corners in groups.items():
        g = o.vertex_groups.new(name=name)
        for i, share in corners:
            g.add([i], share, 'REPLACE')
    if any(w in J['joints'] for w in groups):
        mod = o.modifiers.new('Joints', 'ARMATURE')
        mod.object = arm

v = [p for m in J['meshes'] for p in m['v']]
lo, hi = min(p[2] for p in v), max(p[2] for p in v)
wide = max(math.hypot(p[0], p[1]) for p in v)
w = bpy.data.worlds.new('Sky')
sc.world = w
w.use_nodes = True
w.node_tree.nodes[0].inputs[0].default_value = (.75, .8, .9, 1)
sun = bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN'))
sun.data.energy = 3
sun.rotation_euler = (.8, .2, .5)
sc.collection.objects.link(sun)
cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera'))
cam.data.clip_end = 1e5
cam.data.lens = 35
cam.location = (0, -(hi - lo) * .75 - wide, lo + 120)       # a person's eyes, looking up into the crown
mid = Vector((0, 0, lo + (hi - lo) * .62))
cam.rotation_euler = (mid - cam.location).to_track_quat('-Z', 'Y').to_euler()
sc.collection.objects.link(cam)
sc.camera = cam
for e in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
    try:
        sc.render.engine = e
        break
    except TypeError:
        pass
sc.view_settings.view_transform = 'Standard'
try:
    sc.eevee.taa_render_samples = 16
except AttributeError:
    pass
sc.render.resolution_x, sc.render.resolution_y = 640, 800
bpy.ops.wm.save_as_mainfile(filepath=blend)
shots = []
for k, fr in enumerate((1, 70)):
    sc.frame_set(fr)
    sc.render.filepath = png[:-4] + '_%d.png' % k
    bpy.ops.render.render(write_still=True)
if frames:
    sc.render.resolution_x, sc.render.resolution_y = 480, 600
    sc.frame_step = 1
    sc.frame_end = 24 * 6
    sc.render.filepath = os.path.join(frames, 'f_')
    bpy.ops.render.render(animation=True)
