# Panel de la bandeja (1.57): tarjetas sobre lienzo; al pasar el mouse se ilumina la tarjeta sin errores; tiempo de apertura
import importlib.machinery, importlib.util, os, sys, time, tempfile, traceback, subprocess
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
root = d.build_ui(); root.geometry("1100x720+0+0")
ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
import tkinter as tk
def panel():
    for w in root.winfo_children():
        if isinstance(w, tk.Toplevel) and w.overrideredirect(): return w
def find(w, txt):
    for c in w.winfo_children():
        try:
            if str(c.cget("text")) == txt: return c
        except Exception: pass
        r = find(c, txt)
        if r: return r
R = {}
def go():
    t0 = time.perf_counter(); root._fly_open(); root.update(); R["open_ms"] = (time.perf_counter() - t0) * 1000
    root.after(600, step)
def step():
    print("step", flush=True)
    p = panel(); cv = [c for c in p.winfo_children() if c.winfo_class() == "Canvas"][0]
    lab = find(p, "Modo juego")
    before = {i: cv.itemcget(i, "image") for i in cv.find_withtag("card")}
    lab.event_generate("<Enter>"); root.update()
    after = {i: cv.itemcget(i, "image") for i in cv.find_withtag("card")}
    R["changed"] = sum(1 for i in before if before[i] != after[i])
    lab.event_generate("<Leave>"); root.update(); root.after(120); root.update()
    R["restored"] = before == {i: cv.itemcget(i, "image") for i in cv.find_withtag("card")}
    subprocess.run(["import", "-window", "root", "/tmp/p1570.png"])
    root._fly_open(); root.update()                   # cierra
    def again():
        t0 = time.perf_counter(); root._fly_open(); root.update(); R["reopen_ms"] = (time.perf_counter() - t0) * 1000
        root.after(400, fin)
    root.after(900, again)
def fin():
    print(R, "errors", len(ERR)); root.destroy()
root.after(2500, go); root.mainloop()
assert R["changed"] == 1 and R["restored"] and not ERR
print("OK ui_1570")
