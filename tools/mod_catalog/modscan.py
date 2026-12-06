"""List every mod in the It Never Gets Old VR list in MO2's on-screen order, with its section,
the first VR rung that switches it on, and the start of its Nexus description (cleaned)."""
import configparser, html, json, os, re, sys

ROOT = r"C:/Modlists/It Never Gets Old VR"
MAIN = "It Never Gets Old VR"
RUNGS = ["rung-01 vr base", "rung-02 fixes", "rung-03 world", "rung-04 gameplay", "rung-05 interface",
         "rung-06 armor and people", "rung-07 weapons", "rung-08a skeleton and animation",
         "rung-08b late loaders", "rung-08c optional mods"]


def read_list(profile):
    p = os.path.join(ROOT, "profiles", profile, "modlist.txt")
    out = []
    with open(p, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            out.append((line[0], line[1:]))
    return out


def clean(desc):
    s = desc.replace("\\n", "\n").replace('\\"', '"')
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"\[img\].*?\[/img\]", " ", s, flags=re.I | re.S)
    s = re.sub(r"\[url=[^\]]*\](.*?)\[/url\]", r"\1", s, flags=re.I | re.S)
    s = re.sub(r"\[/?[a-z0-9*]+(=[^\]]*)?\]", " ", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"https?://\S+", " ", s)
    lines = [l.strip() for l in s.split("\n")]
    keep = []
    for l in lines:
        if len(l) < 4:
            continue
        if re.search(r"donate|ukrain|patreon|ko-fi|buymeacoffee", l, re.I):
            continue
        keep.append(l)
    s = " ".join(keep)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def meta(mod):
    p = os.path.join(ROOT, "mods", mod, "meta.ini")
    if not os.path.exists(p):
        return {}
    cp = configparser.RawConfigParser(strict=False, interpolation=None)
    try:
        cp.read(p, encoding="utf-8")
    except Exception:
        return {}
    g = cp["General"] if cp.has_section("General") else {}
    return {k: g.get(k, "") for k in ("modid", "nexusDescription", "comments", "notes")}


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 320
    main_list = list(reversed(read_list(MAIN)))  # file is bottom-up; reverse = on-screen order
    allmods = {m for _, m in read_list(MAIN)}
    for r in RUNGS:
        for _, m in read_list(r):
            allmods.add(m)
    rung_on = {r: {m for s, m in read_list(r) if s == "+"} for r in RUNGS}
    # order: main profile's order, then anything only in rung profiles (ours)
    order = [m for _, m in main_list]
    rung8 = list(reversed(read_list("rung-08c optional mods")))
    for _, m in rung8:
        if m not in order:
            order.append(m)
    main_on = {m for s, m in read_list(MAIN) if s == "+"}
    section = ""
    rows = []
    for m in order:
        if m.endswith("_separator"):
            section = m[:-len("_separator")]
            continue
        first = next((r for r in RUNGS if m in rung_on[r]), "")
        md = meta(m)
        rows.append({
            "section": section, "mod": m, "nexus": md.get("modid", ""),
            "main": "on" if m in main_on else ("off" if m in {x for _, x in main_list} else "absent"),
            "rung": first.split(" ")[0].replace("rung-", "") if first else "-",
            "comments": md.get("comments", ""), "notes": md.get("notes", "")[:200],
            "desc": clean(md.get("nexusDescription", ""))[:n],
        })
    json.dump(rows, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(len(rows), "mods;", len({r["section"] for r in rows}), "sections")


if __name__ == "__main__":
    main()
