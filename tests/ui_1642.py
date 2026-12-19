# 1.64.2: panel de la bandeja en modo vidrio (simulado en Linux): tarjetas con el color transparente, interruptor
import importlib.machinery, importlib.util, tempfile, os, traceback
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
d.vidrio_disponible = lambda: True
d.vidrio_aplicar = lambda w, tema: True
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
import tkinter as tk
def walk(w):
    yield w
    for c in w.winfo_children():
        yield from walk(c)
def panel():
    return [w for w in root.winfo_children() if isinstance(w, tk.Toplevel) and w.overrideredirect()]
R = {}
def a():
    root._fly_open(); root.update(); root.after(700, b)
def b():
    p = panel()[0]
    cv = [c for c in p.winfo_children() if c.winfo_class() == "Canvas"][0]
    R["cv_key"] = cv.cget("bg") == d.VIDRIO_KEY["dark"]
    frames = [w for w in walk(p) if w.winfo_class() in ("Frame", "Label")]
    R["key_frames"] = sum(1 for w in frames if str(w.cget("bg")) == d.VIDRIO_KEY["dark"])
    imgs = [cv.itemcget(i, "image") for i in cv.find_withtag("card")]
    R["cards"] = len(imgs)
    R["glows"] = len(cv.find_withtag("glow"))
    R["switch"] = any(w.winfo_class() == "Label" and str(w.cget("image")).startswith("pyimage") and w.winfo_reqwidth() >= 30
                      and w.winfo_reqheight() < 40 for w in walk(p))
    root._fly_open(); root.update()                      # cierra
    d.vidrio_disponible = lambda: False                  # sin vidrio: vuelve el fondo de siempre
    root.after(900, c)
def c():
    root._fly_open(); root.update(); root.after(700, e)
def e():
    p = panel()[0]
    cv = [c for c in p.winfo_children() if c.winfo_class() == "Canvas"][0]
    R["liso_bg"] = cv.cget("bg") != d.VIDRIO_KEY["dark"]
    R["liso_frames"] = sum(1 for w in walk(p) if w.winfo_class() in ("Frame", "Label") and str(w.cget("bg")) == d.VIDRIO_KEY["dark"])
    R["liso_glows"] = len(cv.find_withtag("glow"))
    print(R, "errores", len(ERR))
    assert R["cv_key"] and R["key_frames"] == 0 and R["glows"] == 0 and R["switch"] and R["cards"] >= 6
    assert R["liso_bg"] and R["liso_frames"] == 0 and R["liso_glows"] == 3 and not ERR
    print("OK ui_1642"); os._exit(0)
root.after(15000, lambda: (print("timeout", R), os._exit(1)))
root.after(800, a); root.mainloop()
