import importlib.machinery, importlib.util, os, random, tempfile
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
import sys; sys.excepthook = sys.__excepthook__
random.seed(5)
W0 = 1_800_000_000.0
fr, t, nxt_s, nxt_h = [], W0, 0.0, 0.0
while t < W0 + 600:
    r = t - W0
    ft = max(1.0, random.gauss(6.0, 0.4))
    if r in (50,) or (49.99 < r < 50.01) or (99.99 < r < 100.01):
        ft = 90.0
    if 200 <= r <= 320:
        if r >= nxt_h:
            ft, nxt_h, nxt_s = 120.0, r + 5.0, r + 0.4
        elif r >= nxt_s:
            ft, nxt_s = 25.0, r + 0.4
    t += ft / 1000.0
    fr.append((t, ft, ft * 0.9, 2.0, "Hardware: Independent Flip", 0, 1, 10.0))
# tirones sueltos explícitos
fp = d.analyze_fps(fr, None, 165, "x.exe")
tr = fp["spike_tramos"]
assert len(tr) == 1, tr
t0 = tr[0]
assert 195 <= t0["start"] - W0 <= 205 and 310 <= t0["end"] - W0 <= 325, t0
assert t0["notable_n"] >= 20 and t0["frames"] > 10000, t0
eps = fp["spike_episodes"]
assert not any(e["end"] - e["start"] >= 60 for e in eps)
assert sum(1 for e in eps if e.get("in_tramo") and e["notable"]) >= 20
assert fp["notable_episodes"] >= 20
txt = d.tramo_txt(t0); print(txt)
assert "1 de cada" in txt and "tirones que se notan" in txt
F = d.fps_findings(fp) if hasattr(d, "fps_findings") else []
print([f[1] for f in F])
assert any(f[1] == "Tramo inestable" for f in F)
# sin tramo: nada cambia
fr2 = [x for x in fr if not (W0 + 195 < x[0] < W0 + 330)]
fp2 = d.analyze_fps(fr2, None, 165, "x.exe")
assert fp2["spike_tramos"] == [] and not any(f[1] == "Tramo inestable" for f in d.fps_findings(fp2))
print("OK t_1500")
