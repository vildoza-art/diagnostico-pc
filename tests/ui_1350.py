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
d.clean_scan = lambda tg, adm, cancel=None, on_progress=None, now=None: {t["key"]: {"bytes": 10, "files": 1, "blocked": None} for t in tg}
d.clean_run = lambda tg, keys, sc, cancel=None, on_progress=None, now=None: (__import__('time').sleep(0.4), {"freed": int(3.4 * 2**30), "skipped": 0, "per": {}})[1]
QK = {}
def fake_refresh(keys, pids, adm, game, cancel=None, on_step=None):
    import time as tt
    QK["keys"] = list(keys)
    for i, k in enumerate(keys):
        on_step and on_step(i, len(keys), k, "run", ""); tt.sleep(0.2); on_step and on_step(i + 1, len(keys), k, "ok", "")
    return {k: ("ok", "") for k in keys}
d.refresh_run = fake_refresh
GMC = []
d.game_mode_on = lambda trim=True: (GMC.append(("on", trim)), {"on": True, "services": ["wuauserv", "DoSvc", "WSearch"], "power": None, "freed_mb": 2600})[1]
d.game_mode_off = lambda st=None: GMC.append(("off",))
d.game_settings_check = lambda: [("gamemode", "Modo Juego de Windows", True, "Le da prioridad al juego."), ("bgrec", "Grabación en segundo plano apagada", False, "Graba todo el tiempo."), ("winopt", "Optimizaciones para juegos en ventana", False, "Menos latencia.")]
R = {}
import tkinter as _tk
def panelwin():
    for t in root.winfo_children():
        if isinstance(t, _tk.Toplevel) and t.overrideredirect(): return t
def lbl(w, starts):
    for c in w.winfo_children():
        try:
            if str(c.cget("text")).startswith(starts): return c
        except Exception: pass
        r = lbl(c, starts)
        if r: return r
def s1(): root._fly_open()
def s2(): lbl(panelwin(), "Modo juego").event_generate("<Button-1>")
def s3():
    p = panelwin(); R["pill"] = bool(lbl(p, "Activado")); w = lbl(p, "Pausado"); R["sub"] = w.cget("text") if w else None
    shot(pre + "_gm_on")
def s4(): lbl(panelwin(), "Modo juego").event_generate("<Button-1>")
def s5():
    p = panelwin(); R["apagado"] = not lbl(p, "Activado")
    find_btn(root, "Opciones avanzadas").invoke()
def s6(): shot(pre + "_gm_adv")
for ms, fn in [(1500, s1), (2400, s2), (3400, s3), (3800, s4), (4800, s5), (6000, s6), (6600, root.destroy)]: root.after(ms, fn)
root.geometry("%dx720+0+0" % W_)
root.mainloop()
print(R, GMC); assert R["pill"] and "Windows Update" in R["sub"] and R["apagado"] and GMC == [("on", True), ("off",)]
print("OK ui_1350")
