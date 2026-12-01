import importlib.machinery, importlib.util, os, tempfile
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
fp = d.reanalyze_capture("/home/claude/cap12/cuadros_20261124_225947.csv", 165)
assert 165 < fp["avg_fps"] < 175, fp["avg_fps"]
assert fp["out_secs"]["carga"] >= 13 and len(fp["out_ranges"]) == 3
assert max(r[1] for r in fp["per_sec"] if not any(a <= r[0] <= b for a, b, _ in fp["out_ranges"])) < 400
assert sum(1 for e in fp["spike_episodes"] if e["notable"]) == 2
assert not any("Producís más FPS" in r for r in d.fps_recommendations(fp))
assert fp["sysplay"]["ssd_temp_start"] == 39 and fp["sysplay"]["ssd_temp_end"] == 48
print("BF6 1.10.1 OK")
