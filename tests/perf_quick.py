# Abre el programa con sensores simulados y lo deja quieto (para medir el consumo en reposo).
import importlib.machinery, importlib.util, os, sys, tempfile, time
src = sys.argv[1]
os.environ["DIAGPC_DATA_ROOT"] = tempfile.mkdtemp()
loader = importlib.machinery.SourceFileLoader("diag", src)
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
OPENS = {"lhm": 0}
class FakeLhm:
    name = "LibreHardwareMonitor"; error = ""
    def open(self): OPENS["lhm"] += 1; return True
    def snapshot(self): return {("Cpu","R","Temperature","T"): 0.0}
    def close(self): pass
class FakeHw:
    name = "HWiNFO"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","CPU [#0]","Temperature","CPU (Tctl/Tdie)"): 66.0}
    def close(self): pass
d.SensorReader = FakeLhm; d.HwinfoReader = FakeHw
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
root = d.build_ui()
M = {}
def rss_mb():
    for line in open("/proc/self/status"):
        if line.startswith("VmRSS"): return int(line.split()[1]) / 1024.0
def start():
    M["c0"], M["w0"] = time.process_time(), time.time()
def stop():
    c, w = time.process_time() - M["c0"], time.time() - M["w0"]
    open(sys.argv[2], "w").write("CPU en reposo: %.3f %% de un núcleo (%.2f s de CPU en %.0f s) | memoria: %.1f MB | sensores LibreHardwareMonitor abiertos al iniciar: %d\n"
                                 % (100.0 * c / w, c, w, rss_mb(), OPENS["lhm"]))
    root.destroy()
root.after(6000, start)
root.after(12000, stop)
root.mainloop()
