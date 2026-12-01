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
def warp(w, fx, fy):
    root.event_generate("<Motion>", warp=True, x=w.winfo_rootx() - root.winfo_rootx() + int(w.winfo_width() * fx),
                        y=w.winfo_rooty() - root.winfo_rooty() + int(w.winfo_height() * fy))
def s1():
    g = find_btn(root, "Medir un juego"); R["g"] = g
    warp(g._t, 0.3, 0.5)
def s2():
    g = R["g"]; R["main_t"] = g._t.cget("bg"); R["main_m"] = g._more_lbl.cget("bg"); shot(pre + "_hmain")
    warp(g._more_lbl, 0.5, 0.5)
def s3():
    g = R["g"]; R["more_t"] = g._t.cget("bg"); R["more_m"] = g._more_lbl.cget("bg"); shot(pre + "_hmore")
    warp(find_btn(root, "PC Manager")._t, 0.5, 0.5)
def s4():
    g = R["g"]; R["out_t"] = g._t.cget("bg"); R["out_m"] = g._more_lbl.cget("bg")
for ms, fn in [(3000, s1), (3600, s2), (3800, s3) if False else (4200, s3), (4900, s4), (5200, root.destroy)]: root.after(ms, fn)
root.geometry("%dx800+0+0" % W_)
root.mainloop()
del R["g"]; print(R)
assert R["main_t"] != R["main_m"] and R["more_t"] != R["more_m"] and R["out_t"] == R["out_m"], R
print("OK ui_1401")
