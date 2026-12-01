import importlib.machinery, importlib.util, os, random, tempfile, csv
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
random.seed(7)
# 1) generación de cuadros (columna FrameType): juego real a ~80 FPS + 1 cuadro generado entre cada par
tmp = tempfile.mkdtemp(); p = os.path.join(tmp, "fg.csv"); qpc0 = 1_000_000.0; W0 = 1_800_000_000.0
with open(p, "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["Application", "ProcessID", "PresentMode", "FrameType", "CPUStartQPCTimeInMs", "MsBetweenPresents", "MsCPUBusy", "MsGPUBusy"])
    t = qpc0 + 1000
    while t < qpc0 + 120_000:
        ft = random.gauss(12.5, 0.4)
        w.writerow(["juego.exe", 1, "Hardware: Independent Flip", "Application", "%.4f" % t, "%.4f" % (ft / 2), "5.0", "%.3f" % (ft * 0.95)])
        w.writerow(["juego.exe", 1, "Hardware: Independent Flip", "AMD_AFMF", "%.4f" % (t + ft / 2), "%.4f" % (ft / 2), "NA", "NA"])
        t += ft
fr, pa, g, note = d.parse_presentmon_csv(p, qpc0, W0)
fp = d.analyze_fps(fr, None, 165, g, pa, note)
print("FG: reales %.0f, se ven %.0f, generados %d, gpu %.0f %%" % (fp["avg_fps"], fp["shown_fps"], fp["gen_frames"], fp["share"]["gpu"]))
assert 75 <= fp["avg_fps"] <= 85 and 150 <= fp["shown_fps"] <= 170 and fp["share"]["gpu"] > 90
assert len(fp["spikes"]) == 0, fp["spikes"][:3]
assert any("generación de cuadros" in r for r in d.fps_recommendations(fp))
assert any(f[1] == "Generación de cuadros activa" for f in d.fps_findings(fp))
assert any("Generación de cuadros" in l for l in d.fps_report_lines(fp))
# sin columna FrameType: nada cambia
assert not d._is_generated("Application") and not d._is_generated("") and d._is_generated("AMD_AFMF") and d._is_generated("Intel_XEFG")
# 2) marca de la placa de video
S = lambda *n: {"gpu": [{"Name": x} for x in n]}
assert d.gpu_vendor(S("AMD Radeon RX 9070 XT", "AMD Radeon(TM) Graphics")) == "amd"
assert d.gpu_vendor(S("Intel(R) UHD Graphics 770", "NVIDIA GeForce RTX 4070")) == "nvidia"
assert d.gpu_vendor(S("Intel(R) Arc(TM) B580 Graphics")) == "intel"
assert d.gpu_vendor(S("AMD Radeon(TM) Graphics")) == "amd"       # solo integrada
assert d.gpu_vendor(None) is None
fp2 = d.analyze_fps([(W0 + i * 0.005, 5.0, 2.0, 4.9, "Hardware: Independent Flip", 1, 0, 5.0) for i in range(24000)], None, 165, "x.exe")
r_n = " ".join(d.fps_recommendations(fp2, S("NVIDIA GeForce RTX 4070")))
r_a = " ".join(d.fps_recommendations(fp2, S("AMD Radeon RX 9070 XT")))
r_x = " ".join(d.fps_recommendations(fp2))
print(r_n[:400])
assert "G-SYNC" in r_n and "FreeSync" not in r_n and "FreeSync" in r_a and "VRR" in r_x
# 3) objetivo automático
assert d.resolve_target("144") == 144 and d.resolve_target("Automático") == (d.monitor_refresh_hz() or 60)
assert d.resolve_target(0) == (d.monitor_refresh_hz() or 60) and d.resolve_target("abc") == (d.monitor_refresh_hz() or 60)
assert d.SETTINGS_KEYS["target"] == 0
print("ETAPA7 OK")
