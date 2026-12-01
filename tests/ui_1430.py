import importlib.machinery, importlib.util, os, sys, tempfile, shutil, json, time, traceback, subprocess
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
base = json.load(open("/mnt/user-data/uploads/0334f72e-resumen.json"))
sd = os.path.join(tmp, "sesiones", "20261129_000643_Overwatch.exe"); os.makedirs(sd)
json.dump(base, open(os.path.join(sd, "resumen.json"), "w"))
b6 = os.path.join(tmp, "sesiones", "20261127_220000_bf6.exe"); os.makedirs(b6)
json.dump(dict(base, game="bf6.exe", avg_fps=141, low1_fps=98, game_mode=False, target=165), open(os.path.join(b6, "resumen.json"), "w"))
open(os.path.join(b6, "informe.html"), "w").write("x")
if os.path.isfile("/tmp/icon32.png"): shutil.copy("/tmp/icon32.png", os.path.join(b6, "icono.png"))
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.notify_error = lambda *a, **k: print("NOTIFY", a)
mode = sys.argv[1]
d.steam_recent = lambda n=5: [{"appid": "1665460", "name": "eFootball™", "dir": "eFootball", "last": time.time() - 90000, "mins": 75000, "running": False}]
d.prefetch_last_runs = lambda exes, folder=None: {"bf6.exe": time.time() - 300, "overwatch.exe": time.time() - 2000} if mode != "old" else {"bf6.exe": time.time() - 86400}
d.running_names = lambda: {"bf6.exe"} if mode == "run" else set()
root = d.build_ui()
root.report_callback_exception = lambda *a: traceback.print_exception(*a)
import tkinter as tk
def walk(w, dep=0):
    for c in w.winfo_children():
        try: t = c.cget("text")
        except Exception: t = ""
        if t: print("  "*dep, t)
        walk(c, dep+1)
def chk():
    def w2(w):
        for c in w.winfo_children():
            try: t = str(c.cget("text"))
            except Exception: t = ""
            if "juego abierto" in t or "Jugando ahora" in t: print("MAIN:", t)
            w2(c)
    w2(root)
    for w in root.winfo_children():
        if isinstance(w, tk.Toplevel) and w.winfo_viewable(): walk(w)
    if len(sys.argv) > 2:
        root.update(); subprocess.run(["import", "-window", "root", sys.argv[2]])
def main_line():
    print("MAIN:", [w.cget("text") for w in root.winfo_children()] and "")
for ms, fn in [(2500, root._fly_open), (4000, chk), (4300, root.destroy)]: root.after(ms, fn)
root.mainloop()
