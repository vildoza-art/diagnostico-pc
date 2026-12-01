import importlib.machinery, importlib.util, os, tempfile
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
import sys; sys.excepthook = sys.__excepthook__
class NS:
    gw = "192.168.5.1"
    def ping(self, ip, t): return 12.0 if ip != self.gw else 0.0
    def stop(self): pass
d.NetSampler = NS
def fake_load(kind, stop, box, cap):
    if kind == "down":
        box["err"] = "HTTP Error 429: Too Many Requests"; stop.wait(5); return
    while not stop.is_set():
        box["bytes"] += 1024 * 1024; stop.wait(0.05)
d._net_load = fake_load
d.time.sleep = lambda x: None
r = d.net_quick_test(phase_s=0.3)
assert "down" in r["noload"] and "up" not in r["noload"], r.get("noload")
assert r["phases"]["down"]["med"] is None and "down" not in r["mbps"]
t, tip = d.net_summary(r)
print(t, "|", tip)
assert "descargando: no se pudo medir" in t and "demasiadas pruebas" in t and "subiendo a" in t
assert "no se pudo hacer" in tip
print("OK t_1540")
