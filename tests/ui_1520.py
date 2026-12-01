import importlib.machinery, importlib.util, os, sys, tempfile, json, traceback, subprocess
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
if os.environ.get("THEME"): json.dump({"theme": os.environ["THEME"]}, open(os.path.join(tmp, "ajustes.json"), "w"))
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.steam_recent = lambda n=5: []
d.hw_badges = lambda: [("Ryzen 5 9600X", "#c62828"), ("RX 9070 XT", "#c62828"), ("32 GB RAM", "#2d3e55")]
d.hw_details = lambda si=None: {"cpu": ("AMD Ryzen 5 9600X 6-Core Processor", [("Núcleos", "6 núcleos / 12 hilos"), ("Frecuencia base", "3.9 GHz")]),
    "gpu": ("AMD Radeon RX 9070 XT", [("Memoria de video", "16 GB"), ("Driver", "Adrenalin 26.11.2"), ("Fecha del driver", "12/11/2026")]),
    "ram": ("Memoria RAM", [])}
d.ram_now = lambda: (11.2, 31.1)
root = d.build_ui()
root.report_callback_exception = lambda *a: traceback.print_exception(*a)
import tkinter as tk
def find(w, txt):
    for c in w.winfo_children():
        try:
            if c.cget("text") == txt: return c
        except Exception: pass
        r = find(c, txt)
        if r: return r
which = sys.argv[1]
def go():
    l = find(root, which); assert l is not None
    l.event_generate("<Enter>")
    root.after(600, shot)
def shot():
    root.update(); subprocess.run(["import", "-window", "root", sys.argv[2]])
    l = find(root, which); l.event_generate("<Leave>"); root.update()
    print("bg after leave", l.cget("bg"))
    root.destroy()
root.after(2500, go)
root.mainloop()
print("OK ui_1520")
