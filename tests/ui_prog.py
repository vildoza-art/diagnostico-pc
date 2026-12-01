import importlib.machinery, importlib.util, os, csv, time, tempfile, sys, json
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
SHOTS = sys.argv[1] if len(sys.argv) > 1 else None
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
class FakeLhm:
    name = "LibreHardwareMonitor"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","R","Temperature","T"): 0.0}
    def close(self): pass
class FakeHw:
    name = "HWiNFO"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","CPU [#0]","Temperature","CPU (Tctl/Tdie)"): 66.0, ("Cpu","CPU [#0]","Power","CPU Package Power"): 95.0}
    def close(self): pass
class FakeCap:
    sys_rows = []; game_mem = []; game_paths = {}; vram_total_mb = None
    def sample_system(self): pass
    def sample_display(self): self.disp_n = getattr(self, 'disp_n', 0) + 1
    def display_samples(self): return [(('juego.exe', 3840, 2160, 3840, 2160, 165), getattr(self, 'disp_n', 0))]
    def __init__(self, exe): self.exe = exe; self.error = ""
    def start(self):
        self.qpc0_ms = time.perf_counter() * 1000; self.wall0 = time.time(); self.wall1 = None
        self.out_dir = os.path.join(d.data_dir("sesiones"), time.strftime("%Y%m%d_%H%M%S") + "_captura"); os.makedirs(self.out_dir, exist_ok=True)
        self.csv_path = os.path.join(self.out_dir, "cuadros.csv"); self.log_path = os.path.join(self.out_dir, "pm.log"); open(self.log_path, "w").write("ok")
        return True
    def stop(self):
        self.wall1 = time.time()
        with open(self.csv_path, "w", newline="") as f:
            w = csv.writer(f); w.writerow(["Application","CPUStartQPCTime","MsBetweenPresents","MsCPUBusy","MsGPUBusy"])
            t = self.qpc0_ms + 10
            while t < self.qpc0_ms + (self.wall1 - self.wall0) * 1000 - 10:
                w.writerow(["bf6.exe", "%.3f" % t, "6.1", "3", "6"]); t += 6.1
    def log_tail(self): return "ok"
DL = {"n": 0}
def fake_ensure(say, progress=None, cancel=None):
    DL["n"] += 1
    if DL["n"] in (1, 2):                       # 1ª: descarga completa; 2ª: se cancela a mitad
        total = 7_340_032
        for i in range(1, 31):
            if cancel is not None and cancel.is_set(): raise d.Cancelled()
            time.sleep(0.1); progress(total * i // 30, total)
    return "C:/fake/PresentMon-2.6.0-x64.exe", ""
d.SensorReader = FakeLhm; d.HwinfoReader = FakeHw; d.PresentMonCapture = FakeCap; d.ensure_presentmon = fake_ensure
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.collect_sysinfo = lambda: (time.sleep(0.8) or {"cpu":[{"Name":"X"}],"ram":[{"DeviceLocator":"A2","Capacity":17179869184,"ConfiguredClockSpeed":6000}]*2,"bios":[],"board":[],"gpu":[]}, "")
d.collect_events = lambda since: ({"whea":[],"kp41":[],"bsod":[],"since":since}, "")
d.RAMTEST_MIN_MINUTES = 1; d.RAMTEST_TIME_SCALE = 6.0 / 1800; d.available_ram_mb = lambda: 400
import tkinter.messagebox as mb; mb.askyesno = lambda *a, **k: True
root = d.build_ui(); errs = []
orig = root.report_callback_exception
root.report_callback_exception = lambda e, v, t: (errs.append(repr(v)), orig(e, v, t))
def find(w, text):
    for c in w.winfo_children():
        try:
            if c.cget("text") == text: return c
        except Exception: pass
        r = find(c, text)
        if r: return r
def widgets(cls, w=None, acc=None):
    acc = [] if acc is None else acc; w = w or root
    for c in w.winfo_children():
        if c.winfo_class() == cls: acc.append(c)
        widgets(cls, c, acc)
    return acc
pbar = widgets("TProgressbar")[0]; cancel_btn = find(root, "Cancelar")
log = []
def sample():
    title = root.getvar(str([l for l in widgets("TLabel") if "Desc" not in str(l.cget("style")) and l.cget("textvariable") and l.winfo_ismapped()][-1].cget("textvariable"))) if False else None
    vis = pbar.winfo_ismapped()
    tv = [l for l in widgets("TLabel") if l.winfo_ismapped() and str(l.cget("font")).find("bold") >= 0]
    t = tv[-1].cget("text") if tv else ""
    try: t = root.getvar(str(tv[-1].cget("textvariable"))) if tv and str(tv[-1].cget("textvariable")) else t
    except Exception: pass
    det_l = [l for l in widgets("TLabel") if l.winfo_ismapped() and str(l.cget("style")) == "Desc.TLabel" and str(l.cget("textvariable"))]
    detail = root.getvar(str(det_l[-1].cget("textvariable"))) if det_l else ""
    log.append((round(time.time() - T0, 1), t, str(pbar.cget("mode")), round(float(pbar.cget("value")), 1), cancel_btn.winfo_ismapped(), detail, vis))
    root.after(150, sample)
def click(text):
    b = find(root, text)
    if b is None: log.append((round(time.time() - T0, 1), "!!! no encontré el botón " + text, "", 0, False, "", False)); return
    b.invoke()
def shot(name):
    if SHOTS:
        import subprocess; root.update(); subprocess.run(["import", "-window", "root", os.path.join(SHOTS, name + ".png")])
T0 = time.time()
steps = [(1600, lambda: click("Medir un juego")), (3000, lambda: shot("descarga")),
         (8000, lambda: shot("midiendo")), (8300, lambda: click("Terminar y ver resultado")),
         (12000, lambda: click("Test de memoria RAM")), (15000, lambda: shot("ram")),
         (21000, lambda: click("Chequeo de la PC")),
         (24000, lambda: click("Medir un juego")), (25200, lambda: cancel_btn.invoke()),
         (27000, lambda: click("Medir un juego")), (30000, lambda: cancel_btn.invoke()),
         (33000, lambda: click("Test de memoria RAM")), (35500, lambda: cancel_btn.invoke()),
         (41000, lambda: shot("final"))]
for ms, fn in steps: root.after(ms, fn)
root.after(200, sample)
def fin():
    try:
        out = []
        last = None
        for r in log:
            key = (r[1], r[2], r[4])
            if key != last or r[2] == "determinate":
                out.append(r); last = key
        json.dump(out, open("/home/claude/work/tests/prog_log.json", "w"), ensure_ascii=False)
        print("muestras:", len(log), "| errores Tk:", errs)
    finally:
        root.destroy()
root.after(42500, fin); root.after(60000, root.destroy)
root.mainloop()
