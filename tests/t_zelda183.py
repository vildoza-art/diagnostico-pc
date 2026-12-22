import importlib.machinery, importlib.util, os, tempfile
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
fp = d.reanalyze_capture("/home/claude/cap10/cuadros_20261124_185537.csv", 0)
eps = fp["spike_episodes"]
print("trabas", len(eps), "se notan", fp["notable_episodes"], "primeros 2", fp["episodes_first2"], "rate", round(fp["spike_rate_after"], 2))
assert len(eps) == 14 and fp["notable_episodes"] <= 5 and fp["spike_rate_after"] < 1.0
recs = d.fps_recommendations(fp)
for r in recs: print("REC", r[:120])
assert not any("seguido" in r for r in recs)
for f in d.fps_findings(fp):
    if f[1].startswith("Tirones"): print("FND", f[2])
prev = {"metodo": 2, "target": 165, "below_target_pct": 100.0, "avg_fps": 109.5, "low1_fps": 73.4, "_folder": "x"}
cl = d.compare_lines(fp, prev); print("\n".join(cl))
assert any("no se compara: el objetivo cambió (165 → 60" in l for l in cl)
h = d.build_html_report(fp, "v", d.fps_findings(fp), {}, prev, recs)
assert "La sesión anterior usó otro objetivo (165 FPS)" in h and "Tirones que se notan" in h
open("/tmp/z183.html", "w", encoding="utf-8").write(h)
print("\n".join(l for l in d.fps_report_lines(fp) if "Tirones" in l or "| peor" in l))
print("ZELDA 1.8.3 OK")
