# 1.58.3: escala de arranque distinta a la del monitor de la bandeja -> al abrir el panel se reabre (si no hay nada en curso)
import importlib.machinery, importlib.util, tempfile, sys
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.START_HIDDEN[0] = True
MON = {"dpi": 144}
d.set_dpi_awareness = lambda: "pmv2"
d.monitor_at = lambda x=None, y=None: {"rect": (0, 0, 1920, 1080), "work": (0, 0, 1920, 1040), "dpi": MON["dpi"]}
CALLS = []
d.relaunch_after_update = lambda hidden=False, extra=(): CALLS.append((hidden, list(extra)))
root = d.build_ui()
R = {}
def a():
    root._fly_open(); root.update()                 # misma escala: abre normal
    R["same"] = (len(CALLS), root.winfo_exists())
    root._fly_open(); root.update()                 # lo cierra
    MON["dpi"] = 96                                 # ahora la bandeja está en un monitor al 100 %
    root.after(600, b)
def b():
    try:
        root._fly_open()
    except Exception as e:
        R["err"] = repr(e)
    R["calls"] = list(CALLS)
    try:
        R["alive"] = bool(root.winfo_exists())
        root.destroy()
    except Exception:
        R["alive"] = False
root.after(1500, a)
try:
    root.mainloop()
except SystemExit:
    pass
print(R)
assert R["same"][0] == 0 and R["calls"] == [(True, ["--panel"])], R
print("OK ui_1583")
