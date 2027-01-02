// ngo_no_bridge.cpp -- Fallout starts without OFXR-Bridge, so the game draws every picture itself.   [ID FO-126]
//
// OFXR-Bridge (a separate program that fills in pictures between the drawn ones) joins every VR game while its tray program is on,
// this 32-bit one too. Measured 2027-01-02 on the pretend headset at Point Lookout, RobberCamp: with it 45 pictures a second drawn
// and 90 shown, without it a real 90. TTWVR switches off the bridge's 64-bit entry only.
// So: before the VR mod opens the headset, set the bridge's own off switch for 32-bit games, in this one process. Nothing is
// written to Windows, the bridge's own settings are not touched, and every other game keeps it. Without the bridge on the PC this
// does nothing. Off (= bridge back in Fallout) = untick the mod.
// Log: Documents\My Games\FalloutNV\ngo_no_bridge.log
#include <windows.h>
#include <stdio.h>
#include <stdarg.h>
#include <share.h>

static const char* const SWITCH = "XRFG_DISABLE_OFXR_BRIDGE_X86";          // "disable_environment" in the bridge's own layer file
static const char* const BRIDGE = "XR_APILAYER_XRFrameBridge_x86.dll";
static const UINT32 RUNTIME_1_4_0_525 = 0x040020D0;
enum { IFACE_MESSAGING = 2, MSG_LOOP = 20, LOOK_AT = 300 };                // pictures after the first one; the headset is open by then

struct PluginInfo { UINT32 infoVersion; const char* name; UINT32 version; };
struct NVSEInterface {
    UINT32 nvseVersion, runtimeVersion, editorVersion, isEditor;
    bool (*RegisterCommand)(void*); void (*SetOpcodeBase)(UINT32); void* (*QueryInterface)(UINT32); UINT32 (*GetPluginHandle)();
};
struct Message { const char* sender; UINT32 type, dataLen; void* data; };
struct Messaging { UINT32 version; bool (*RegisterListener)(UINT32, const char*, void (*)(Message*)); };

static char g_logPath[MAX_PATH];

static void Log(const char* fmt, ...)
{
    FILE* f = _fsopen(g_logPath, "a", _SH_DENYNO);
    if (!f) return;
    va_list a; va_start(a, fmt); vfprintf(f, fmt, a); va_end(a); fputc('\n', f); fclose(f);
}

static void OnMessage(Message* m)                                          // comes on the game's own thread, once a picture
{
    static int loops;
    if (m->type != MSG_LOOP || loops > LOOK_AT || ++loops != LOOK_AT) return;
    Log(GetModuleHandleA(BRIDGE) ? "THE BRIDGE IS IN THE GAME ALL THE SAME" : "checked while playing: the bridge is not in the game");
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Query(const NVSEInterface* nvse, PluginInfo* info)
{
    info->infoVersion = 1; info->name = "NeverGetsOldNoFrameBridge"; info->version = 1;
    return !nvse->isEditor && nvse->runtimeVersion == RUNTIME_1_4_0_525;
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Load(const NVSEInterface* nvse)
{
    if (nvse->isEditor) return true;
    char home[MAX_PATH];
    if (GetEnvironmentVariableA("USERPROFILE", home, MAX_PATH)) sprintf_s(g_logPath, "%s/Documents/My Games/FalloutNV/ngo_no_bridge.log", home);
    remove(g_logPath);
    bool early = !GetModuleHandleA(BRIDGE), set = SetEnvironmentVariableA(SWITCH, "1") != 0;
    Log("NeverGetsOldNoFrameBridge 1: %s%s", set ? "OFXR-Bridge is switched off for this game" : "COULD NOT SET THE SWITCH",
        early ? "" : ", BUT IT WAS ALREADY IN: too late");
    if (Messaging* msg = (Messaging*)nvse->QueryInterface(IFACE_MESSAGING)) msg->RegisterListener(nvse->GetPluginHandle(), "NVSE", OnMessage);
    return true;
}
