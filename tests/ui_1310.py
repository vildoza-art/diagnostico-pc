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
def fake_scan(targets, admin, cancel=None, on_progress=None, now=None):
    import time as tt
    vals = {"user_temp": 1.8 * G, "win_temp": 0.35 * G, "wu": 2.6 * G, "do": 0.9 * G, "wer": 0.04 * G, "recycle": 0.6 * G}
    for i, t in enumerate(targets):
        on_progress and on_progress(i, len(targets), t["name"]); tt.sleep(0.1)
    return {t["key"]: {"bytes": int(vals[t["key"]]), "files": 10, "blocked": None} for t in targets}
d.clean_scan = fake_scan
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 6 * 86400 + 4 * 3600}
d.pcm_startup_entries = lambda: [
    {"name": "Discord", "on": True, "hive": "HKCU", "sub": "Run", "val": "Discord", "cmd": "x", "where": "tu usuario"},
    {"name": "Steam", "on": True, "hive": "HKCU", "sub": "Run", "val": "Steam", "cmd": "x", "where": "tu usuario"},
    {"name": "SecurityHealth", "on": True, "hive": "HKLM", "sub": "Run", "val": "SecurityHealth", "cmd": "x", "where": "todos los usuarios"},
    {"name": "AMDNoiseSuppression", "on": True, "hive": "HKLM", "sub": "Run", "val": "a", "cmd": "x", "where": "todos los usuarios"},
    {"name": "Spotify", "on": False, "hive": "HKCU", "sub": "StartupFolder", "val": "Spotify.lnk", "cmd": "x", "where": "carpeta Inicio"},
    {"name": "EpicGamesLauncher", "on": False, "hive": "HKCU", "sub": "Run", "val": "E", "cmd": "x", "where": "tu usuario"}]
def fake_net(cancel=None, on_progress=None, phase_s=10):
    import time as tt
    for x in range(30):
        on_progress and on_progress(x + 1, 30, ["ping sin carga", "ping descargando", "ping subiendo"][x // 10]); tt.sleep(0.1)
    ph = {"idle": {"med": 12.0, "jit": 3.0, "loss": 0.0, "n": 40}, "down": {"med": 16.0, "jit": 3, "loss": 0, "n": 40},
          "up": {"med": 18.0, "jit": 4, "loss": 0, "n": 40}}
    return {"gw": "192.168.5.1", "phases": ph, "mbps": {"down": 287.0, "up": 48.0}, "err": None,
            "grade": d.net_grade(ph["idle"], ph["down"], ph["up"])}
d.net_quick_test = fake_net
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
R = {}
ONLINE = {"v": None}
d.update_check_online = lambda repo=None, http_get=None: ONLINE["v"]
d.update_find_local = lambda folder=None, current=None: (None, None)
def lbl_text(w, starts):
    for c in w.winfo_children():
        try:
            t = str(c.cget("text"))
            if t.startswith(starts): return c
        except Exception: pass
        r = lbl_text(c, starts)
        if r: return r
def s1():
    R["ini"] = lbl_text(root, "v1.").cget("text")
    lbl_text(root, "v1.").event_generate("<Button-1>")
def s2():
    R["tras_buscar"] = lbl_text(root, "Al día").cget("text") if lbl_text(root, "Al día") else None
    ONLINE["v"] = {"version": "9.0.0", "url": "x", "sha256": None, "notes": ""}
    lbl_text(root, "Al día").event_generate("<Button-1>") if lbl_text(root, "Al día") else None
def s3():
    w = lbl_text(root, "Actualizar a")
    R["hay"] = w.cget("text") if w else None
    root._fly_open()
def s4():
    shot(pre + "_corner"); 
for ms, fn in [(2500, s1), (4500, s2), (8000, s3), (9000, s4), (9800, root.destroy)]: root.after(ms, fn)
root.geometry("%dx720+0+0" % W_)
root.mainloop()
print(R); assert R["ini"].startswith("v1.31") and R["tras_buscar"] and R["hay"] == "Actualizar a v9.0.0"
print("OK ui_1310")
