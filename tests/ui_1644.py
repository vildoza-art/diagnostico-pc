# 1.64.4: si el aviso de versión nueva aparece mientras el panel se abre, el panel no queda cortado abajo
import importlib.machinery, importlib.util, tempfile, os, traceback
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
d.anim_on = lambda: True
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
import tkinter as tk
R = {}
def panel():
    return [w for w in root.winfo_children() if isinstance(w, tk.Toplevel) and w.overrideredirect()][0]
def a():
    root._fly_open(); root.update_idletasks()
    R["h0"] = panel().winfo_reqheight()
    root.after(40, b)                         # en plena animación de apertura
def b():
    root._upd["online"] = {"version": "9.9.9"}
    root._upd_row()
    root.after(900, c)
def c():
    p = panel(); p.update_idletasks()
    R["req"], R["h"] = p.winfo_reqheight(), p.winfo_height()
    print(R, "errores", len(ERR))
    assert R["req"] > R["h0"] and abs(R["h"] - R["req"]) <= 2 and not ERR
    print("OK ui_1644"); os._exit(0)
root.after(15000, lambda: (print("timeout", R), os._exit(1)))
root.after(1200, a); root.mainloop()
