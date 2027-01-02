"""watch_counter.py [seconds] -- reads, from outside and without changing anything, TTWVR 1.3.2h3's picture counter for its list of nearby people
and the list's length. Climbing counter = the list is made every sixth picture; 0 or 1 all the time = ngo_fresh_list has it made every picture."""
import ctypes as C, sys, time
from ctypes import wintypes as W
import psutil, collections
COUNTER, LENGTH = 0x2155E9C, 0x2155E98
k = C.WinDLL("kernel32", use_last_error=True); ps = C.WinDLL("psapi"); k.OpenProcess.restype = W.HANDLE
pid = next(p.pid for p in psutil.process_iter(["name"]) if p.info["name"] == "FalloutNV.exe"); h = W.HANDLE(k.OpenProcess(0x0410, False, pid))
mods = (C.c_void_p * 1024)(); need = W.DWORD(); ps.EnumProcessModulesEx(h, mods, C.sizeof(mods), C.byref(need), 3); base = None
for m in mods[:need.value // C.sizeof(C.c_void_p)]:
    n = C.create_unicode_buffer(260); ps.GetModuleBaseNameW(h, C.c_void_p(m), n, 260)
    if n.value.lower() == "ttwvr.dll": base = m
def rd(off):
    v = C.c_int32(); return v.value if base and k.ReadProcessMemory(h, C.c_void_p(base + off), C.byref(v), 4, None) else None
seen, people, end = collections.Counter(), collections.Counter(), time.time() + float(sys.argv[1] if len(sys.argv) > 1 else 3)
first = rd(COUNTER)
while time.time() < end: seen[rd(COUNTER)] += 1; people[rd(LENGTH)] += 1; time.sleep(0.003)
print("counter: first", first, "last", rd(COUNTER), "different values", len(seen), "most seen", seen.most_common(3), "| people in the list", people.most_common(4))
