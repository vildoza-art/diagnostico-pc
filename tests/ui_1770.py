# 1.77.0: medir de punta a punta: bien, sin permiso, sin juego y cancelando enseguida
import importlib.machinery, importlib.util, os, csv, time, tempfile
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp()
FIJO = bool(os.environ.get("HUD_FIJO"))
if FIJO:
    import json; json.dump({"hud_mode": d.HUD_MODES[1], "hud_corner": "Abajo a la izquierda", "hud_size": "Grande"}, open(os.path.join(tmp, "ajustes.json"), "w"))
class FakeLhm:
    name = "LibreHardwareMonitor"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","R","Temperature","T"): 0.0}
    def close(self): pass
class FakeHw:
    name = "HWiNFO"; error = ""
    def open(self): return True
    def snapshot(self):
        return {("Cpu","CPU [#0]","Temperature","CPU (Tctl/Tdie)"): 66.0, ("Cpu","CPU [#0]","Load","Uso total de CPU"): 75.0,
                ("Cpu","CPU [#0]","Load","Uso máximo de CPU / subproceso"): 90.0, ("Gpu","dGPU [#0]","Load","GPU Utilization"): 95.0}
    def close(self): pass
MODO = {"app": "bf6.exe", "falla": False}
class FakeCap:
    sys_rows = []; game_mem = []; game_paths = {}; vram_total_mb = None
    disk_temp_start = {}; disk_temp_end = {}; metas = 0; hud_vis = []
    def _write_meta(self): FakeCap.metas += 1
    def net_meta(self): return {'gw': '192.168.5.1', 'inet': '1.1.1.1', 'rows': [[self.wall0 + i, 1.0, 13.0] for i in range(int((self.wall1 or time.time()) - self.wall0) + 1)]}
    def sample_system(self): pass
    def sample_display(self): self.disp_n = getattr(self, 'disp_n', 0) + 1
    def display_samples(self): return [(('bf6.exe', 3840, 2160, 3840, 2160, 60), getattr(self, 'disp_n', 0))]
    stopped = 0
    def __init__(self, exe): self.exe = exe; self.error = ""
    def start(self):
        self.qpc0_ms = time.perf_counter() * 1000; self.wall0 = time.time(); self.wall1 = None
        self.out_dir = os.path.join(d.data_dir("sesiones"), time.strftime("%Y%m%d_%H%M%S") + "_captura"); os.makedirs(self.out_dir)
        self.csv_path = os.path.join(self.out_dir, "cuadros.csv"); self.log_path = os.path.join(self.out_dir, "pm.log"); open(self.log_path, "w").write("ok")
        if MODO["falla"]:
            self.error = "PresentMon se cerró al iniciar: error: failed to start trace session: access denied."; return False
        return True
    def stop(self):
        FakeCap.stopped += 1; self.wall1 = time.time()
        with open(self.csv_path, "w", newline="") as f:
            w = csv.writer(f); w.writerow(["Application","CPUStartQPCTime","MsBetweenPresents","MsCPUBusy","MsGPUBusy"])
            t = self.qpc0_ms + 10
            while t < self.qpc0_ms + (self.wall1 - self.wall0) * 1000 - 10:
                slow = int((t - self.qpc0_ms) / 1000) == 3
                ft = 9.0 if slow else 6.1
                w.writerow([MODO["app"], "%.3f" % t, "%.3f" % ft, "8.5" if slow else "3", "5" if slow else "6"]); t += ft
    def log_tail(self): return "ok"
    def lost_events(self): return 0
TEMPS = []
HUDS = []
_LH = d.LiveHud
class _CountHud(_LH):
    def tick(self, *a, **k):
        r = _LH.tick(self, *a, **k); HUDS.append(r); return r
d.LiveHud = _CountHud
d.disk_temps = lambda: (TEMPS.append(1) or {'0': [45, 82]})
d.SensorReader = FakeLhm; d.HwinfoReader = FakeHw; d.PresentMonCapture = FakeCap
d.ensure_presentmon = lambda say, **kw: (say("PresentMon listo (simulado)") or "C:/fake/PresentMon-2.6.0-x64.exe", "")
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.collect_sysinfo = lambda: ({"cpu":[{"Name":"X"}],"ram":[{"DeviceLocator":"A2","Capacity":17179869184,"ConfiguredClockSpeed":6000}]*2,"bios":[],"board":[],"gpu":[]}, "")
d.collect_events = lambda since: ({"whea":[],"kp41":[],"bsod":[],"since":since}, "")
d.APP_DIR = tmp; d.DATA_ROOT = tmp

import traceback
from tkinter import messagebox
PREG = []; messagebox.askyesno = lambda t_, m_, **k: (PREG.append(m_), True)[1]
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def tx(): dk = deck(); return [dk.itemcget(i, "text") for i in dk.find_all() if dk.type(i) == "text" and dk.itemcget(i, "state") != "hidden"]
G = lambda: [c for c in root._deck_cards if c._base_text == d.BTN_GAME][0]
SES = lambda: sorted(os.listdir(os.path.join(tmp, "sesiones"))) if os.path.isdir(os.path.join(tmp, "sesiones")) else []
def paso(f, g, ms):
    def w():
        try: f()
        except Exception: traceback.print_exc(); os._exit(1)
        root.after(ms, g)
    return w
def clic(b): dk = deck(); x, y = int(b[0] + b[2]) // 2, int(b[1] + b[3]) // 2 - int(dk.canvasy(0)); [dk.event_generate(e, x=x, y=y) for e in ("<Motion>", "<ButtonPress-1>", "<ButtonRelease-1>")]; root.update()
def a(): root.geometry("1280x800+0+0"); root._nav("juegos"); root.update(); MODO["falla"] = True; clic(G()._cta_box)
def b():
    t = tx(); assert "✖ No se pudo medir." in t and any("permiso" in x or "antitrampas" in x for x in t) and not any(x.startswith("✓") for x in t), t
    assert SES() == [] and G().cget("text") == d.BTN_GAME, SES(); MODO["falla"] = False; clic(G()._cta_box)
def c():
    t = tx(); assert any(x.startswith("Midiendo el juego, 00:0") for x in t) and "Cancelar" in t, t; clic(G()._opt_box)
def e():
    assert "no se guarda nada" in PREG[0] and SES() == [], (PREG, SES(), tx()); MODO["app"] = "brave.exe"; clic(G()._cta_box)
def f(): clic(G()._cta_box)
def g():
    t = tx(); assert "✖ La medición no sirvió." in t and any("ningún juego abierto" in x and "brave" in x for x in t), t
    assert not any("brave" in x for x in SES()) and not root._S.get("last_html"), SES(); MODO["app"] = "bf6.exe"; clic(G()._cta_box)
def h(): clic(G()._cta_box)
def i():
    s = [x for x in SES() if x.endswith("bf6.exe")]; assert len(s) == 1, SES(); p = os.path.join(tmp, "sesiones", s[0])
    ht = open(os.path.join(p, "informe.html"), encoding="utf-8").read(); assert "Battlefield 6" in ht and 'class="card resumen' in ht and "__" not in ht.split("<script>")[0], "informe"
    assert os.path.isfile(os.path.join(p, "resumen.json")) and G().cget("text") == d.BTN_GAME and root._nav_page() == "informes" and "Leyendo tus informes…" not in tx() and (root._inf["d"] or {}).get("otros") is not None, tx()
    assert not ERR; print("OK ui_1770"); os._exit(0)
root.after(75000, lambda: (print("timeout"), os._exit(1)))
root.after(2500, paso(a, paso(b, paso(c, paso(e, paso(f, paso(g, paso(h, paso(i, lambda: None, 1), 9000), 11000), 5000), 8000), 5000), 5000), 3500)); root.mainloop()
