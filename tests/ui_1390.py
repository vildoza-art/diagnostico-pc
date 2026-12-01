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
d.ram_trim = lambda extra_skip=(), cancel=None: (__import__('time').sleep(0.5), {'before': 12700, 'after': 7000, 'n': 80, 'skipped': 2})[1]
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
import datetime as _dt
base = json.load(open(os.path.join(sd, "resumen.json")))
for i, (stamp, game, gm, low1, notable, avg) in enumerate([
        ("20261128_190000", "eFootball.exe", True, 56, 1, 60), ("20261126_210000", "eFootball.exe", False, 49, 5, 60),
        ("20261124_220000", "SparkingZERO-Win64-Shipping.exe", False, 51, 3, 60)]):
    s2 = os.path.join(tmp, "sesiones", stamp + "_" + game); os.makedirs(s2)
    b = dict(base, game=game, game_mode=gm, low1_fps=low1, notable_episodes=notable, avg_fps=avg, play_duration=1200)
    json.dump(b, open(os.path.join(s2, "resumen.json"), "w"))
    if i < 2:
        open(os.path.join(s2, "informe.html"), "w").write("x")
HZC = []
d.monitor_hz_check = lambda: [{"dev": "DISPLAY1", "name": "LG ULTRAGEAR", "w": 2560, "h": 1440, "cur": 60, "max": 165}]
d.gpu_driver_check = lambda drivers=None, today=None: {"kind": "old", "name": "AMD Radeon RX 9070 XT", "date": _dt.date(2026, 3, 4), "version": "32.0.21", "days": 269, "url": "https://www.amd.com/en/support/download/drivers.html"}
d.monitor_set_hz = lambda dev, hz: (HZC.append(hz), False)[1]
d.build_report = lambda *a, **k: (open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "informe_muestra.txt"), encoding="utf-8").read(), "SIN ERRORES")
import time as _time
d.mn_available = lambda: (True, "")
class FakeMN:
    def __init__(self, *a, **k):
        self.peer_pings = {"181.4.7.200": [[0, 48.0]]}; self.sample = []; self.error = ""; self.stopped = False
    def start(self): return True
    def current_peer(self, window_s=10.0): return ("181.4.7.200", 19300, "sparkingzero-win64-shipping.exe", 60.0)
    def stop(self): self.stopped = True
    def result(self, game=None, geo=True):
        return {"peers": [{"ip": "181.4.7.200", "port": 19300, "proc": "sparkingzero-win64-shipping.exe", "rate": 60.0,
                           "med_ms": 16.7, "gaps": 4, "gap_max": 420.0, "gaps_min": 0.4, "jit_p95": 6.0, "play_s": 600.0,
                           "ping_med": 48.0, "ping_p95": 61.0, "ping_loss": 0.0, "ping_n": 600, "ping_ok": 600,
                           "geo": {"country": "Chile", "city": "Santiago", "isp": "Entel", "server": False}}],
                "lines": 1000, "parsed": 900}
class FakeNS:
    def __init__(self): pass
    def start(self): pass
    def stop(self): pass
    def meta(self):
        t = _time.time() - 60
        return {"gw": "192.168.5.1", "inet": "1.1.1.1", "rows": [[t + k, 0.0, 12.0 + (k % 3)] for k in range(60)]}
d.MatchNet = FakeMN; d.NetSampler = FakeNS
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
import tkinter as _tk
def tops():
    return [t for t in root.winfo_children() if isinstance(t, _tk.Toplevel) and t.overrideredirect() and t.winfo_ismapped()]
def lbl(w, starts):
    for c in w.winfo_children():
        try:
            if str(c.cget("text")).startswith(starts): return c
        except Exception: pass
        r = lbl(c, starts)
        if r: return r
def s1():
    R["gm0"] = root.nametowidget(str(root)).getvar(str(d.__dict__.get("x", "")) or "x") if False else None
    find_btn(root, "Medir un juego")._more_click()
def s2():
    t = tops(); R["menu"] = len(t); shot(pre + "_menu")
    lbl(t[-1], "Prender el modo juego").event_generate("<Button-1>")
def s2b(): shot(pre + "_menu_mid")
def s3():
    t = tops(); R["menu2"] = len(t); shot(pre + "_menu2")
    lbl(t[-1], "Medir solo la red").event_generate("<Button-1>")
def s4():
    R["btn"] = bool(find_btn(root, "Terminar medición de red")); shot(pre + "_netrun")
def s5(): find_btn(root, "Terminar medición de red").invoke()
def s6():
    R["card"] = bool(find_btn(root, "Ver informe completo")); shot(pre + "_netres")
for ms, fn in [(3000, s1), (3600, s2), (3680, s2b), (4200, s3), (6500, s4), (7000, s5), (9500, s6), (10000, root.destroy)]: root.after(ms, fn)
root.geometry("%dx900+0+0" % W_)
root.mainloop()
print(R); assert R["menu"] == 1 and R["menu2"] == 1 and R["btn"] and R["card"]
print("OK ui_1390")
