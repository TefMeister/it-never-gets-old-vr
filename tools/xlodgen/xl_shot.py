"""PrintWindow the LODGen Options dialog to a PNG (no focus change). Also dump combo values."""
import sys, ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(2)
import win32gui, win32ui, win32con
from PIL import Image

def find(title):
    res = []
    def cb(h, _):
        if win32gui.IsWindowVisible(h) and win32gui.GetWindowText(h) == title:
            res.append(h)
    win32gui.EnumWindows(cb, None)
    return res[0] if res else None

h = find('LODGen Options')
l, t, r, b = win32gui.GetWindowRect(h)
w, ht = r - l, b - t
hdc = win32gui.GetWindowDC(h)
mfc = win32ui.CreateDCFromHandle(hdc)
save = mfc.CreateCompatibleDC()
bmp = win32ui.CreateBitmap()
bmp.CreateCompatibleBitmap(mfc, w, ht)
save.SelectObject(bmp)
ctypes.windll.user32.PrintWindow(h, save.GetSafeHdc(), 2)
info = bmp.GetInfo()
img = Image.frombuffer('RGB', (info['bmWidth'], info['bmHeight']), bmp.GetBitmapBits(True), 'raw', 'BGRX', 0, 1)
img.save(sys.argv[1])
print('saved', sys.argv[1], w, ht, 'origin', l, t)

def kids(p):
    o = []
    win32gui.EnumChildWindows(p, lambda c, _: o.append(c), None)
    return o
for c in kids(h):
    if win32gui.GetClassName(c) == 'TComboBox' and win32gui.IsWindowVisible(c):
        n = win32gui.SendMessage(c, win32con.CB_GETCOUNT, 0, 0)
        cur = win32gui.SendMessage(c, win32con.CB_GETCURSEL, 0, 0)
        items = []
        for i in range(n):
            ln = win32gui.SendMessage(c, win32con.CB_GETLBTEXTLEN, i, 0)
            buf = ctypes.create_unicode_buffer(ln + 1)
            ctypes.windll.user32.SendMessageW(c, win32con.CB_GETLBTEXT, i, buf)
            items.append(buf.value)
        print(hex(c), win32gui.GetWindowRect(c), 'cur=', items[cur] if 0 <= cur < n else cur, items[:12])
