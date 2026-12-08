"""List / click controls in the xLODGen window (Delphi VCL) by Win32 messages.
usage: xl_win.py list | click "<caption>" | check "<caption>" 0|1 | close
"""
import sys, ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(2)
import win32gui, win32con, win32process

def find_main():
    out = []
    def cb(h, _):
        t = win32gui.GetWindowText(h)
        if win32gui.IsWindowVisible(h) and ('LODGen' in t or 'xLODGen' in t or 'FNVLODGen' in t):
            out.append((h, t, win32gui.GetClassName(h)))
    win32gui.EnumWindows(cb, None)
    return out

def children(h):
    out = []
    def cb(c, _):
        out.append(c)
    win32gui.EnumChildWindows(h, cb, None)
    return out

def main():
    cmd = sys.argv[1]
    mains = find_main()
    if not mains:
        print('NO WINDOW'); return
    if cmd == 'list':
        for h, t, c in mains:
            print('TOP', hex(h), c, repr(t), win32gui.GetWindowRect(h))
            for ch in children(h):
                if not win32gui.IsWindowVisible(ch):
                    continue
                cls = win32gui.GetClassName(ch)
                txt = win32gui.GetWindowText(ch)
                r = win32gui.GetWindowRect(ch)
                extra = ''
                if cls in ('TCheckBox', 'TRadioButton'):
                    extra = ' checked=%d' % win32gui.SendMessage(ch, win32con.BM_GETCHECK, 0, 0)
                print(' ', hex(ch), cls, repr(txt)[:60], r, extra)
        return
    h = mains[0][0]
    if cmd in ('click', 'check'):
        cap = sys.argv[2]
        for ch in children(h):
            if win32gui.GetWindowText(ch).replace('&', '') == cap:
                if cmd == 'check':
                    want = int(sys.argv[3])
                    cur = win32gui.SendMessage(ch, win32con.BM_GETCHECK, 0, 0)
                    if cur != want:
                        win32gui.PostMessage(ch, win32con.BM_CLICK, 0, 0)
                    print('check', cap, cur, '->', want)
                else:
                    win32gui.PostMessage(ch, win32con.BM_CLICK, 0, 0)
                    print('clicked', cap)
                return
        print('NOT FOUND', cap)
    elif cmd == 'close':
        win32gui.PostMessage(h, win32con.WM_CLOSE, 0, 0)
        print('close sent')

main()
