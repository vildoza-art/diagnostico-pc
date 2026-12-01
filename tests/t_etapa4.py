import importlib.machinery, importlib.util, os, tempfile
os.environ["DIAGPC_DATA_ROOT"] = tempfile.mkdtemp()
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
V = lambda o, v: {"opened": o, "valid": v, "n_cpu": 3}
cases = [("Automática", V(1,1), V(1,1), "hwinfo", True), ("Automática", V(1,1), V(1,0), "lhm", True),
         ("Automática", V(0,0), V(1,1), "hwinfo", True), ("Automática", V(1,0), V(1,0), "hwinfo", False),
         ("Automática", V(1,0), V(0,0), "lhm", False), ("Automática", V(0,0), V(0,0), None, False),
         ("HWiNFO", V(1,1), V(0,0), None, False), ("LibreHardwareMonitor", V(1,1), V(1,1), "lhm", True)]
for pref, l, h, ek, ev in cases:
    k, v, m = d.choose_source(pref, l, h); assert (k, v) == (ek, ev), (pref, l, h, k, v)
print("elección automática: HWiNFO primero, LibreHardwareMonitor solo si HWiNFO no sirve: OK (%d casos)" % len(cases))
print("TODO OK")
