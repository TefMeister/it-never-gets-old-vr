"""NV Combat and NV Workshop (momusdigital, FO-118 and FO-119) into the list, switched OFF in both profiles (2026-12-29).

    python install.py plugins             unpack both downloads into mods\\, make our VR settings, add the list lines
    python install.py built <mod> <dir>   move what a setup program built into mods\\<mod> and add its list line
    python install.py check               are all five there, off, and is nothing else in the lists changed?

Off means: Mod Organizer shows them unticked, the game does not see them. NV Workshop's plugin (NVWorkshop.esp) goes on
only together with its two mods. The two BUILT mods hold pieces made from the person's own Fallout 4: never upload them,
never let the Wabbajack list carry them (docs/wabbajack-packing.md).
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MO = Path("C:/Modlists/TTW VR")
MODS = MO / "mods"
KIT = Path("D:/TTW VR install kit/2026-12-29")
ZIP = "C:/Program Files/7-Zip/7z.exe"
PROFILES = ("TTW VR", "TTW VR - MCP")
BAK = ".bak-2026-12-29-fo4mods"
ABOVE = "Bridge - NV Destruction settings"        # the five go right above this line
SETTINGS = "Bridge - NV Combat settings for VR"
ORDER = [SETTINGS, "NV Combat Animations", "NV Combat", "NV Workshop pieces", "NV Workshop"]     # top wins
DOWNLOADS = {"NV Combat": "NV.Combat.0.1.0.pre-beta.zip", "NV Workshop": "NV.Workshop.0.1.0.zip"}
NOTES = {
    SETTINGS: "WABBAJACK_NOMATCH_INCLUDE OURS: NV Combat's settings with every part that moves the player's view, aim or "
              "body off, the headset does those (FO-118)",
    "NV Combat Animations": "BUILT on this PC from the person's own Fallout 4 by NV Combat's Animation Builder 0.1.0: never upload (FO-118)",
    "NV Combat": "momusdigital, github.com/momusdigital/nv-combat, pre-beta, never started here (FO-118)",
    "NV Workshop pieces": "BUILT on this PC from the person's own Fallout 4 by NV Workshop's setup 0.1.0: never upload (FO-119)",
    "NV Workshop": "momusdigital, github.com/momusdigital/nv-workshop, early beta, never started here (FO-119)",
}
# What the VR mod does itself, or what would move the view on a person's head. Everything about OTHER people stays on.
VR_OFF = {
    "General": ["bPipboyScreenRepair"],
    "AimModel": ["bEnabled", "bStraightShots", "bCrippledCone"],
    "Recoil": ["bEnabled"],
    "Sights": ["bEnabled"],
    "Movement": ["bEnabled", "bSpeeds", "bSprint", "bJump", "bHeadBob", "bLanding", "bStance", "bCameraSpring"],
    "Shot": ["bFireOnPress"],
    "Scope": ["bEnabled", "bCrippleWobble"],
    "Camera": ["bEnabled", "bHitShake", "bPlayerStaggers", "bExplosionShake", "bWeaponSway", "bSprintPose", "bFPPoses",
               "bFPView", "bFPJumpView", "bSprintFOV", "bLockRotateTranslate", "bBodyBehindEye", "bCoverPeek",
               "bCoverGunDown", "bF4ThirdPerson"],
    "Melee": ["bEnabled", "bBash", "bQuickThrow", "bF4BashDamage"],
    "Player": ["bMelee", "bMeleeDamage", "bBody", "bStride", "bStaggers", "bHardLanding"],
    "UseItem": ["bEnabled"],
    "Crosshair": ["bEnabled"],
    "Jump": ["bLandKick"],
    "Arc": ["bEnabled", "bTriggerThrow"],
    "FPAnim": ["bStagger", "bThrow"],
}
VR_ZERO = {"Camera": ["fFirstPersonFOV"]}         # a number whose 0 means "leave the game's own"


def vr_settings(text):
    """the mod's own settings file with VR_OFF and VR_ZERO set to 0; stops when a name is not in it"""
    want = {(s, k) for d in (VR_OFF, VR_ZERO) for s, ks in d.items() for k in ks}
    out, section = [], ""
    for line in text.splitlines():
        head = re.match(r"\s*\[(\w+)\]", line)
        if head:
            section = head[1]
        pair = re.match(r"(\s*)(\w+)(\s*=\s*)(\S+)(.*)$", line)
        if pair and (section, pair[2]) in want:
            want.discard((section, pair[2]))
            line = pair[1] + pair[2] + pair[3] + "0" + pair[5]
        out.append(line)
    if want:
        sys.exit("not in the settings file: %s" % sorted(want))
    return "\n".join(out) + "\n"


def meta(mod, version="0.1.0"):
    (MODS / mod / "meta.ini").write_text("[General]\nmodid=0\nversion=%s\ngameName=FalloutNV\ncomments=%s\n"
                                         % (version, NOTES[mod]), encoding="utf-8")


def list_lines():
    """every one of ours that is on disk gets its line, off, in ORDER; a backup of each list first"""
    for p in PROFILES:
        f = MO / "profiles" / p / "modlist.txt"
        if not Path(str(f) + BAK).exists():
            shutil.copy2(f, str(f) + BAK)
        lines = f.read_text(encoding="utf-8").splitlines()
        ours = [ln for ln in lines if ln[1:] in ORDER]
        there = {ln[1:]: ln for ln in ours}
        rest = [ln for ln in lines if ln[1:] not in ORDER]
        at = next(i for i, ln in enumerate(rest) if ln[1:] == ABOVE)
        rest[at:at] = [there.get(m, "-" + m) for m in ORDER if (MODS / m).is_dir()]
        f.write_text("\n".join(rest) + "\n", encoding="utf-8", newline="\r\n")


def plugins():
    for mod, name in DOWNLOADS.items():
        if (MODS / mod).exists():
            sys.exit("%s is there already" % mod)
        with tempfile.TemporaryDirectory(dir=MO.parent) as tmp:
            subprocess.run([ZIP, "x", "-y", "-bso0", "-bsp0", "-o" + tmp, str(KIT / name)], check=True)
            (MODS / mod).mkdir()
            for part in Path(tmp).iterdir():
                shutil.move(str(part), MODS / mod / part.name)
        for exe in (MODS / mod).rglob("*.exe"):       # the setup program stays in the kit, the game never needs it
            exe.unlink()
        meta(mod)
    src = (MODS / "NV Combat/NVSE/Plugins/NVCombat.ini").read_text(encoding="utf-8")
    dest = MODS / SETTINGS / "NVSE/Plugins/NVCombat.ini"
    dest.parent.mkdir(parents=True)
    dest.write_text(vr_settings(src), encoding="utf-8", newline="\r\n")
    meta(SETTINGS, "2026-12-29")
    list_lines()
    check()


def built(mod, folder):
    if mod not in ORDER or not Path(folder).is_dir() or (MODS / mod).exists():
        sys.exit("no: %s, %s" % (mod, folder))
    shutil.move(str(folder), MODS / mod)
    meta(mod)
    list_lines()
    check()


def check():
    for p in PROFILES:
        d = MO / "profiles" / p
        now = (d / "modlist.txt").read_text(encoding="utf-8").splitlines()
        old = Path(str(d / "modlist.txt") + BAK).read_text(encoding="utf-8").splitlines()
        assert [ln for ln in now if ln[1:] not in ORDER] == old, p + ": another line changed"
        ours = [ln for ln in now if ln[1:] in ORDER]
        assert all(ln[0] == "-" for ln in ours), p + ": one is on"
        esp = "nvworkshop.esp" in (d / "plugins.txt").read_text(encoding="utf-8", errors="replace").lower()
        assert not esp, p + ": NVWorkshop.esp is on"
        print("%s: %d of 5 in the list, all off, nothing else changed" % (p, len(ours)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["plugins"]:
        plugins()
    elif a[:1] == ["built"] and len(a) == 3:
        built(a[1], a[2])
    elif a[:1] == ["check"]:
        check()
    else:
        sys.exit(__doc__)
