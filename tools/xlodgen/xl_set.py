"""Set xLODGen's LODGen Options by Win32 messages (no mouse, no focus).
usage: xl_set.py terrain | objects | read
Positions are the dialog-relative spots at 100% scale (read 2026-12-08 from xLODGen 132, FNV mode).
Values: it-never-gets-old-vr docs/ttw-vr-mod-trail.md section 6b (the VNV LOD guide's pictures).
"""
import sys, ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(2)
import win32gui, win32con

DLG = 'LODGen Options'
# name: (x, y) relative to the dialog's top-left at 100% scale
SPOTS = {
    'level': (504, 331), 'quality': (469, 359), 'maxvert': (561, 359), 'optimize': (667, 359),
    'diff_size': (485, 385), 'diff_fmt': (587, 385), 'bright': (485, 407), 'contrast': (587, 407),
    'gamma': (688, 407), 'norm_size': (484, 436), 'norm_fmt': (588, 436), 'vcol': (559, 468),
    'def_diff': (681, 468), 'def_norm': (775, 468),
    'atlas_w': (487, 75), 'atlas_h': (550, 75), 'maxtex': (488, 100), 'uv': (606, 100), 'alpha': (771, 100),
    'obj_diff': (488, 124), 'obj_norm': (593, 124), 'obj_spec': (771, 124),
    'tree_bright': (425, 236), 'tree_diff': (488, 263), 'tree_norm': (593, 263),
}
# checkboxes with the same caption, told apart by spot
CB_SPOTS = {'mip_diff': (649, 388), 'mip_norm': (650, 437)}

def find_dlg():
    res = []
    win32gui.EnumWindows(lambda h, _: res.append(h) if win32gui.IsWindowVisible(h) and win32gui.GetWindowText(h) == DLG else None, None)
    return res[0]

H = find_dlg()
L, T, R, B = win32gui.GetWindowRect(H)
SCALE = (R - L) / 848.0

def kids():
    o = []
    win32gui.EnumChildWindows(H, lambda c, _: o.append(c), None)
    return [c for c in o if win32gui.IsWindowVisible(c)]

def at(x, y, classes=('TComboBox', 'TEdit')):
    best = None
    for c in kids():
        if win32gui.GetClassName(c) not in classes:
            continue
        l, t, _, _ = win32gui.GetWindowRect(c)
        d = abs((l - L) / SCALE - x) + abs((t - T) / SCALE - y)
        if best is None or d < best[0]:
            best = (d, c)
    if best is None or best[0] > 8:
        raise SystemExit('no control near %s,%s (best %s)' % (x, y, best))
    return best[1]

def by_caption(cap, spot=None):
    hits = [c for c in kids() if win32gui.GetClassName(c) == 'TCheckBox' and ' '.join(win32gui.GetWindowText(c).replace('&', '').split()) == cap]
    if spot:
        return at(spot[0], spot[1], ('TCheckBox',))
    if len(hits) != 1:
        raise SystemExit('caption %r found %d times' % (cap, len(hits)))
    return hits[0]

def combo_items(c):
    n = win32gui.SendMessage(c, win32con.CB_GETCOUNT, 0, 0)
    out = []
    for i in range(n):
        ln = win32gui.SendMessage(c, win32con.CB_GETLBTEXTLEN, i, 0)
        buf = ctypes.create_unicode_buffer(ln + 1)
        ctypes.windll.user32.SendMessageW(c, win32con.CB_GETLBTEXT, i, buf)
        out.append(buf.value)
    return out

def get(name):
    c = at(*SPOTS[name])
    if win32gui.GetClassName(c) == 'TEdit':
        return win32gui.GetWindowText(c)
    cur = win32gui.SendMessage(c, win32con.CB_GETCURSEL, 0, 0)
    items = combo_items(c)
    return items[cur] if 0 <= cur < len(items) else '?'

def setv(name, val):
    c = at(*SPOTS[name])
    if win32gui.GetClassName(c) == 'TEdit':
        ctypes.windll.user32.SendMessageW(c, win32con.WM_SETTEXT, 0, str(val))
    else:
        items = combo_items(c)
        if str(val) not in items:
            raise SystemExit('%s: %r not in %s' % (name, val, items[:20]))
        win32gui.SendMessage(c, win32con.CB_SETCURSEL, items.index(str(val)), 0)
        parent = win32gui.GetParent(c)
        win32gui.SendMessage(parent, win32con.WM_COMMAND, (win32con.CBN_SELCHANGE << 16), c)
    got = get(name)
    if got != str(val):
        raise SystemExit('%s: wanted %r, reads %r' % (name, val, got))

def tick(cap, want, spot=None):
    c = by_caption(cap, CB_SPOTS.get(spot) if spot else None)
    if not win32gui.IsWindowEnabled(c):
        if win32gui.SendMessage(c, win32con.BM_GETCHECK, 0, 0) == want:
            return  # greyed out but already as wanted
        raise SystemExit('checkbox %r is greyed out' % cap)
    if win32gui.SendMessage(c, win32con.BM_GETCHECK, 0, 0) != want:
        win32gui.SendMessage(c, win32con.BM_CLICK, 0, 0)
    if win32gui.SendMessage(c, win32con.BM_GETCHECK, 0, 0) != want:
        raise SystemExit('checkbox %r did not change' % cap)

def state(cap, spot=None):
    c = by_caption(cap, CB_SPOTS.get(spot) if spot else None)
    return win32gui.SendMessage(c, win32con.BM_GETCHECK, 0, 0)

LEVELS = {  # level: (quality, optimize unseen, diffuse size, normal size)
    'LOD4': (10, 'off', 512, 512), 'LOD8': (15, 'on', 256, 256),
    'LOD16': (20, 'on', 256, 256), 'LOD32': (25, 'on', 256, 256),
}

def terrain():
    tick('Objects LOD', 0); tick('Trees LOD', 0); tick('Terrain LOD', 1); tick('Height maps', 0)
    for lvl, (q, opt, ds, ns) in LEVELS.items():
        setv('level', lvl)
        setv('quality', q); setv('maxvert', 32767); setv('optimize', opt)
        tick('Build meshes', 1)
        if lvl == 'LOD4':  # these two boxes exist only on LOD4
            tick('Protect Borders', 1); tick('Hide Quads', 1)
        tick('Build diffuse', 1); setv('diff_size', ds); setv('diff_fmt', 'DXT1'); tick('MipMap', 1, 'mip_diff')
        setv('bright', 0); setv('contrast', 0); setv('gamma', '1.00')
        tick('Build normal', 1); setv('norm_size', ns); setv('norm_fmt', 'DXT5'); tick('MipMap', 1, 'mip_norm')
        tick('Raise steepness', 1)
        tick('Bake normal-maps', 1); tick('Bake specular', 1)
        setv('vcol', '1.00'); setv('def_diff', 4); setv('def_norm', 4)
    read()

def objects():
    tick('Terrain LOD', 0); tick('Objects LOD', 1); tick('Trees LOD', 1)
    tick('Build atlas', 1); setv('atlas_w', 8192); setv('atlas_h', 8192); setv('maxtex', 2048)
    setv('obj_diff', 'DXT5'); setv('obj_norm', 'DXT5'); tick('Keep Specular', 1); setv('obj_spec', 'BC5')
    setv('uv', '1.0'); setv('alpha', 128)
    tick('No vertex colors', 0); tick('Allow double sided', 0)
    setv('tree_bright', 0); setv('tree_diff', 'DXT5'); tick('Generate as Objects LOD', 0); tick('Normal', 0)
    read()

def read():
    for cap in ('Objects LOD', 'Trees LOD', 'Terrain LOD', 'Occlusion'):
        print(cap, state(cap))
    if state('Objects LOD'):
        print('objects:', {k: get(k) for k in ('atlas_w', 'atlas_h', 'maxtex', 'uv', 'alpha', 'obj_diff', 'obj_norm', 'obj_spec')},
              'keepspec', state('Keep Specular'), 'novcol', state('No vertex colors'), 'dbl', state('Allow double sided'))
    if state('Trees LOD'):
        print('trees:', get('tree_bright'), get('tree_diff'), 'asobj', state('Generate as Objects LOD'), 'normal', state('Normal'))
    if state('Terrain LOD'):
        for lvl in LEVELS:
            setv('level', lvl)
            print(lvl, {k: get(k) for k in ('quality', 'maxvert', 'optimize', 'diff_size', 'diff_fmt', 'bright', 'contrast', 'gamma',
                                             'norm_size', 'norm_fmt', 'vcol', 'def_diff', 'def_norm')},
                  {c: state(c) for c in (('Protect Borders', 'Hide Quads') if lvl == 'LOD4' else ()) + ('Build meshes', 'Build diffuse', 'Build normal',
                                         'Raise steepness', 'Bake normal-maps', 'Bake specular')},
                  'mip', state('MipMap', 'mip_diff'), state('MipMap', 'mip_norm'))

{'terrain': terrain, 'objects': objects, 'read': read}[sys.argv[1]]()
