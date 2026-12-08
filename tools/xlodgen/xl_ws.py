"""Worldspace list in LODGen Options: count, toggle items by Space (VCL TCheckListBox), scroll for pictures.
usage: xl_ws.py count | toggle <from> <to> | top <index>
"""
import sys, ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(2)
import win32gui, win32con

res = []
win32gui.EnumWindows(lambda h, _: res.append(h) if win32gui.IsWindowVisible(h) and win32gui.GetWindowText(h) == 'LODGen Options' else None, None)
H = res[0]
o = []
win32gui.EnumChildWindows(H, lambda c, _: o.append(c), None)
LB = [c for c in o if win32gui.GetClassName(c) == 'TCheckListBox'][0]
n = win32gui.SendMessage(LB, win32con.LB_GETCOUNT, 0, 0)
cmd = sys.argv[1]
if cmd == 'count':
    print(n)
elif cmd == 'toggle':
    a, b = int(sys.argv[2]), min(int(sys.argv[3]), n - 1)
    for i in range(a, b + 1):
        win32gui.SendMessage(LB, win32con.LB_SETCURSEL, i, 0)
        win32gui.SendMessage(LB, win32con.WM_CHAR, 0x20, 0)
    print('toggled', a, b)
elif cmd == 'top':
    win32gui.SendMessage(LB, win32con.LB_SETTOPINDEX, int(sys.argv[2]), 0)
    print('top', sys.argv[2])
