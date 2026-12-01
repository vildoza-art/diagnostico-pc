import importlib.machinery, importlib.util, os, csv, tempfile, time, json, random, sys
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
random.seed(5); tmp = sys.argv[1]; os.makedirs(tmp, exist_ok=True)
d.APP_DIR = tmp; d.DATA_ROOT = tmp
COLS = ["Application","ProcessID","SwapChainAddress","PresentRuntime","SyncInterval","PresentFlags","AllowsTearing","PresentMode",
        "TimeInSeconds","MsBetweenPresents","MsCPUBusy","MsGPUBusy","DisplayLatency"]
def capture(path, seconds, slow_spots, base_ft=5.6):
    t = 0.2
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(COLS)
        while t < seconds:
            slow = any(a <= t < b for a, b in slow_spots)
            ft = (8.6 if slow else base_ft) + random.uniform(-0.3, 0.3)
            cb, gb = (8.2, 5.5) if slow else (4.2, 5.4)
            if random.random() < 0.0004: ft, cb = 60.0, 58.0
            w.writerow(["bf6.exe","1","0x1","DXGI","0","0","1","Hardware: Independent Flip","%.6f" % t,"%.4f" % ft,"%.3f" % cb,"%.3f" % gb,"%.2f" % (ft*1.8)])
            t += ft / 1000.0
wall_prev = time.time() - 7200
# sesión anterior (para la comparación)
p0 = os.path.join(tmp, "prev.csv"); capture(p0, 300, [(60, 70), (200, 215)], base_ft=5.9)
fr, pa, g, n = d.parse_presentmon_csv(p0, None, wall_prev, wall_prev + 305)
fp0 = d.analyze_fps(fr, [], 165, g, pa, n)
sd0 = d.make_session_dir(g, wall_prev); d.save_session(sd0, fp0)
# sesión actual con sensores
wall0 = time.time() - 900
p1 = os.path.join(tmp, "cuadros_x.csv"); capture(p1, 600, [(50, 53), (120, 131), (300, 305), (480, 488)])
fr, pa, g, n = d.parse_presentmon_csv(p1, None, wall0, wall0 + 605)
series = []
for s_ in range(0, 606):
    slow = any(a <= s_ < b for a, b in [(50, 53), (120, 131), (300, 305), (480, 488)])
    series.append((float(s_), {"_wall": wall0 + s_, "cpu_max": (97 if slow else 86) + random.uniform(-3, 3),
                               "gpu_load": (80 if slow else 96) + random.uniform(-3, 3), "cpu_temp": 68 + random.uniform(-2, 2), "gpu_temp": 56}))
fp = d.analyze_fps(fr, series, 165, g, pa, n)
sd = d.make_session_dir(g, wall0)
prev = d.previous_session(g, sd); assert prev and prev["game"] == "bf6.exe", prev
d.save_session(sd, fp, (p1,))
assert os.path.exists(os.path.join(sd, "cuadros_x.csv")) and os.path.exists(os.path.join(sd, "resumen.json"))
ctx = {"admin": True, "sensors_ok": True, "window_desc": "desde la marca", "ram_test_marked": True, "source": "HWiNFO", "fps": fp, "prev_session": prev}
sysinfo = {"cpu": [{"Name": "AMD Ryzen 5 9600X 6-Core Processor"}], "gpu": [{"Name": "AMD Radeon RX 9070 XT"}], "ram": [{"ConfiguredClockSpeed": 6000, "Capacity": 17179869184}] * 2}
ev = {"whea": [], "bsod": [], "kp41": []}
txt, verdict = d.build_report(sysinfo, ev, None, ctx)
verdict2, F = d.analyze(sysinfo, ev, None, ctx)
recs = d.fps_recommendations(fp)
html = d.build_html_report(fp, verdict2, F, sysinfo, prev, recs)
hp = os.path.join(sd, "informe.html"); open(hp, "w", encoding="utf-8").write(html)
a = txt.index("FPS (PresentMon)"); print(txt[a:a+2600])
print("HTML:", hp, len(html), "bytes")
# reanálisis desde la carpeta de la sesión (usa serie.csv local si está)
d.write_series_csv  # existe
print("última captura:", os.path.relpath(d.find_last_capture(), tmp))
print("TODO OK")
