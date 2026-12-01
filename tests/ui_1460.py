import importlib.machinery, importlib.util, os, sys, tempfile, json, traceback, subprocess
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
if os.environ.get("THEME"): json.dump({"theme": os.environ["THEME"]}, open(os.path.join(tmp, "ajustes.json"), "w"))
d.LOG_PATH = os.path.join(tmp, "error_log.txt")
open(d.LOG_PATH, "w", encoding="utf-8").write('[2026-11-29 00:41:12] [ERROR] No se pudo analizar la conexión de la partida\nTraceback (most recent call last):\n  File "C:\\Users\\juanp\\DiagnosticoPC\\diagnostico_bios.pyw", line 3150, in result\n    res = match_net_analyze(flows)\nKeyError: \'in\'\n')
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.hw_badges = lambda: [("Ryzen 5 9600X", "#c62828"), ("RX 9070 XT", "#c62828"), ("32 GB RAM", "#2d3e55")]
d.notify_error = lambda *a, **k: print("NOTIFY", a)
d.steam_recent = lambda n=5: []
import webbrowser; OPEN = []; webbrowser.open = lambda u: OPEN.append(u)
root = d.build_ui()
root.report_callback_exception = lambda *a: traceback.print_exception(*a)
def go():
    root._report_open()
def typ():
    w = d_find(root)
    w.insert("1.0", "Se cerró solo cuando terminé de medir Overwatch, la PC de juanp")
    w.event_generate("<KeyRelease>")
def d_find(w):
    import tkinter as tk
    for c in w.winfo_children():
        if isinstance(c, tk.Text) and int(c.cget("height")) == 4: return c
        r = d_find(c)
        if r: return r
def shot():
    root.update(); subprocess.run(["import", "-window", "root", sys.argv[1]])
def gh():
    import tkinter as tk
    def f(w):
        for c in w.winfo_children():
            try:
                if c.cget("text") == "Abrir en GitHub": c.invoke(); return True
            except Exception: pass
            if f(c): return True
    f(root); print("URL", OPEN[0][:160] if OPEN else None); print("CLIP", root.clipboard_get()[:80])
for ms, fn in [(1200, go), (1600, typ), (2300, shot), (2500, gh), (2800, lambda: subprocess.run(["import", "-window", "root", sys.argv[1] + "_2.png"])), (3000, root.destroy)]: root.after(ms, fn)
root.mainloop()
