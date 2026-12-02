import importlib.machinery, importlib.util, tempfile, subprocess, faulthandler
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
    zs = list(d.__dict__.get("x", {}) or [])
    hl = [i for i in cv.find_all() if cv.type(i) == "image" and cv.itemcget(i, "state") == "hidden"]
    R["hidden_hl"] = len(hl)
    # real pointer over each zone (warp)
    shots = 0
    for i in hl:
        cv.itemconfigure(i, state="normal"); b = cv.bbox(i); cv.itemconfigure(i, state="hidden")
        cv.event_generate("<Motion>", warp=True, x=(b[0]+b[2])//2, y=(b[1]+b[3])//2); root.update()
        R.setdefault("lit", []).append(cv.itemcget(i, "state"))
        subprocess.run(["import", "-window", "root", "/tmp/zz%d.png" % shots]); shots += 1
    cv.event_generate("<Motion>", warp=True, x=5, y=5); root.update()
    R["after"] = [cv.itemcget(i, "state") for i in hl]
    root.after(1500, lambda: (print(R, flush=True), root.destroy()))
root.after(2500, go); root.mainloop()
