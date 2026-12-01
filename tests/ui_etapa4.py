import importlib.machinery, importlib.util, os, csv, time, tempfile, sys
HW_OK = sys.argv[1] == "hwinfo"
os.environ["DIAGPC_DATA_ROOT"] = tempfile.mkdtemp()
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
C = {"lhm_open": 0, "lhm_close": 0, "deps": 0}
class FakeLhm:
    name = "LibreHardwareMonitor"; error = ""
    def open(self): C["lhm_open"] += 1; return True
    def snapshot(self): return {("Cpu","R","Temperature","Core (Tctl/Tdie)"): 64.0}
    def close(self): C["lhm_close"] += 1
class FakeHw:
    name = "HWiNFO"; error = ""
    def open(self): return HW_OK
    def snapshot(self): return {("Cpu","CPU [#0]","Temperature","CPU (Tctl/Tdie)"): 66.0} if HW_OK else {}
    def close(self): pass
class FakeCap:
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
d.SensorReader = FakeLhm; d.HwinfoReader = FakeHw; d.PresentMonCapture = FakeCap
d.ensure_presentmon = lambda say, **kw: ("C:/fake/PresentMon-2.6.0-x64.exe", "")
def deps(say): C["deps"] += 1; return {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.ensure_dependencies = deps
d.check_pawnio = lambda: None
d.collect_sysinfo = lambda: ({"cpu":[{"Name":"X"}],"ram":[{"DeviceLocator":"A2","Capacity":17179869184,"ConfiguredClockSpeed":6000}]*2,"bios":[],"board":[],"gpu":[]}, "")
d.collect_events = lambda since: ({"whea":[],"kp41":[],"bsod":[],"since":since}, "")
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
def status():
    for c in root.winfo_children():
        try:
            if "Sensores:" in root.getvar(str(c.cget("textvariable"))): return root.getvar(str(c.cget("textvariable"))).split("|")[0].strip()
        except Exception: pass
OUT = []
def note(tag): OUT.append("%-34s | %-38s | LHM abierto %d veces, cerrado %d | instalación consultada %d | revisión de ventana: %s" % (
    tag, status(), C["lhm_open"], C["lhm_close"], C["deps"], "activa" if find_poll() else "detenida"))
def find_poll():
    # la revisión está activa si hay un 'after' programado del poll
    return any("poll" in str(root.tk.call("after", "info", i)) for i in root.tk.call("after", "info"))
def click(t):
    b = find(root, t)
    if b: b.invoke()
    else: OUT.append("!! no encontré " + t)
steps = [(2500, lambda: note("al iniciar")),
         (2600, lambda: click("Medir un juego")), (4500, lambda: note("midiendo un juego")),
         (5000, lambda: click("Terminar y ver resultado")), (9000, lambda: note("después de medir")),
         (9200, lambda: click("Opciones avanzadas")), (9400, lambda: click("Solo sensores (sin FPS)")),
         (11500, lambda: note("registrando solo sensores")), (11600, lambda: click("Detener monitoreo")),
         (13500, lambda: note("después de registrar")),
         (13600, lambda: click("Volcar sensores")), (15500, lambda: note("después del volcado"))]
for ms, fn in steps: root.after(ms, fn)
def fin():
    print("\n".join(OUT)); print("errores Tk:", errs); root.destroy()
root.after(16500, fin); root.after(40000, root.destroy)
root.mainloop()
