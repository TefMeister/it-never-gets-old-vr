// ngo_fast_cores.cpp -- the game's own thread never stays on one of the processor's slow cores.   [ID FO-121]
//
// TTWVR 1.3.2h3 gives the game's own thread a core to itself and every other thread the rest. On a processor with fast and
// slow cores (Intel 12th generation and later) it picked a slow one: core 18 of an i5-14600K. Measured 2027-01-02 at Point
// Lookout, RobberCamp, switched live in one run: slow core 81.1 and 82.3 pictures a second, a fast core 90.7 and 90.7,
// all fast cores allowed 90.6 (90 is the headset's own limit).
// So: every few seconds look where the game's thread may run; when a slow core is among it, allow all the fast ones instead.
// Nothing of the game or of TTWVR is changed; it is one setting of Windows for one thread. On a processor whose cores are all alike,
// or when TTWVR picks a fast one itself (a later version), this does nothing. Off = untick the mod.
// Log: Documents\My Games\FalloutNV\ngo_fast_cores.log
#include <windows.h>
#include <stdio.h>
#include <stdarg.h>
#include <share.h>
#include "ngo_fast_cores_pick.h"

static const UINT32 RUNTIME_1_4_0_525 = 0x040020D0;
enum { IFACE_MESSAGING = 2, MSG_LOOP = 20, LOOK_EVERY = 300, MOST_CORES = 256, LOG_LINES = 20 };

struct PluginInfo { UINT32 infoVersion; const char* name; UINT32 version; };
struct NVSEInterface {
    UINT32 nvseVersion, runtimeVersion, editorVersion, isEditor;
    bool (*RegisterCommand)(void*); void (*SetOpcodeBase)(UINT32); void* (*QueryInterface)(UINT32); UINT32 (*GetPluginHandle)();
};
struct Message { const char* sender; UINT32 type, dataLen; void* data; };
struct Messaging { UINT32 version; bool (*RegisterListener)(UINT32, const char*, void (*)(Message*)); };

typedef BOOL (WINAPI *GetInfoFn)(SYSTEM_CPU_SET_INFORMATION*, ULONG, ULONG*, HANDLE, ULONG);
typedef BOOL (WINAPI *GetChosenFn)(HANDLE, ULONG*, ULONG, ULONG*);
typedef BOOL (WINAPI *SetChosenFn)(HANDLE, const ULONG*, ULONG);
static GetChosenFn g_getChosen; static SetChosenFn g_setChosen;
static Core g_cores[MOST_CORES]; static int g_count; static bool g_on;
static char g_logPath[MAX_PATH];

static void Log(const char* fmt, ...)
{
    static int lines;
    if (++lines > LOG_LINES) return;
    FILE* f = _fsopen(g_logPath, "a", _SH_DENYNO);
    if (!f) return;
    va_list a; va_start(a, fmt); vfprintf(f, fmt, a); va_end(a); fputc('\n', f); fclose(f);
}

static bool ReadCores()
{
    HMODULE k = GetModuleHandleA("kernel32.dll");                      // asked by name: older Windows does not have them
    GetInfoFn info = (GetInfoFn)GetProcAddress(k, "GetSystemCpuSetInformation");
    g_getChosen = (GetChosenFn)GetProcAddress(k, "GetThreadSelectedCpuSets");
    g_setChosen = (SetChosenFn)GetProcAddress(k, "SetThreadSelectedCpuSets");
    if (!info || !g_getChosen || !g_setChosen) return false;
    static BYTE buf[MOST_CORES * 64]; ULONG size = 0;
    if (!info((SYSTEM_CPU_SET_INFORMATION*)buf, sizeof buf, &size, GetCurrentProcess(), 0)) return false;
    for (ULONG at = 0; at < size && g_count < MOST_CORES;) {
        SYSTEM_CPU_SET_INFORMATION* s = (SYSTEM_CPU_SET_INFORMATION*)(buf + at);
        if (!s->Size) break;
        if (s->Type == CpuSetInformation) g_cores[g_count++] = { s->CpuSet.Id, s->CpuSet.EfficiencyClass };
        at += s->Size;
    }
    return g_count > 0;
}

static void OnMessage(Message* m)                                      // comes on the game's own thread, once a picture
{
    static int loops = LOOK_EVERY - 1;
    if (!g_on || m->type != MSG_LOOP || ++loops < LOOK_EVERY) return;
    loops = 0;
    ULONG chosen[MOST_CORES], n = 0, fast[MOST_CORES];
    if (!g_getChosen(GetCurrentThread(), chosen, MOST_CORES, &n)) return;
    int f = FastInstead(g_cores, g_count, chosen, (int)n, fast);
    if (!f) return;
    BOOL done = g_setChosen(GetCurrentThread(), fast, f);
    Log("the game's own thread was put on %lu core(s), a slow one among them (the first is number %lu): %s", n, chosen[0] - g_cores[0].id,
        done ? "it may use all the fast ones now" : "COULD NOT CHANGE IT");
    if (!done) g_on = false;
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Query(const NVSEInterface* nvse, PluginInfo* info)
{
    info->infoVersion = 1; info->name = "NeverGetsOldFastCores"; info->version = 1;
    return !nvse->isEditor && nvse->runtimeVersion == RUNTIME_1_4_0_525;
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Load(const NVSEInterface* nvse)
{
    if (nvse->isEditor) return true;
    char home[MAX_PATH];
    if (GetEnvironmentVariableA("USERPROFILE", home, MAX_PATH)) sprintf_s(g_logPath, "%s/Documents/My Games/FalloutNV/ngo_fast_cores.log", home);
    remove(g_logPath);
    if (!ReadCores()) { Log("NeverGetsOldFastCores 1: OFF, this Windows does not tell which cores are fast"); return true; }
    int slow = 0; unsigned char best = 0;
    for (int i = 0; i < g_count; i++) if (g_cores[i].speed > best) best = g_cores[i].speed;
    for (int i = 0; i < g_count; i++) if (g_cores[i].speed != best) slow++;
    g_on = slow > 0;
    Log("NeverGetsOldFastCores 1: %d fast and %d slow core halves%s", g_count - slow, slow, g_on ? ", watching the game's own thread" : ", all alike: nothing to do");
    if (!g_on) return true;
    if (Messaging* msg = (Messaging*)nvse->QueryInterface(IFACE_MESSAGING)) msg->RegisterListener(nvse->GetPluginHandle(), "NVSE", OnMessage);
    return true;
}
