import importlib.machinery, importlib.util, os, tempfile
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
fp = d.reanalyze_capture("/home/claude/cap13/cuadros_20261124_233641.csv", 165)
assert fp["duration"] < 600, fp["duration"]
assert 165 < fp["avg_fps"] < 180 and fp["out_secs"]["carga"] >= 25
f = {x[1].split(" (")[0]: x for x in d.net_findings(fp)}
assert f["Red de tu casa"][0] == d.OK and "menos de 1 ms" in f["Red de tu casa"][2]
assert f["Internet durante el juego"][0] == d.INFO and "0.2 %" in f["Internet durante el juego"][2]
assert fp["metodo"] == 3
print("BF6 1.11.1 OK")
