"""Has the maker put out a newer version of a mod in our list? Looks at GitHub, test versions included; installs nothing.

    python new_versions.py

Tefa, 2026-12-30, on momusdigital's mods: "we follow the progress and update when they release updates". Lanes' own watch list
(/gu) asks GitHub for the "latest" release, which leaves out test versions, and NV Combat and NV Workshop only have those.
What we have comes from each mod's meta.ini in Mod Organizer, or from the top of its own change log. Ends with 1 when something is newer or could not be asked.
"""
import configparser
import json
import re
import subprocess
import sys
from pathlib import Path

MODS = Path("C:/Modlists/TTW VR/mods")
LIST = Path("C:/Modlists/TTW VR/profiles/TTW VR/modlist.txt")      # which of several versions of one mod is the ticked one
WATCHED = {                                   # the mod's folder in Mod Organizer: its page on GitHub
    "NV Combat": "momusdigital/nv-combat",
    "NV Workshop": "momusdigital/nv-workshop",
    "NV Destruction": "momusdigital/nv-destruction",
}


def number(text):
    """v0.1.0, 0.1 and 0.1.0.0 compare as the same kind of thing: a list of whole numbers, no zeros at the end"""
    parts = [int("".join(c for c in p if c.isdigit()) or 0) for p in text.strip().lstrip("vV").split("-")[0].split(".")]
    while parts and not parts[-1]:
        parts.pop()
    return parts


def folder(mod):
    """A newer version stands in its own folder, "NV Destruction 2.1.0", and the old one stays unticked: take the ticked one."""
    names = [n[1:] for n in LIST.read_text(encoding="utf-8").splitlines() if re.fullmatch(re.escape(mod) + r"( \d[\d.]*)?", n[1:])]
    ticked = [n for n in LIST.read_text(encoding="utf-8").splitlines() if n[:1] == "+" and n[1:] in names]
    return ticked[0][1:] if ticked else names[0] if names else mod


def ours(mod):
    mod = folder(mod)
    ini = configparser.ConfigParser(interpolation=None, strict=False)
    ini.read(MODS / mod / "meta.ini", encoding="utf-8-sig")
    version = ini.get("General", "version", fallback="")
    for log in [] if version else sorted((MODS / mod).glob("*CHANGELOG*")):
        found = re.search(r"\b\d+\.\d+(\.\d+)*\b", log.read_text(encoding="utf-8", errors="replace"))
        version = found.group(0) if found else ""
    return version


def releases(repo):
    r = subprocess.run(["gh", "api", "repos/%s/releases?per_page=30" % repo], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[:200])
    return [(x["tag_name"], x["published_at"][:10], x["prerelease"]) for x in json.loads(r.stdout) if not x["draft"]]


def main():
    todo = 0
    for mod, repo in WATCHED.items():
        have = ours(mod)
        try:
            all_ = releases(repo)
        except (RuntimeError, OSError, ValueError) as e:
            print("%-16s could not ask: %s" % (mod, e))
            todo += 1
            continue
        newer = [x for x in all_ if number(x[0]) > number(have)]
        todo += bool(newer)
        print("%-16s ours %-8s %s" % (mod, have or "?", "NEWER: " + ", ".join(
            "%s (%s%s)" % (t, d, ", test version" if p else "") for t, d, p in newer) if newer else "nothing newer"))
    return 1 if todo else 0


if __name__ == "__main__":
    sys.exit(main())
