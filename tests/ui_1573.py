# Panel: zona de la flechita (Medir un juego / Refrescar PC) se ilumina por posición del mouse (puntero real) y se apaga
import importlib.machinery, importlib.util, tempfile, subprocess, faulthandler, sys
faulthandler.dump_traceback_later(40, exit=True)
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
root = d.build_ui(); root.geometry("900x700+0+0")
import tkinter as tk
R = {}
def go():
    root._fly_open(); root.after(900, s2)
def s2():
    p = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel) and w.overrideredirect()][0]
    cv = [c for c in p.winfo_children() if c.winfo_class() == "Canvas"][0]
    zs = root._fly_zones(); R["zones"] = len(zs)
    for n, ((x0, y0, x1, y1), mz) in enumerate(zs):
        cv.event_generate("<Motion>", warp=True, x=x1 - 20, y=(y0 + y1) // 2); root.update()
        R.setdefault("lit", []).append(cv.itemcget(mz["ids"]["hl"], "image") == str(mz["im"][1]))
        subprocess.run(["import", "-window", "root", "/tmp/zz%d.png" % n])
    cv.event_generate("<Motion>", warp=True, x=5, y=5); root.update()
    R["off"] = all(cv.itemcget(mz["ids"]["hl"], "image") == str(mz["im"][0]) for _b, mz in zs)
    root.after(800, lambda: (print(R, flush=True), root.destroy()))
root.after(2500, go); root.mainloop()
assert R["zones"] == 2 and all(R["lit"]) and R["off"], R
print("OK ui_1573")
