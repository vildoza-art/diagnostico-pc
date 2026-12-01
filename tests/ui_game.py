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
        return True
    def stop(self):
        FakeCap.stopped += 1; self.wall1 = time.time()
        with open(self.csv_path, "w", newline="") as f:
            w = csv.writer(f); w.writerow(["Application","CPUStartQPCTime","MsBetweenPresents","MsCPUBusy","MsGPUBusy"])
            t = self.qpc0_ms + 10
            while t < self.qpc0_ms + (self.wall1 - self.wall0) * 1000 - 10:
                slow = int((t - self.qpc0_ms) / 1000) == 3
                ft = 9.0 if slow else 6.1
                w.writerow(["bf6.exe", "%.3f" % t, "%.3f" % ft, "8.5" if slow else "3", "5" if slow else "6"]); t += ft
    def log_tail(self): return "ok"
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
root = d.build_ui()
errors = []
orig = root.report_callback_exception
root.report_callback_exception = lambda e, v, t: (errors.append((e, v)), orig(e, v, t))
def find(w, text):
    for c in w.winfo_children():
        try:
            if c.cget("text") == text: return c
        except Exception: pass
        r = find(c, text)
        if r: return r
def textw(w=None):
    w = w or root
    for c in w.winfo_children():
        if c.winfo_class() == "Text": return c
        r = textw(c)
        if r: return r
seen = {}
RES = {"ok": False}
root.after(1500, lambda: find(root, "Medir un juego").invoke())
root.after(3000, lambda: seen.update(btn=find(root, "Terminar y ver resultado") is not None, mon=find(root, "Detener monitoreo") is not None))
root.after(9500, lambda: find(root, "Terminar y ver resultado").invoke())
def fin():
    try:
        t = textw().get("1.0", "end")
        print("botón terminar visible:", seen.get("btn"), "| monitoreo automático:", seen.get("mon"), "| capturas detenidas:", FakeCap.stopped)
        a = t.find("FPS (PresentMon)"); print(t[a:a+700] if a >= 0 else "SIN SECCIÓN FPS\n" + t[-1500:])
        print("hallazgo FPS:", [l for l in t.splitlines() if l.startswith(("[INFO] FPS en", "[INFO] Quién limita", "[INFO] Caídas"))])
        print("botón vuelve a 'Sesión de juego (FPS)':", find(root, "Medir un juego") is not None)
        print("errores Tk:", errors)
        RES["warn"] = "indicador fijo está en la misma pantalla" in t
        RES["ok"] = ("No se pudo leer la captura" not in t and "[INFO] FPS en" in t and "3840x2160 (pantalla completa, 60 Hz)" in t and not errors)
        print("medición completa sin errores:", RES["ok"])
    finally:
        root.destroy()
root.after(14000, fin); root.after(40000, root.destroy)
root.mainloop()
assert len(TEMPS) == 2 and FakeCap.metas >= 1, ("temperatura de discos al empezar y terminar", TEMPS, FakeCap.metas)
print("temperatura de discos leída al empezar y al terminar: OK")
import sys as _s
print('HUD ticks:', len(HUDS), HUDS[-1] if HUDS else None)
assert len(HUDS) >= 5
print('píldora visible:', FakeCap.hud_vis)
if FIJO:
    assert len(FakeCap.hud_vis) == 1 and RES.get("warn"), ("fijo: un solo tramo visible y aviso", FakeCap.hud_vis, RES)
else:
    assert FakeCap.hud_vis and FakeCap.hud_vis[0][1] is not None
import glob
for g in glob.glob(os.path.join(tmp,'**','error_log.txt'), recursive=True):
    print('LOG', [l for l in open(g, encoding='utf-8', errors='replace').read().splitlines() if 'ndicador' in l][-3:])
_s.exit(0 if RES['ok'] else 1)
