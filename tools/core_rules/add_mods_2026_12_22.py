# One-off, 2026-12-22: wire the four downloads Tefa named into both profiles. Backs up every file it changes.
import os, re, shutil, struct
MO = 'C:/Modlists/TTW VR'
mods = MO + '/mods'
def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8', newline='\r\n').write(text)
# our own settings mods (the downloads stay as downloaded)
src = open(mods + '/NV Destruction/NVSE/Plugins/NVDestruction.ini', encoding='utf-8').read()
assert 'bCollapseShake=1' in src
w(mods + '/Bridge - NV Destruction settings/NVSE/Plugins/NVDestruction.ini', src.replace('bCollapseShake=1', 'bCollapseShake=0'))
t = open(mods + '/Titans of The New West INI/config/TNW_Titans.ini', encoding='utf-8').read()
for a, b in (('iBloodSplatters = 0', 'iBloodSplatters = 2'), ('iExplosionShake = 0', 'iExplosionShake = 2'),
             ('iFootstepCameraShake = 1', 'iFootstepCameraShake = 0'), ('iLandingCameraShake = 1', 'iLandingCameraShake = 0')):
    assert a in t, a
    t = t.replace(a, b)
w(mods + '/Bridge - Titans settings for VR/config/TNW_Titans.ini', t)
for p in ('TTW VR', 'TTW VR - MCP'):
    d = MO + '/profiles/' + p
    for f in ('modlist.txt', 'plugins.txt', 'loadorder.txt'):
        if os.path.exists(d + '/' + f): shutil.copy2(d + '/' + f, d + '/' + f + '.bak-2026-12-22')
    L = open(d + '/modlist.txt', encoding='utf-8').read().splitlines()
    i = L.index('+TTWVR')
    L[i:i + 1] = ['+Bridge - Titans settings for VR', '+Titans of The New West INI', '+Titans of The New West',
                  '+Bridge - NV Destruction settings', '+NV Destruction', '+TTWVR 2026-12-21', '-TTWVR']
    open(d + '/modlist.txt', 'w', encoding='utf-8', newline='\r\n').write('\n'.join(L) + '\n')
    for f in ('plugins.txt', 'loadorder.txt'):
        if os.path.exists(d + '/' + f):
            s = open(d + '/' + f, encoding='utf-8').read().rstrip('\n')
            if 'Titans of The New West.esp' not in s:
                open(d + '/' + f, 'w', encoding='utf-8', newline='\r\n').write(s + '\nTitans of The New West.esp\n')
    print(p, 'done')
b = open(mods + '/Titans of The New West/Titans of The New West.esp', 'rb').read(600)
print('Titans masters:', re.findall(rb'MAST..([^\0]+)', b))
