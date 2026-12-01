import importlib.machinery, importlib.util, sys, datetime
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
sys.excepthook = sys.__excepthook__
assert d.driver_friendly("AMD Radeon RX 9070 XT", "32.0.32029.2010", "26.11.2") == "Adrenalin 26.11.2"
assert d.driver_friendly("NVIDIA GeForce RTX 4070", "32.0.15.6636") == "566.36"
assert d.driver_friendly("NVIDIA GeForce RTX 3060", "31.0.15.3623") == "536.23"
assert d.driver_friendly("Intel(R) Arc(TM) A770", "32.0.101.6078") == "32.0.101.6078"
assert d.driver_friendly("AMD Radeon RX 9070 XT", "32.0.32029.2010", "") == "32.0.32029.2010"
today = datetime.date(2026, 11, 29)
amd = [{"name": "AMD Radeon RX 9070 XT", "date": datetime.date(2026, 2, 10), "version": "32.0.32029.2010", "sw": "26.11.2"}]
assert d.gpu_driver_check(amd, today) is None                 # fecha vieja en el registro, pero Adrenalin es de 11/2026
amd_old = [dict(amd[0], sw="26.2.1")]
r = d.gpu_driver_check(amd_old, today)
assert r and r["kind"] == "old" and r["date"].month == 2
print("OK t_1481")
