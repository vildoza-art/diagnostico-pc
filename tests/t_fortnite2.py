import importlib.machinery, importlib.util, os, sys, time
os.environ.setdefault("DIAGPC_DATA_ROOT", "/tmp/diagpc_fn")
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
CSV = "/mnt/user-data/uploads/cuadros_20261123_225755.csv"
qpc0, wall0 = 13843974.9588, 1795485475.060555
t = time.time()
fr, per_app, game, note = d.parse_presentmon_csv(CSV, qpc0, wall0)
print("parse %.1fs game=%s frames=%d note=%r" % (time.time() - t, game, len(fr), note))
t = time.time()
fp = d.analyze_fps(fr, None, 165, game, per_app, note)
print("analyze %.1fs" % (time.time() - t))
for k in ("avg_fps", "median_fps", "low1_fps", "low01_fps", "below_target_pct", "play_duration", "duration", "out_secs",
          "spikes_first2", "spike_rate_after", "share", "metodo"):
    print(k, fp.get(k))
print("spikes", len(fp["spikes"]), "events", len(fp["events"]), [(e["cause"]) for e in fp["events"]])
print(d.out_summary(fp))
for r in d.fps_recommendations(fp): print("REC", r)
for x in d.fps_findings(fp): print("FND", x[1], "|", x[2])
ev = fp["events"]
assert not any(e["cause"] == "cpu" and "23:04:50" <= d._hms(e["start"]) <= "23:05:40" for e in ev), [(d._hms(e["start"]), e["cause"]) for e in ev]
assert min(e["min_fps"] for e in ev) >= 100, min(e["min_fps"] for e in ev)
assert 183 <= fp["avg_fps"] <= 192 and 112 <= fp["low1_fps"] <= 122, (fp["avg_fps"], fp["low1_fps"])
assert fp["share"]["gpu"] > 85
html = d.build_html_report(fp, "ok", d.fps_findings(fp), {}, {"avg_fps": 150, "metodo": None, "_folder": "x"}, d.fps_recommendations(fp))
open("/tmp/diagpc_fn2_report.html", "w", encoding="utf-8").write(html)
print("\n".join(d.compare_lines(fp, {"avg_fps": 150, "low1_fps": 80, "_folder": "vieja"})))
print("\n".join(d.fps_report_lines(fp)[:14]))
print("FORTNITE OK")
if os.environ.get("FN_DEBUG"):
    import statistics
    by = {}
    for f in fr: by.setdefault(int(f[0]), []).append(f)
    for k in sorted(by)[:75]:
        xs = by[k]; fts = [x[1] for x in xs]; m = statistics.median(fts); mean = sum(fts)/len(fts)
        g = [x[3] for x in xs if x[3] is not None]
        print(d._hms(k), len(xs), round(m, 2), round(statistics.pstdev(fts)/mean, 3), round(statistics.median(g)/m, 2) if g else None,
              round(statistics.median([x[2] for x in xs if x[2] is not None])/m, 2), xs[0][4][:12])
