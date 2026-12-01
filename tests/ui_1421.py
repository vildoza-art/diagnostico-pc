import importlib.machinery, importlib.util, os, sys, tempfile, shutil, json, time, traceback
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
sd = os.path.join(tmp, "sesiones", "20261129_000643_Overwatch.exe"); os.makedirs(sd)
shutil.copy("/mnt/user-data/uploads/0334f72e-resumen.json", os.path.join(sd, "resumen.json"))
open(os.path.join(sd, "informe.html"), "w").write("x")
print(d.latest_session()[0])
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.notify_error = lambda *a, **k: print("NOTIFY", a)
mode = sys.argv[1]
if mode == "none": d.steam_recent = lambda n=5: []
else: d.steam_recent = lambda n=5: [{"appid": "2357570", "name": "Overwatch®", "dir": "Overwatch", "last": time.time() - 200, "mins": 9000, "running": False}]
root = d.build_ui()
root.report_callback_exception = lambda *a: traceback.print_exception(*a)
def chk():
    lf = None
    import tkinter as tk
    def walk(w, dep=0):
        for c in w.winfo_children():
            try: t = c.cget("text")
            except Exception: t = ""
            if t: print("  "*dep, t)
            walk(c, dep+1)
    for w in root.winfo_children():
        if isinstance(w, tk.Toplevel) and w.winfo_viewable(): walk(w)
for ms, fn in [(1500, root._fly_open), (3500, chk), (3800, root.destroy)]: root.after(ms, fn)
root.mainloop()
