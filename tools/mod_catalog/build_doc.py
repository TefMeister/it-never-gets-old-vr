import glob, json, sys

here = sys.argv[1]
out = sys.argv[2]
rows = json.load(open(here + "/mods.json", encoding="utf-8"))
desc = {}
for f in sorted(glob.glob(here + "/desc*.tsv")):
    for line in open(f, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line:
            continue
        i, d = line.split("\t", 1)
        desc[int(i)] = d
missing = [i for i in range(len(rows)) if i not in desc]
assert not missing, missing

RUNG = {"01": "1", "02": "2", "03": "3", "04": "4", "05": "5", "06": "6", "07": "7",
        "08a": "8a", "08b": "8b", "08c": "8c"}


def rung(i, r):
    if r["rung"] in RUNG:
        return RUNG[r["rung"]]
    if r["main"] == "off":
        return "off"
    return "off in VR"


ours_extra = [
    ("Bridge - smooth sky", "tests V and Y, VR and flat", "Fine grain added in a copy of the tonemapper shader so the sky's rings at dawn and dusk turn into a smooth fade (FO-012)."),
    ("Bridge - smooth sky (strong)", "flat test V", "The 2.5-strength copy Tefa called \"a whole lot better\" in flat; the plain one above was then rebuilt at that strength."),
    ("Bridge - water fades into the far look", "test Y, VR and flat", "The near water fades into the far water's look before the border, so the hard line through lakes is gone; also closes the black hairline (FO-002)."),
    ("Bridge - water joins at the border", "flat test X", "An earlier try at the same water line (kept, not used)."),
    ("Bridge - slower days", "test Y and T", "The clock runs 30 % slower, dawn and dusk slower again (FO-019)."),
    ("Bridge - picture test DLSS off 150", "off", "A one-off picture test (no upscaler, 150 %). Proved DLSS Quality looks better. Kept off."),
    ("Bridge desk test - ...", "simulator only", "Eight helpers for Claude's tests on the pretend headset (load the save by itself, measure water and sky). Never in a profile Tefa plays."),
]

L = []
L.append("# It Never Gets Old VR: what every mod does")
L.append("")
L.append("One plain line per mod, in Mod Organizer's order, written 2026-12-06 from each mod's own Nexus page. "
         "**Rung** = the first VR test step (rung) that switches the mod on: 1 = TTW + the VR mod + the bare essentials, "
         "8c = the whole list. \"off in VR\" = on in the flat list, kept off in VR on purpose.")
L.append("")
L.append(f"{len([r for r in rows if r['main'] != 'absent'])} mods from the list itself, plus TTWVR and our own add-ons.")
L.append("")
L.append("## Ours and the VR mod (at the top of every VR rung)")
L.append("")
L.append("| Mod | Rung | What it does |")
L.append("| --- | --- | --- |")
for i, r in enumerate(rows):
    if r["main"] == "absent":
        L.append(f"| {r['mod']} | {rung(i, r)} | {desc[i]} |")
L.append("")
L.append("Our add-ons that are only in test profiles so far (not yet in the rungs):")
L.append("")
L.append("| Mod | Where | What it does |")
L.append("| --- | --- | --- |")
for m, w, d in ours_extra:
    L.append(f"| {m} | {w} | {d} |")
sec = None
n = 0
for i, r in enumerate(rows):
    if r["main"] == "absent":
        continue
    if r["section"] != sec:
        sec = r["section"]
        count = sum(1 for x in rows if x["section"] == sec and x["main"] != "absent")
        L.append("")
        L.append(f"## {sec.title()} ({count})")
        L.append("")
        L.append("| # | Mod | Rung | What it does |")
        L.append("| --- | --- | --- | --- |")
    n += 1
    name = r["mod"].replace("|", "/")
    if r["nexus"] and r["nexus"] not in ("0", "-1"):
        name = f"[{name}](https://www.nexusmods.com/newvegas/mods/{r['nexus']})"
    L.append(f"| {n} | {name} | {rung(i, r)} | {desc[i]} |")
L.append("")
open(out, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("written", n, "list mods")
