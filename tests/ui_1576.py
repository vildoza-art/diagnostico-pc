# Inicio con Windows: si algo muestra la ventana en el primer minuto sin pedirla, vuelve a la bandeja; restore sí la muestra
import importlib.machinery, importlib.util, tempfile
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.START_HIDDEN[0] = True
root = d.build_ui()
R = {}
def a():
    root.deiconify(); root.after(600, b)
def b():
    R["after_stray_show"] = root.state()
    root._fly_open(); root.update()
    root.after(700, c)
def c():
    root._fly_open()                       # cierra el panel
    root.after(600, lambda: None)
    import tkinter as tk
    root.after(500, e)
def e():
    root._restore() if hasattr(root, "_restore") else None
    root.after(600, lambda: (R.__setitem__("after_restore", root.state()), print(R), root.destroy()))
root.after(1500, a); root.mainloop()
assert R["after_stray_show"] == "withdrawn" and R["after_restore"] == "normal", R
print("OK ui_1576")
