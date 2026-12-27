// ngo_sway_trees.cpp -- our swaying trees move only while somebody can see them.   [ID FO-024]
//
// The models (tools/sway_trees) carry the sway themselves; without this add-on they still move. But the game updates
// every moving piece of scenery in the loaded land EVERY frame, wherever the player looks; only its own SpeedTree
// plants are left out when out of view. The order, per piece (TESObjectCELL::UpdateManagedNodes, 0x00551890):
//   step 1  ask what kind of record it is            CALL 0x00401170 at 0x00551CD5, then "is it a tree (0x25)?"
//   step 2  a tree out of view is skipped            CALL 0x004B5FC0 at 0x00551CE9
//   step 3  the time to show is made                 CALL 0x0043D410 at 0x00551D0E
//   step 4  the piece is moved to that time
// We stand at 1 (one of OUR trees answers "tree"), at 2 (our own test: near enough and in front of the eyes) and at 3
// (each copy gets its own place in the loop, so two neighbours never move as one). Everything else passes untouched.
// Nothing after step 2 brings a skipped tree back; it keeps its last pose and picks the motion up at the right time.
// Ours = the model's root is named NGOSwayTree. Three CALLs are pointed at us; no other byte of the game changes, and
// a CALL that is not the game's own any more (another add-on) is left alone and logged: then nothing is on.
// Settings: Data\NVSE\Plugins\ngo_sway_trees.ini.   Log: Documents\My Games\FalloutNV\ngo_sway_trees.log
#include <windows.h>
#include <stdio.h>
#include <stdarg.h>
#include <share.h>
#include "ngo_sway_gate.h"

static const DWORD CALL_KIND = 0x00551CD5, FN_KIND = 0x00401170;
static const DWORD CALL_IN_VIEW = 0x00551CE9, FN_IN_VIEW = 0x004B5FC0;
static const DWORD CALL_TIME = 0x00551D0E, FN_TIME = 0x0043D410;
static const BYTE  KIND_STAT = 0x20, KIND_TREE = 0x25;
static const char  ROOT_NAME[] = "NGOSwayTree";
static const int   LOG_LINES = 40, LOOPS_PER_LINE = 600;
static const UINT32 RUNTIME_1_4_0_525 = 0x040020D0;
enum { NODE_NAME = 0x08, NODE_BOUND = 0x20, NODE_WORLD_ROT = 0x68, NODE_WORLD_POS = 0x8C, FORM_KIND = 0x04 };

struct PluginInfo { UINT32 infoVersion; const char* name; UINT32 version; };
struct NVSEInterface {
    UINT32 nvseVersion, runtimeVersion, editorVersion, isEditor;
    bool (*RegisterCommand)(void*); void (*SetOpcodeBase)(UINT32); void* (*QueryInterface)(UINT32); UINT32 (*GetPluginHandle)();
};
struct Message { const char* sender; UINT32 type, dataLen; void* data; };
struct Messaging { UINT32 version; bool (*RegisterListener)(UINT32, const char*, void (*)(Message*)); };
enum { IFACE_MESSAGING = 2, MSG_LOOP = 20 };       // 2, not 3 (3 is the command table): seen 2026-12-27, no line was ever logged

static char g_logPath[MAX_PATH];
static SwayRange g_range = { 900.0f, 3000.0f, 0.26f };
// read (and changed) by a measuring session through the live connector: the log says where they are
extern "C" __declspec(dllexport) volatile LONG g_ngoSway[4] = { 1, 0, 0, 0 };     // mode (1 = view test, 0 = all move, 2 = none move: measuring only), trees seen, trees moved, all moved so far
static LONG g_seen, g_moved;

static void Log(const char* fmt, ...)
{
    FILE* f = _fsopen(g_logPath, "a", _SH_DENYNO);
    if (!f) return;
    va_list a; va_start(a, fmt); vfprintf(f, fmt, a); va_end(a); fputc('\n', f); fclose(f);
}

static bool IsOurs(const BYTE* node)
{
    const char* name = node ? *(const char* const*)(node + NODE_NAME) : nullptr;
    return name && name[0] == 'N' && !strcmp(name, ROOT_NAME);
}

// step 1: ECX = the record, the piece itself is a local of the calling function
static DWORD __cdecl KindOf(const BYTE* form, const BYTE* node)
{
    BYTE kind = form[FORM_KIND];
    return kind == KIND_STAT && IsOurs(node) ? KIND_TREE : kind;
}
static __declspec(naked) void KindStub()
{
    __asm { push dword ptr [ebp - 0x3C]
            push ecx
            call KindOf
            add  esp, 8
            ret }
}

// step 2
typedef bool (__cdecl* InView_t)(BYTE* node, BYTE* camera);
static bool __cdecl InViewGate(BYTE* node, BYTE* camera)
{
    if (!IsOurs(node)) return ((InView_t)FN_IN_VIEW)(node, camera);
    g_seen++;
    const LONG mode = g_ngoSway[0];
    bool wanted = mode != 2;
    if (mode == 1) {
        SwayView v = { { 0 }, { 0 }, camera != nullptr };
        if (camera) {
            const float* rot = (const float*)(camera + NODE_WORLD_ROT);
            memcpy(v.eye, camera + NODE_WORLD_POS, 12);
            for (int i = 0; i < 3; i++) v.look[i] = rot[i * 3];                // a camera looks along its first axis
        }
        const float* bound = *(const float* const*)(node + NODE_BOUND);        // middle x y z, radius
        wanted = bound ? SwayWanted(bound, bound[3], v, g_range) : SwayWanted((const float*)(node + NODE_WORLD_POS), 0, v, g_range);
    }
    if (wanted) g_moved++;
    return wanted;
}

// step 3: ECX = the time block being made, first argument the time
static float __cdecl TimeFor(float now, const BYTE* node)
{
    return IsOurs(node) ? now + SwayOffset((const float*)(node + NODE_WORLD_POS)) : now;
}
static DWORD g_timeTarget = FN_TIME;
static __declspec(naked) void TimeStub()
{
    __asm { push ecx
            push dword ptr [ebp - 0x3C]
            push dword ptr [esp + 0x0C]
            call TimeFor
            add  esp, 8
            pop  ecx
            fstp dword ptr [esp + 4]
            jmp  dword ptr [g_timeTarget] }
}

static DWORD TargetOf(DWORD site) { const BYTE* p = (const BYTE*)site; return p[0] == 0xE8 ? site + 5 + *(const LONG*)(p + 1) : 0; }
static bool Point(DWORD site, const void* to)
{
    DWORD old;
    if (!VirtualProtect((void*)site, 5, PAGE_EXECUTE_READWRITE, &old)) return false;
    *(LONG*)(site + 1) = (LONG)((DWORD)to - (site + 5));
    VirtualProtect((void*)site, 5, old, &old);
    FlushInstructionCache(GetCurrentProcess(), (void*)site, 5);
    return true;
}

static void OnMessage(Message* m)
{
    static int loops, lines;
    static LONG lastSeen = -1, lastMoved = -1;
    if (m->type != MSG_LOOP) return;
    g_ngoSway[1] = g_seen; g_ngoSway[2] = g_moved; g_ngoSway[3] += g_moved;
    if (++loops >= LOOPS_PER_LINE && lines < LOG_LINES && (g_seen != lastSeen || g_moved != lastMoved)) {
        loops = 0; lines++; lastSeen = g_seen; lastMoved = g_moved;
        Log("this frame: %ld swaying tree(s) in the loaded land, %ld moved%s", g_seen, g_moved, lines == LOG_LINES ? "   (last line: the log's own limit)" : "");
    }
    g_seen = g_moved = 0;
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Query(const NVSEInterface* nvse, PluginInfo* info)
{
    info->infoVersion = 1; info->name = "NeverGetsOldSwayingTrees"; info->version = 1;
    return !nvse->isEditor && nvse->runtimeVersion == RUNTIME_1_4_0_525;
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Load(const NVSEInterface* nvse)
{
    if (nvse->isEditor) return true;
    char home[MAX_PATH], ini[MAX_PATH];
    if (GetEnvironmentVariableA("USERPROFILE", home, MAX_PATH)) sprintf_s(g_logPath, "%s/Documents/My Games/FalloutNV/ngo_sway_trees.log", home);
    remove(g_logPath);
    GetModuleFileNameA(nullptr, ini, MAX_PATH);
    if (char* s = strrchr(ini, '\\')) strcpy_s(s + 1, MAX_PATH - (s + 1 - ini), "Data\\NVSE\\Plugins\\ngo_sway_trees.ini");
    g_range.farthest = (float)GetPrivateProfileIntA("Sway", "iFarthest", 3000, ini);
    g_range.nearBy = (float)GetPrivateProfileIntA("Sway", "iAlwaysWithin", 900, ini);
    Log("NeverGetsOldSwayingTrees 1: a tree moves within %.0f units and in view, always within %.0f; numbers at 0x%08X", g_range.farthest, g_range.nearBy, (DWORD)&g_ngoSway[0]);
    if (TargetOf(CALL_KIND) != FN_KIND || TargetOf(CALL_IN_VIEW) != FN_IN_VIEW || TargetOf(CALL_TIME) != FN_TIME) {
        Log("OFF: the game's code there is not its own any more (0x%08X 0x%08X 0x%08X). The trees still sway, all of them, all the time.",
            TargetOf(CALL_KIND), TargetOf(CALL_IN_VIEW), TargetOf(CALL_TIME));
        return true;
    }
    bool view = Point(CALL_IN_VIEW, (const void*)&InViewGate), time = Point(CALL_TIME, (const void*)&TimeStub);
    bool kind = view && Point(CALL_KIND, (const void*)&KindStub);              // last: without the view test it must not say "tree"
    Log("%s: view test %d, own timing %d, tree answer %d", view && time && kind ? "on" : "ONLY PARTLY ON", view, time, kind);
    if (Messaging* msg = (Messaging*)nvse->QueryInterface(IFACE_MESSAGING)) msg->RegisterListener(nvse->GetPluginHandle(), "NVSE", OnMessage);
    return true;
}
