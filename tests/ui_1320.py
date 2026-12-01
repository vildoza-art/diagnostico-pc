import importlib.machinery, importlib.util, os, sys, subprocess, tempfile, shutil, json
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
out = sys.argv[1]; tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
sd = os.path.join(tmp, "sesiones", "20261127_213307_eFootball.exe"); os.makedirs(sd)
shutil.copy("/mnt/user-data/uploads/d1279ba1-resumen.json", os.path.join(sd, "resumen.json"))

shutil.copy("/tmp/icon32.png", os.path.join(sd, "icono.png"))
open(os.path.join(sd, "informe.html"), "w").write("<html></html>")
class FakeHw:
    name = "HWiNFO"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","CPU [#0]","Temperature","CPU (Tctl/Tdie)"): 66.0}
    def close(self): pass
d.SensorReader = FakeHw; d.HwinfoReader = FakeHw
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.hw_badges = lambda: [("Ryzen 5 9600X", "#c62828"), ("RX 9070 XT", "#c62828"), ("32 GB RAM", "#2d3e55")]
d.is_admin = lambda: True
if os.environ.get("THEME"):
    json.dump({"theme": os.environ["THEME"]}, open(os.path.join(tmp, "ajustes.json"), "w"))

import time as _t
G = 2 ** 30; now = _t.time()
procs = [{"N": "chrome", "I": i, "W": int(0.26 * G), "P": int(0.2 * G), "S": now - 7200} for i in range(12)]
procs += [{"N": "steamwebhelper", "I": 100, "W": int(0.6 * G), "P": int(0.4 * G), "S": now - 9000},
          {"N": "Discord", "I": 200, "W": int(0.55 * G), "P": int(0.4 * G), "S": now - 9000},
          {"N": "RadeonSoftware", "I": 300, "W": int(0.38 * G), "P": int(0.3 * G), "S": now - 20000},
          {"N": "MsMpEng", "I": 301, "W": int(0.25 * G), "P": int(0.3 * G), "S": None},
          {"N": "pythonw", "I": os.getpid(), "W": 85 * 2 ** 20, "P": 60 * 2 ** 20, "S": now - 60}]
CALLS = {"n": 0}
def fake_collect():
    CALLS["n"] += 1
    pr = [dict(p) for p in procs]
    if CALLS["n"] > 1:
        for p in pr:
            if p["N"] == "chrome": p["P"] += int(0.19 * G)
    _t.sleep(0.4)
    return {"when": _t.time(), "uptime_s": 6 * 86400 + 4 * 3600, "fast_startup": True,
            "ram": {"total_mb": 31892, "used_mb": 12700, "commit_mb": 19000, "commit_limit_mb": 37000},
            "disks": [{"letter": "C:", "total_gb": 998, "free_gb": 137}, {"letter": "E:", "total_gb": 240, "free_gb": 120}],
            "procs": pr, "startup": [("a", True)] * 9, "errors": []}
d.pcm_collect = fake_collect
TR={}
d.ram_trim = lambda extra_skip=(), cancel=None: TR.setdefault('r', {'before': 14000, 'after': 11200, 'n': 87, 'skipped': 5})
root = d.build_ui()
W_ = int(os.environ.get("W", "1100"))
def shot(name, win=None):
    root.update(); subprocess.run(["import", "-window", "root", os.path.join(out, name + ".png")])
def find_btn(w, text):
    for c in w.winfo_children():
        try:
            if str(c.cget("text")) == text: return c
        except Exception: pass
        r = find_btn(c, text)
        if r: return r
pre = os.environ.get("THEME", "Oscuro") + str(W_)
def open_():
    find_btn(root, d.BTN_PCM).invoke()
def upd():
    for t in root.winfo_children():
        if isinstance(t, __import__('tkinter').Toplevel) and t.title().startswith("PC Manager"):
            find_btn(t, "Actualizar").invoke()
def ramfree():
    for t in root.winfo_children():
        if isinstance(t, __import__('tkinter').Toplevel) and t.title().startswith("PC Manager"):
            find_btn(t, "Liberar RAM").invoke()
steps = [(1700, open_), (3400, ramfree), (6500, lambda: shot(pre + "_ram")), (6700, root.destroy)]
for ms, fn in steps: root.after(ms, fn)
root.geometry("%dx720+0+0" % W_)
root.mainloop()
print("CALLS", CALLS["n"], TR); assert CALLS["n"] == 2 and TR
