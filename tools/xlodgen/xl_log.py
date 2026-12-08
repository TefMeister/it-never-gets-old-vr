import sys, ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(2)
import win32gui, win32con
res=[]
win32gui.EnumWindows(lambda h,_: res.append(h) if win32gui.GetClassName(h)=='TfrmMain' else None, None)
o=[]; win32gui.EnumChildWindows(res[0], lambda c,_: o.append(c), None)
m=[c for c in o if win32gui.GetClassName(c)=='TMemo'][0]
n=win32gui.SendMessage(m, win32con.WM_GETTEXTLENGTH,0,0)
buf=ctypes.create_unicode_buffer(n+1); ctypes.windll.user32.SendMessageW(m, win32con.WM_GETTEXT, n+1, buf)
raw=buf.value
alt=raw.encode('utf-16-le',errors='replace').decode('cp1252',errors='replace')
# the memo sometimes hands back ANSI bytes packed as wide text: keep whichever reads as more plain letters
score=lambda t: sum(c.isascii() and c.isalnum() for c in t)/max(1,len(t))
txt=alt if score(alt)>score(raw) else raw
open(sys.argv[1],'w',encoding='utf-8').write(txt)
lines=txt.splitlines(); print(win32gui.GetWindowText(res[0])); print('\n'.join(lines[-int(sys.argv[2]):]))
