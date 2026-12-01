import runpy, os, types, time
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
calls = []
class Base:
    def __init__(self, *a, **k): self._hwnd = 7
    def _on_notify(self, w, l): calls.append(("menu", l))
ev = []
C = m["tray_icon_class"](Base, ev.append)
import ctypes
T = {"ms": 1000}
class U:
    shift = False
    def GetKeyState(self, k): return 0x8000 if U.shift else 0
    def SetForegroundWindow(self, h): calls.append(("fg", h))
    def GetDoubleClickTime(self): return 500
    def GetMessageTime(self): return T["ms"]
ctypes.windll = types.SimpleNamespace(user32=U())
i = C()
def click(l, at): T["ms"] = at; i._on_notify(0, l)
click(0x0202, 1000); assert ev == []; time.sleep(0.15); assert ev == []; time.sleep(0.2); assert ev == ["panel"]   # un clic: panel a los 0,25 s
ev.clear(); click(0x0202, 5000); click(0x0202, 5200); time.sleep(0.5); assert ev == ["open"], ev   # doble: solo el programa
ev.clear(); click(0x0205, 9000); click(0x0205, 9220); time.sleep(0.5); assert ev == ["open"], ev   # doble derecho
# la PC ocupada: el segundo clic se atiende tarde, pero la hora real del clic dice que fue doble
ev.clear(); click(0x0202, 12000); time.sleep(0.12); click(0x0202, 12240); time.sleep(0.5); assert ev == ["open"], ev
ev.clear(); click(0x0202, 20000); click(0x0202, 20900); time.sleep(0.5); assert ev == ["panel", "panel"] or ev == ["panel"], ev
ev.clear(); click(0x0202, 30000); i._on_notify(0, 0x0203); click(0x0202, 30100); time.sleep(0.5); assert ev == ["open"], ev
U.shift = True; i._on_notify(0, 0x0205); assert calls[-1] == ("menu", 0x0205)
i._on_notify(0, 0x0200); assert calls[-1] == ("menu", 0x0200)
class Dummy: pass
assert m["tray_icon_class"](Dummy, ev.append) is Dummy
print("OK t_1242")
# GetMessageTime viejo (igual en dos clics separados por más de un segundo): no es doble clic
ev.clear(); click(0x0202, 40000); time.sleep(1.3); click(0x0202, 40000); time.sleep(0.5); assert ev == ["panel", "panel"], ev
print("OK t_1242b")
