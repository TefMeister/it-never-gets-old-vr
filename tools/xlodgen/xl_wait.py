import time, ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(2)
import win32gui
def title():
    r=[]
    win32gui.EnumWindows(lambda h,_: r.append(win32gui.GetWindowText(h)) if win32gui.GetClassName(h)=='TfrmMain' else None, None)
    return r[0] if r else None
t0=time.time()
while True:
    t=title()
    if t is None: print('WINDOW GONE'); break
    if 'Generating' not in t and 'Running' not in t: print('DONE', t, int(time.time()-t0),'s'); break
    time.sleep(20)
