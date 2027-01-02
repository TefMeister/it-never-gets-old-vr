// ngo_fresh_list.cpp -- TTWVR's list of nearby people is made again for every picture.   [ID FO-123]
//
// TTWVR 1.3.2h3 (+0x34B860) keeps a list of up to 24 people near the player for the hands, makes it again only every sixth picture,
// and uses it in every picture. When the game throws those people away in between (a trip to another region), it reads what is not
// there any more: TTWVR.dll+0x34C0D7, 2027-01-02, leaving Point Lookout's RobberCamp with enemies near. 1.3h4 does not have it.
// The order, per picture:
//   step 1  the game's loop tells every add-on "a new picture" (here we set TTWVR's picture counter to 0)
//   step 2  TTWVR looks at the counter: a multiple of six = make the list now, and adds one
//   step 3  TTWVR goes through the list, which is always this picture's own now
// One number of TTWVR's is set, no code is changed. Its code is recognised by 47 bytes that must stand there exactly once; a version
// that looks different is left alone and the log says so. Off = untick the mod.   Log: Documents\My Games\FalloutNV\ngo_fresh_list.log
#include <windows.h>
#include <stdio.h>
#include <stdarg.h>
#include <share.h>
#include "ngo_fresh_list_find.h"

static const UINT32 RUNTIME_1_4_0_525 = 0x040020D0;
enum { IFACE_MESSAGING = 2, MSG_LOOP = 20 };

struct PluginInfo { UINT32 infoVersion; const char* name; UINT32 version; };
struct NVSEInterface {
    UINT32 nvseVersion, runtimeVersion, editorVersion, isEditor;
    bool (*RegisterCommand)(void*); void (*SetOpcodeBase)(UINT32); void* (*QueryInterface)(UINT32); UINT32 (*GetPluginHandle)();
};
struct Message { const char* sender; UINT32 type, dataLen; void* data; };
struct Messaging { UINT32 version; bool (*RegisterListener)(UINT32, const char*, void (*)(Message*)); };

static volatile LONG* g_counter; static char g_logPath[MAX_PATH];

static void Log(const char* fmt, ...)
{
    FILE* f = _fsopen(g_logPath, "a", _SH_DENYNO);
    if (!f) return;
    va_list a; va_start(a, fmt); vfprintf(f, fmt, a); va_end(a); fputc('\n', f); fclose(f);
}

static void Find()
{
    BYTE* m = (BYTE*)GetModuleHandleA("TTWVR.dll");
    if (!m) { Log("TTWVR is not in the game: nothing to do"); return; }
    IMAGE_NT_HEADERS* nt = (IMAGE_NT_HEADERS*)(m + ((IMAGE_DOS_HEADER*)m)->e_lfanew);
    IMAGE_SECTION_HEADER* s = IMAGE_FIRST_SECTION(nt);
    unsigned at = 0; int found = 0;
    for (int i = 0; i < nt->FileHeader.NumberOfSections; i++)
        if (s[i].Characteristics & IMAGE_SCN_MEM_EXECUTE) { unsigned a; int c = FindCounter(m + s[i].VirtualAddress, s[i].Misc.VirtualSize, &a); found += c; if (a) at = a; }
    bool inside = false;                                               // the counter must lie in a part of TTWVR that may be written
    for (int i = 0; i < nt->FileHeader.NumberOfSections; i++) {
        DWORD a = (DWORD)m + s[i].VirtualAddress;
        if ((s[i].Characteristics & IMAGE_SCN_MEM_WRITE) && at >= a && at + 4 <= a + s[i].Misc.VirtualSize) inside = true;
    }
    if (found != 1 || !inside) { Log("left alone: this TTWVR does not make its list of nearby people that way (%d places)", found); return; }
    g_counter = (volatile LONG*)at;
    Log("on: TTWVR's list of nearby people is made for every picture (its counter is at TTWVR.dll+0x%X)", at - (DWORD)m);
}

static void OnMessage(Message* m)
{
    static bool looked;
    if (m->type != MSG_LOOP) return;
    if (!looked) { looked = true; Find(); }                            // not at load: TTWVR may come after us
    if (g_counter) *g_counter = 0;
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Query(const NVSEInterface* nvse, PluginInfo* info)
{
    info->infoVersion = 1; info->name = "NeverGetsOldFreshList"; info->version = 1;
    return !nvse->isEditor && nvse->runtimeVersion == RUNTIME_1_4_0_525;
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Load(const NVSEInterface* nvse)
{
    if (nvse->isEditor) return true;
    char home[MAX_PATH];
    if (GetEnvironmentVariableA("USERPROFILE", home, MAX_PATH)) sprintf_s(g_logPath, "%s/Documents/My Games/FalloutNV/ngo_fresh_list.log", home);
    remove(g_logPath);
    Log("NeverGetsOldFreshList 1");
    if (Messaging* msg = (Messaging*)nvse->QueryInterface(IFACE_MESSAGING)) msg->RegisterListener(nvse->GetPluginHandle(), "NVSE", OnMessage);
    return true;
}
