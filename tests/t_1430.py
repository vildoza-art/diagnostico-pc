import importlib.machinery, importlib.util, os, tempfile, time, json
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
pf = tempfile.mkdtemp()
def mk(n, t):
    p = os.path.join(pf, n); open(p, "w").close(); os.utime(p, (t, t))
now = time.time()
mk("BF6.EXE-1A2B3C4D.pf", now - 600); mk("BF6.EXE-99999999.pf", now - 60)       # dos rutas: gana la más nueva
mk("FORTNITECLIENT-WIN64-SHIPPING-0AA1BB22.pf", now - 3600)                    # nombre cortado a 29 letras
mk("CHROME.EXE-11111111.pf", now); mk("nota.txt", now)
r = d.prefetch_last_runs(["bf6.exe", "FortniteClient-Win64-Shipping.exe", "Overwatch.exe"], folder=pf)
assert set(r) == {"bf6.exe", "fortniteclient-win64-shipping.exe"} and abs(r["bf6.exe"] - (now - 60)) < 2, r
assert d.prefetch_last_runs([], folder=pf) == {} and d.prefetch_last_runs(["x.exe"], folder=pf + "_no") == {}
assert abs(d.session_end_ts("/x/20261129_000643_Overwatch.exe", {"duration": 100}) -
           (time.mktime((2026, 11, 29, 0, 6, 43, 0, 0, -1)) + 100)) < 1 and d.session_end_ts("/x/raro", {}) == 0
print("OK t_1430")
