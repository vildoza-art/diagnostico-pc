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
m["log_event"] = lambda *a, **k: None
def click(l, at): T["ms"] = at; i._on_notify(0, l)
# con avisos de "apretó": un clic normal abre el panel
click(0x0201, 1000); click(0x0202, 1050); time.sleep(0.4); assert ev == ["panel"], ev
# un "soltó" repetido sin "apretó" (íconos ocultos de la flecha ^) no cuenta como segundo clic
ev.clear(); click(0x0201, 5000); click(0x0202, 5050); click(0x0202, 5100); time.sleep(0.5); assert ev == ["panel"], ev
# doble clic real (apretó, soltó, doble, soltó): el programa completo
ev.clear(); click(0x0201, 9000); click(0x0202, 9050); i._on_notify(0, 0x0203); click(0x0202, 9150); time.sleep(0.5)
assert ev == ["open"], ev
# dos clics reales seguidos (con sus "apretó"): también el programa completo
ev.clear(); click(0x0201, 13000); click(0x0202, 13050); click(0x0201, 13150); click(0x0202, 13200); time.sleep(0.5)
assert ev == ["open"], ev
# aviso de "doble clic" de Windows con UN solo clic (apretó, soltó, doble sin segundo soltó): solo el panel
ev.clear(); click(0x0201, 17000); click(0x0202, 17050); i._on_notify(0, 0x0203); time.sleep(0.6)
assert ev == ["panel"], ev
print("OK t_1575")
