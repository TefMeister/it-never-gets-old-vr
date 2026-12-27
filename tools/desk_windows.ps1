# Puts the game's own (black) window small at the back and the pretend headset's picture in the free middle of the monitor.
# Never activates a window. Runs until both have stayed put for a while, then ends.
param([int]$Seconds = 170)
Add-Type @'
using System; using System.Text; using System.Runtime.InteropServices;
public class Mv {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc p, IntPtr l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int w, int t, uint f);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  public static IntPtr Find(uint pid, string start) { IntPtr f = IntPtr.Zero; EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p); if (p != pid || !IsWindowVisible(h)) return true; var s = new StringBuilder(300); GetWindowText(h, s, 300); if (s.ToString().StartsWith(start)) { f = h; return false; } return true; }, IntPtr.Zero); return f; }
  public static int Width(IntPtr h) { RECT r; GetWindowRect(h, out r); return r.R - r.L; }
}
'@
$flags = 0x10 -bor 0x4000   # do not activate, do not wait for the other program
$end = (Get-Date).AddSeconds($Seconds); $moved = 0
while ((Get-Date) -lt $end) {
    $p = Get-Process FalloutNV -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($p) {
        $game = [Mv]::Find($p.Id, 'Fallout: New Vegas'); $sim = [Mv]::Find($p.Id, 'OpenXR Simulator')
        if ($game -ne [IntPtr]::Zero -and [Mv]::Width($game) -ne 731) { [void][Mv]::SetWindowPos($game, [IntPtr]1, 600, 400, 731, 411, $flags); $moved++ }
        if ($sim -ne [IntPtr]::Zero -and [Mv]::Width($sim) -ne 915) { [void][Mv]::SetWindowPos($sim, [IntPtr]0, 520, 11, 915, 480, $flags); $moved++ }
    }
    Start-Sleep -Milliseconds 700
}
"moved $moved time(s)"
