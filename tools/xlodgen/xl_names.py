"""Names in the worldspace list of LODGen Options, in the order xl_ws.py counts them. usage: xl_names.py"""
import sys, ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(2)
import win32gui, win32con

res = []
win32gui.EnumWindows(lambda h, _: res.append(h) if win32gui.IsWindowVisible(h) and win32gui.GetWindowText(h) == 'LODGen Options' else None, None)
o = []
win32gui.EnumChildWindows(res[0], lambda c, _: o.append(c), None)
LB = [c for c in o if win32gui.GetClassName(c) == 'TCheckListBox'][0]
send = ctypes.windll.user32.SendMessageW
for i in range(send(LB, win32con.LB_GETCOUNT, 0, 0)):
    b = ctypes.create_unicode_buffer(send(LB, win32con.LB_GETTEXTLEN, i, 0) + 1)
    send(LB, win32con.LB_GETTEXT, i, b)
    print(i, b.value)
