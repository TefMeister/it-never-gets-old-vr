"""Sets the TTW VR profile's game INIs: Best of Times' FalloutCustom.ini, music off, own save folder."""
import re
from pathlib import Path

MO = Path("C:/Modlists/TTW VR")
OLD, NEW = MO / "profiles/Default", MO / "profiles/TTW VR"
if OLD.exists() and not NEW.exists():
    OLD.rename(NEW)
P = NEW

CUSTOM = """[Audio]
bMultiThreadAudio=1
bUseAudioDebugInformation=0
iAudioCacheSize=16384
iMaxSizeForCachedSound=2048

[BackgroundLoad]
bSelectivePurgeUnusedOnFastTravel=1
bBackgroundLoadLipFiles=1

[Controls]
fForegroundMouseAccelBase=0
fForegroundMouseAccelTop=0
fForegroundMouseBase=0
fForegroundMouseMult=0

[Display]
bFull Screen=1
iPresentInterval=1
iTexMipMapSkip=0
bDrawShadows=0
iActorShadowCountInt=0
iActorShadowCountExt=0
fDefaultWorldFOV=75.0000
fDefault1stPersonFOV=55.0000
fPipboy1stPersonFOV=47.0

[General]
bPreemptivelyUnloadCells=1
iNumHWThreads=3
SCharGenQuest=001FFFF8
SIntroMovie=
SLocalSavePath=Saves\\TTW VR\\

[Grass]
fGrassWindMagnitudeMin=1.25
fGrassWindMagnitudeMax=31.25
fGrassStartFadeDistance=11200
b30GrassVS=1

[Water]
bForceHighDetailReflections=0

[BlurShaderHDR]
bDoHighDynamicRange=1

[BlurShader]
bUseBlurShader=0

[PipBoy]
fLightEffectFadeDuration=400
"""


def set_key(path, section, key, value):
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    sec = None
    for i, ln in enumerate(lines):
        m = re.match(r"\s*\[(.+)\]", ln)
        if m:
            sec = m.group(1)
        elif sec and sec.lower() == section.lower() and ln.split("=", 1)[0].strip().lower() == key.lower():
            lines[i] = f"{key}={value}"
            break
    else:
        for i, ln in enumerate(lines):
            if ln.strip().lower() == f"[{section.lower()}]":
                lines.insert(i + 1, f"{key}={value}")
                break
        else:
            lines += ["", f"[{section}]", f"{key}={value}"]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


(P / "falloutcustom.ini").write_text(CUSTOM, encoding="utf-8")
for f in ("fallout.ini", "falloutprefs.ini"):
    set_key(P / f, "General", "SLocalSavePath", "Saves\\TTW VR\\")
for f in ("fallout.ini", "falloutprefs.ini"):
    set_key(P / f, "Audio", "fDefaultMusicVolume", "0.0000")
    set_key(P / f, "Audio", "fMainMenuMusicVolume", "0.0")
ini = MO / "ModOrganizer.ini"
t = ini.read_text(encoding="utf-8")
t = t.replace("selected_profile=@ByteArray(Default)", "selected_profile=@ByteArray(TTW VR)")
ini.write_text(t, encoding="utf-8")
print(sorted(x.name for x in P.iterdir()))
