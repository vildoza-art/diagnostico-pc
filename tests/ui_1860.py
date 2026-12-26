# 1.86.0: la ventana grande se acomoda al cambiar de pantalla (TV); el indicador sigue la escala y deja margen
import os as _os; _os.environ["DIAGPC_QT_INPROC"] = "1"
import importlib.machinery, importlib.util, tempfile, os, sys, traceback, tkinter as tk
loader = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
d = importlib.util.module_from_spec(importlib.util.spec_from_loader("diag", loader)); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = d.DATA_ROOT = t; d.steam_recent = lambda n=5: []; d.icon_real = d.icon
M = {"rect": (0, 0, 3840, 2160), "work": (0, 0, 3840, 2100), "dpi": 144}
# reglas puras
a = (0, 0, 1920, 1040)
assert d.revisar_ventana(1.0, a, None, False) is None and d.revisar_ventana(1.0, a, {"dpi": 96, "work": a}, False) is None
assert d.revisar_ventana(1.5, a, {"dpi": 96, "work": a}, False) == "reabrir" and d.revisar_ventana(1.5, a, {"dpi": 96, "work": a}, True) == "esperar"
assert d.revisar_ventana(1.0, (0, 0, 3840, 2100), {"dpi": 96, "work": a}, False) == "acomodar"
assert d.hud_margen((0, 0, 1920, 1080), 16) == 58 and d.hud_margen((0, 0, 400, 300), 16) == 16
# indicador: arranca al 100 % y el juego está en una TV al 150 %
d.icon = lambda *a, **k: ""
d.list_monitors = lambda: ([M["rect"]], M["rect"]); d.foreground_monitor_rect = lambda: M["rect"]; d.monitor_at = lambda x=None, y=None: dict(M)
r0 = tk.Tk(); H = d.LiveHud(r0, scale=1.0, mult=1.0); r0.update()
assert H.scale == 1.5 and H.h == 81, (H.scale, H.h)
H.muestra(); r0.update()
x, y = H.win.winfo_x(), H.win.winfo_y(); assert (x, y) == (3840 - H.w - 115, 115), (x, y, H.w)
M.update(rect=(0, 0, 1920, 1080), work=(0, 0, 1920, 1040), dpi=96); H._place(); r0.update()
assert H.h == 54 and H.win.winfo_x() == 1920 - H.w - 58 and H.win.winfo_height() == 54, (H.h, H.win.winfo_x())
H.close(); r0.destroy()
# ventana grande
import subprocess
M.update(rect=(0, 0, 1920, 1080), work=(0, 0, 1920, 1040), dpi=96)
d.set_dpi_awareness = lambda: "pmv2"; ABIERTOS = []; d.relaunch_after_update = lambda hidden=False, extra=(): ABIERTOS.append((hidden, list(extra)))
root = d.build_ui(); ERR = []; root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def foco(): root.event_generate("<FocusIn>")
def paso1():
    M.update(work=(0, 0, 1280, 680)); foco(); root.after(1600, paso2)
def paso2():
    root.update(); assert not ABIERTOS and root.winfo_width() <= 1280 and root.winfo_height() <= 680, (root.winfo_width(), root.winfo_height())
    M.update(dpi=144); foco(); root.after(1600, paso3)
def paso3(): pass
sys.excepthook = lambda *a: (traceback.print_exception(*a), os._exit(1))
root.after(2500, paso1); root.after(20000, lambda: os._exit(2)); root.mainloop()      # al reabrirse, esta copia se cierra
assert ABIERTOS == [(False, ["--escala", "--pantalla=640,340"])] and not ERR, (ABIERTOS, ERR)
print("OK ui_1860", flush=True); os._exit(0)
