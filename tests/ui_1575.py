# Panel: midiendo, la zona derecha del botón es una cruz que cancela (llama a la cancelación de la tarea)
import importlib.machinery, importlib.util, tempfile, subprocess, faulthandler
faulthandler.dump_traceback_later(40, exit=True)
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30}
root = d.build_ui(); root.geometry("900x700+0+0")
import tkinter as tk
R = {"cancel": 0}
def go():
    S = root._state
    ps, pset, pd = root._prog
    S["pm"] = object()
    ps("Midiendo el juego — 00:05", det=False, cancel=lambda: R.__setitem__("cancel", R["cancel"] + 1))
    root._fly_open(); root.after(1500, s2)
def s2():
    p = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel) and w.overrideredirect()][0]
    cv = [c for c in p.winfo_children() if c.winfo_class() == "Canvas"][0]
    zs = [z for z in root._fly_zones() if z[1]["icon"] == "x"]
    R["xzones"] = len(zs)
    (x0, y0, x1, y1), mz = zs[0]
    cv.event_generate("<Motion>", warp=True, x=x1 - 20, y=(y0 + y1) // 2); root.update()
    subprocess.run(["import", "-window", "root", "/tmp/zcancel.png"])
    cv.event_generate("<Button-1>", x=x1 - 20, y=(y0 + y1) // 2); root.update()
    root.after(500, lambda: (print(R, flush=True), root.destroy()))
root.after(2500, go); root.mainloop()
assert R["xzones"] == 1 and R["cancel"] == 1, R
print("OK ui_1575")
