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
# 1.68.1: doble clic más lento que 0,25 s pero dentro del tiempo de Windows (0,5 s): el panel alcanza a abrirse y
# después el programa completo (el panel se cierra al abrir la ventana)
ev.clear(); click(0x0201, 21000); click(0x0202, 21050); time.sleep(0.32); click(0x0201, 21370); click(0x0202, 21400)
time.sleep(0.5)
assert ev == ["panel", "open"], ev
# dos clics separados por más de 0,5 s: dos veces el panel (abre y cierra), nunca el programa completo
ev.clear(); click(0x0201, 25000); click(0x0202, 25050); time.sleep(0.7); click(0x0201, 25800); click(0x0202, 25850)
time.sleep(0.5)
assert ev == ["panel", "panel"], ev
# 1.68.2: doble clic con la hora de Windows vieja en el segundo clic: vale el aviso "doble clic" de Windows
ev.clear(); click(0x0201, 40000); click(0x0202, 40050); i._on_notify(0, 0x0203); click(0x0202, 90000); time.sleep(0.5)
assert ev == ["open"], ev
print("OK t_1575")
