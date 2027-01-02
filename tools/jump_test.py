#!/usr/bin/env python3
"""jump_test.py -- does a jump to another region crash the list? Starts the test profile on the pretend headset with chosen mods
ticked, jumps back and forth by loading screen, and says at which jump it crashed and where.   [ID FO-122]

    python jump_test.py --mo2 <folder> --bridge <fnv-mcp bridge folder> --project <its project json> --sim <openxr_simulator-32.json>
                        --vrbench <lanes tools/vrbench folder> [--set "name:+Mod A,-Mod B"] ... [--starts 1] [--route A,B] [--jumps 12] [--stay 4]

Every --set is one way the mods are ticked ("plain:" = as they are). The profile's mod list is put back exactly at the end.
A --route entry with a space in it is a console line of its own ("cow WastelandNV -18 0"), any other is a cell to `coc` to.
Run it with the bridge's own Python (it has the connector's library). One start takes about two minutes. Nothing is saved in the game.
"""
import argparse, asyncio, glob, json, os, shutil, subprocess, sys, time
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

PROFILE = "TTW VR - MCP"
ROUTE = ["RobberCamp", "Goodsprings", "Jacobstown", "RobberCamp", "Campground01", "Goodsprings"]   # Point Lookout, Mojave, Capital Wasteland
GAMEDIR = os.path.join(os.path.expanduser("~"), "Documents", "My Games", "FalloutNV")


def running(name):
    return name.lower() in subprocess.run(["tasklist", "/FI", f"IMAGENAME eq {name}"], capture_output=True, text=True).stdout.lower()


def wait_gone(seconds):
    t = time.time()
    while time.time() - t < seconds:
        if not running("FalloutNV.exe") and not running("ModOrganizer.exe"): return True
        time.sleep(1)
    return False


def tick(path, changes):
    raw = open(path, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in raw else "\n"; lines = raw.splitlines()
    for c in changes:
        sign, name = c[0], c[1:]
        i = next(k for k, l in enumerate(lines) if l[1:] == name)      # a wrong name stops here, before anything is started
        lines[i] = sign + name
    open(path, "w", encoding="utf-8", newline="").write(nl.join(lines) + nl)


async def call(s, tool, **args):
    r = await s.call_tool(tool, args)
    text = "".join(getattr(c, "text", "") for c in r.content)
    try: return json.loads(text[text.index("{"):])
    except ValueError: return {"ok": False, "error": {"message": text[:200]}}


def crash_line():
    try: lines = open(os.path.join(GAMEDIR, "TTWVR.log"), encoding="utf-8", errors="replace").read().splitlines()
    except OSError: return ""
    return next((l.split("CRASHED:")[1].strip()[:90] for l in lines if "CRASHED:" in l), "")


def freezes():
    """TTWVR writes one of these when the game has stood still for about ten seconds"""
    return set(glob.glob(os.path.join(GAMEDIR, "TTWVR-hang-*.dmp")))


async def one_start(a, s, out):
    before = freezes()
    subprocess.run([sys.executable, os.path.join(a.vrbench, "vrbench.py"), "start", a.exe], capture_output=True, timeout=90)
    quiet = subprocess.STARTUPINFO(); quiet.dwFlags = subprocess.STARTF_USESHOWWINDOW; quiet.wShowWindow = 7      # minimised, takes no focus
    subprocess.Popen([os.path.join(a.mo2, "ModOrganizer.exe"), "-p", PROFILE, "moshortcut://:Tale of Two Wastelands"], cwd=a.mo2,
                     env=dict(os.environ, XR_RUNTIME_JSON=a.sim), startupinfo=quiet)
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.Popen(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-WindowStyle", "Hidden", "-File", os.path.join(here, "desk_windows.ps1")],
                     creationflags=subprocess.CREATE_NO_WINDOW)
    t = time.time()
    while not running("FalloutNV.exe"):
        if time.time() - t > 60: return "did not start"
        time.sleep(1)
    await asyncio.sleep(25)
    for _ in range(6):
        r = await call(s, "fnv_wait_for", loaded=True, timeout=60)
        if r.get("ok") and r["data"].get("met"): break
        if not running("FalloutNV.exe"): return "crashed while starting: " + crash_line()
        await asyncio.sleep(3)
    else: return "never loaded"
    await call(s, "fnv_console", line="tgm")
    done, route = 0, [c.strip() for c in a.route.split(",")]
    for k in range(a.jumps):
        cell = route[k % len(route)]
        said = await call(s, "fnv_console", line=cell if " " in cell else "coc " + cell)
        await call(s, "fnv_wait_for", settled=True, timeout=60)
        await asyncio.sleep(a.stay)
        if crash_line() or not running("FalloutNV.exe"):
            return f"CRASHED at jump {k + 1} (to {cell}): {crash_line()}"
        if freezes() - before or not said.get("ok"):                    # 2027-01-02: a frozen game was called "20 jumps, no crash"
            await asyncio.sleep(12)                                     # a long loading screen is no freeze: ask again
            if freezes() - before or not (await call(s, "fnv_console", line="GetPos X")).get("ok"):
                return f"FROZE at jump {k + 1} (to {cell})"
        done += 1
    await call(s, "fnv_game", action="quit", force=False, timeout_seconds=30)
    return f"{done} jumps, no crash"


async def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    for k in ("--mo2", "--bridge", "--project", "--sim", "--vrbench"): ap.add_argument(k, required=True)
    ap.add_argument("--exe", default=r"C:\Steam\steamapps\common\Fallout New Vegas\FalloutNV.exe")
    ap.add_argument("--set", action="append", default=[]); ap.add_argument("--starts", type=int, default=1)
    ap.add_argument("--route", default=",".join(ROUTE)); ap.add_argument("--jumps", type=int, default=12); ap.add_argument("--stay", type=float, default=4)
    a = ap.parse_args()
    if running("FalloutNV.exe") or running("ModOrganizer.exe"): sys.exit("the game or Mod Organizer is open: close it first")
    ml = os.path.join(a.mo2, "profiles", PROFILE, "modlist.txt"); keep = ml + ".jump_test_keep"; shutil.copy2(ml, keep)
    server = StdioServerParameters(command=sys.executable, args=[os.path.join(a.bridge, "run_mcp.py"), "--project", a.project], cwd=a.bridge)
    try:
        for n in range(a.starts):
            for st in a.set or ["plain:"]:
                name, _, ch = st.partition(":"); shutil.copy2(keep, ml); tick(ml, [c.strip() for c in ch.split(",") if c.strip()])
                async with stdio_client(server) as (r, w):
                    async with ClientSession(r, w) as s:
                        await s.initialize(); t = time.time(); res = await one_start(a, s, None)
                print(f"{time.strftime('%H:%M:%S')} {name:22s} start {n + 1}: {res}   ({time.time() - t:.0f} s)", flush=True)
                if "FROZE" in res:                                       # its own quit cannot work any more; this script started it
                    for exe in ("FalloutNV.exe", "ModOrganizer.exe"): subprocess.run(["taskkill", "/F", "/IM", exe], capture_output=True)
                if not wait_gone(45):
                    print("   the game did not go by itself: stopped here", flush=True); return
    finally:
        shutil.copy2(keep, ml); os.remove(keep); print("mod list put back", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
