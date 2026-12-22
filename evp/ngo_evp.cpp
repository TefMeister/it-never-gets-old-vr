// ngo_evp.cpp -- Enhanced VR Presence's game part for Fallout (TTW VR): the link and the fly camera.   [ID FO-022]
//
// The app (enhanced-vr-presence) never touches the game. It and this add-on share one real folder,
// Documents\My Games\FalloutNV\EVP (Mod Organizer's pretend Data folder is invisible to the app):
//   evp.json        written by the app: "fly" on / off (and more, for later tabs). Older than 2 s = the app is gone.
//   evp_state.json  written here 5 times a second: the weapon in hand, fly, the tabs this game part answers.
// Step 1 (this file): the heartbeat, and HOLDING THE PLAYER STILL while the app flies the camera. TTWVR walks the body
// with the head (1 m of head moved the player about 56 units, seen 2026-12-22), and the game's own free camera (tfc)
// freezes the headset picture, so neither is the fly camera. Here: when "fly" comes on we note where the player
// stands; every main-loop pass after that, a player who is more than a hair from that spot is put back with the
// game's own SetPos.
//   Order: TTWVR moves the body somewhere inside the frame; our pass runs once per main loop, so we are after it for
//   the NEXT picture at the latest. This is a correction AFTER the mover, not a stop AT the mover: a picture can show
//   one frame's worth of drift while the camera is being moved. Each put-back logs where the player was, where it was
//   put and where it then stood (re-read), so a run shows whether the hold holds. If the drift shows in the picture,
//   the next step is to stop TTWVR's own body move at its source.
// Everything here is [compile-verified] only. Log: Documents\My Games\FalloutNV\ngo_evp.log
#include <windows.h>
#include <shlobj.h>
#include <stdio.h>
#include <string.h>
#include <math.h>

// ---- settings table ----
static const DWORD PLAYER_PTR        = 0x011DEA3C;  // PlayerCharacter* (FalloutNV.exe 1.4.0.525)
static const DWORD REF_POS           = 0x30;        // TESObjectREFR -> x, y, z (floats)
static const DWORD FN_CURRENT_WEAPON = 0x008A1710;  // TESObjectWEAP* Actor::GetCurrentWeapon(), thiscall
static const BYTE  CURRENT_WEAPON_BYTES[] = { 0x55, 0x8B, 0xEC };
static const DWORD FORM_ID           = 0x0C;        // TESForm -> form id
static const DWORD WEAPON_NAME       = 0x34;        // TESObjectWEAP -> its name's text (TESFullName at 0x30)
static const DWORD STATE_EVERY_MS    = 200;         // the heartbeat
static const DWORD APP_GONE_MS       = 2000;        // evp.json older than this = the app is gone, fly off
static const float HOLD_SLACK        = 1.0f;        // game units the held player may be off before being put back
static const int   LOG_PUT_BACKS     = 30;
static const char* TABS              = "[\"freeze\"]";   // the tabs this game part answers (the fly camera is not a tab)

struct NVSEInterface { UINT32 nvseVersion, runtimeVersion, editorVersion, isEditor;
    void* RegisterCommand; void* SetOpcodeBase; void* (*QueryInterface)(UINT32); UINT32 (*GetPluginHandle)(); };
struct PluginInfo { UINT32 infoVersion; const char* name; UINT32 version; };
struct Message { const char* sender; UINT32 type, dataLen; void* data; };
struct Messaging { UINT32 version; bool (*RegisterListener)(UINT32, const char*, void (*)(Message*)); };
struct ConsoleAPI { UINT32 version; bool (*RunScriptLine)(const char*, void*); };
enum { IFACE_CONSOLE = 1, IFACE_MESSAGING = 2 };
enum { MSG_EXIT_TO_MENU = 2, MSG_PRELOAD = 6, MSG_POSTLOAD = 8, MSG_NEWGAME = 14, MSG_LOOP = 20 };
static const UINT32 RUNTIME_1_4_0_525 = 0x040020D0;

static ConsoleAPI* g_console;
static char  g_dir[MAX_PATH], g_logPath[MAX_PATH];
static bool  g_inGame, g_fly, g_weaponFn;
static float g_anchor[3], g_lastDrift;
static int   g_putBacks;
static DWORD g_lastState;

static void Log(const char* fmt, ...)
{
    if (!g_logPath[0]) return;
    FILE* f = nullptr;
    if (fopen_s(&f, g_logPath, "a") || !f) return;
    SYSTEMTIME t; GetLocalTime(&t);
    fprintf(f, "%02d:%02d:%02d ", t.wHour, t.wMinute, t.wSecond);
    va_list a; va_start(a, fmt); vfprintf(f, fmt, a); va_end(a);
    fputc('\n', f); fclose(f);
}

static float* PlayerPos() { char* p = *(char**)PLAYER_PTR; return p ? (float*)(p + REF_POS) : nullptr; }

// what the app says: is evp.json fresh, and does it say "fly": true
static bool AppSaysFly()
{
    char path[MAX_PATH]; sprintf_s(path, "%s\\evp.json", g_dir);
    WIN32_FILE_ATTRIBUTE_DATA a;
    if (!GetFileAttributesExA(path, GetFileExInfoStandard, &a)) return false;
    FILETIME nowFt; GetSystemTimeAsFileTime(&nowFt);
    ULONGLONG now = ((ULONGLONG)nowFt.dwHighDateTime << 32) | nowFt.dwLowDateTime;
    ULONGLONG then = ((ULONGLONG)a.ftLastWriteTime.dwHighDateTime << 32) | a.ftLastWriteTime.dwLowDateTime;
    if (now > then && (now - then) / 10000 > APP_GONE_MS) return false;
    HANDLE h = CreateFileA(path, GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE, nullptr, OPEN_EXISTING, 0, nullptr);
    if (h == INVALID_HANDLE_VALUE) return g_fly;                 // the app is writing it this instant: keep what we had
    char text[2048]; DWORD n = 0;
    ReadFile(h, text, sizeof(text) - 1, &n, nullptr); CloseHandle(h);
    text[n] = 0;
    const char* k = strstr(text, "\"fly\"");
    if (!k) return false;
    k += 5;
    while (*k == ' ' || *k == ':' || *k == '\t') k++;
    return !strncmp(k, "true", 4);
}

// the weapon in hand: its form id and name; 0 and "" with empty hands (or when the game's function is not as expected)
static UINT32 WeaponInHand(char* name, size_t size)
{
    name[0] = 0;
    char* player = *(char**)PLAYER_PTR;
    if (!player || !g_weaponFn) return 0;
    typedef char* (__thiscall* CurrentWeapon_t)(void*);
    char* weapon = ((CurrentWeapon_t)FN_CURRENT_WEAPON)(player);
    if (!weapon || IsBadReadPtr(weapon, WEAPON_NAME + 4)) return 0;
    const char* text = *(const char**)(weapon + WEAPON_NAME);
    if (text && !IsBadStringPtrA(text, 128)) {
        size_t o = 0;
        for (const char* c = text; *c && o + 1 < size; c++) if (*c != '"' && *c != '\\' && (unsigned char)*c >= 32) name[o++] = *c;
        name[o] = 0;
    }
    return *(UINT32*)(weapon + FORM_ID);
}

static void WriteState()
{
    char name[128];
    UINT32 gun = WeaponInHand(name, sizeof(name));
    float* p = PlayerPos();
    char text[640];
    int n = sprintf_s(text, "{\"game\":\"fallout\",\"gun\":%u,\"gunname\":\"%s\",\"puppet\":false,\"fly\":%s,\"hands\":false,"
        "\"tabs\":%s,\"hold\":{\"drift\":%.2f,\"put_backs\":%d},\"player\":[%.2f,%.2f,%.2f]}",
        gun, name, g_fly ? "true" : "false", TABS, g_lastDrift, g_putBacks, p ? p[0] : 0.f, p ? p[1] : 0.f, p ? p[2] : 0.f);
    char tmp[MAX_PATH], path[MAX_PATH];
    sprintf_s(tmp, "%s\\evp_state.json.tmp", g_dir); sprintf_s(path, "%s\\evp_state.json", g_dir);
    FILE* f = nullptr;
    if (fopen_s(&f, tmp, "wb") || !f) return;
    fwrite(text, 1, n, f); fclose(f);
    MoveFileExA(tmp, path, MOVEFILE_REPLACE_EXISTING);
}

static void Hold()
{
    float* p = PlayerPos();
    if (!p || !g_console) return;
    float was[3] = { p[0], p[1], p[2] };
    float dx = was[0] - g_anchor[0], dy = was[1] - g_anchor[1], dz = was[2] - g_anchor[2];
    g_lastDrift = sqrtf(dx * dx + dy * dy + dz * dz);
    if (g_lastDrift <= HOLD_SLACK) return;
    static const char AXIS[3] = { 'x', 'y', 'z' };
    char line[64];
    for (int i = 0; i < 3; i++) { sprintf_s(line, "player.SetPos %c %.3f", AXIS[i], g_anchor[i]); g_console->RunScriptLine(line, nullptr); }
    if (g_putBacks++ < LOG_PUT_BACKS)
        Log("hold: the player was %.1f units off (%.1f %.1f %.1f), put back to (%.1f %.1f %.1f), now stands at (%.1f %.1f %.1f)",
            g_lastDrift, was[0], was[1], was[2], g_anchor[0], g_anchor[1], g_anchor[2], p[0], p[1], p[2]);
}

static void Tick()
{
    DWORD now = GetTickCount();
    bool beat = now - g_lastState >= STATE_EVERY_MS;
    if (beat) {
        bool fly = AppSaysFly();
        float* p = PlayerPos();
        if (fly && !g_fly && p) {
            g_anchor[0] = p[0]; g_anchor[1] = p[1]; g_anchor[2] = p[2]; g_putBacks = 0; g_lastDrift = 0;
            Log("fly ON: the player is held at (%.1f %.1f %.1f)", p[0], p[1], p[2]);
        }
        if (!fly && g_fly) Log("fly off: %d put-back(s) while it was on", g_putBacks);
        g_fly = fly && p;
    }
    if (g_fly) Hold();
    if (beat) { g_lastState = now; WriteState(); }
}

static void OnMessage(Message* m)
{
    switch (m->type) {
    case MSG_PRELOAD: case MSG_EXIT_TO_MENU: g_inGame = false; g_fly = false; break;
    case MSG_POSTLOAD: g_inGame = m->data != nullptr; break;
    case MSG_NEWGAME: g_inGame = true; break;
    case MSG_LOOP: if (g_inGame && *(void**)PLAYER_PTR) Tick(); break;
    }
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Query(const NVSEInterface* nvse, PluginInfo* info)
{
    info->infoVersion = 1; info->name = "NeverGetsOldEVP"; info->version = 1;
    return !nvse->isEditor && nvse->runtimeVersion == RUNTIME_1_4_0_525;
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Load(const NVSEInterface* nvse)
{
    if (nvse->isEditor) return true;
    char docs[MAX_PATH];
    if (SHGetFolderPathA(nullptr, CSIDL_PERSONAL, nullptr, SHGFP_TYPE_CURRENT, docs) != S_OK) return true;   // no Documents folder: stay off
    char games[MAX_PATH]; sprintf_s(games, "%s\\My Games\\FalloutNV", docs);
    sprintf_s(g_dir, "%s\\EVP", games);
    CreateDirectoryA(games, nullptr); CreateDirectoryA(g_dir, nullptr);
    sprintf_s(g_logPath, "%s\\ngo_evp.log", games);
    Log("NeverGetsOldEVP 1 loading");
    g_weaponFn = !memcmp((void*)FN_CURRENT_WEAPON, CURRENT_WEAPON_BYTES, sizeof(CURRENT_WEAPON_BYTES));
    if (!g_weaponFn) Log("the game's 'weapon in hand' function is not as expected: the weapon is reported as none");
    g_console = (ConsoleAPI*)nvse->QueryInterface(IFACE_CONSOLE);
    Messaging* msg = (Messaging*)nvse->QueryInterface(IFACE_MESSAGING);
    if (!g_console || !msg) { Log("xNVSE did not hand over console / messages: off"); return true; }
    msg->RegisterListener(nvse->GetPluginHandle(), "NVSE", OnMessage);
    return true;
}
