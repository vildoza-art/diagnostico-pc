import importlib.machinery, importlib.util, os, tempfile, sys
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
st = {("Cpu", "AMD Ryzen 5 9600X", "Temperature", "Core (Tctl/Tdie)"): {"min": 50, "avg": 53, "max": 69, "n": 100},
      ("GpuAmd", "AMD Radeon RX 9070 XT", "Temperature", "GPU Core"): {"min": 33, "avg": 44, "max": 51, "n": 100}}
mon = {"stats": st, "duration": 2914, "series": []}
try:
    _v, F = d.analyze({}, [], mon, {"sensors_ok": False, "admin": True})
except Exception as e:
    import traceback; traceback.print_exc(); sys.exit(1)
t = [f[1] for f in F]
assert "Sin lecturas de sensores del CPU" not in t, t
print("1.13.2 sensores LHM OK")
