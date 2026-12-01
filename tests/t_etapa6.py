import importlib.machinery, importlib.util, os, random, tempfile, csv
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
random.seed(3)
assert tuple(map(int, d.VERSION.split("."))) >= tuple(map(int, "1.6".split(".")))
W0 = 1_800_000_000.0
def gen(sec_spec):
    fr, t = [], W0
    for dur, kind in sec_spec:
        end = t + dur
        while t < end:
            if kind == "gpu":      ft = random.gauss(6.0, 0.6); cpu, gpu, mode = ft*0.5, ft*0.95, "Hardware: Independent Flip"
            elif kind == "tope":   ft = random.gauss(6.94, 0.05); cpu, gpu, mode = 6.8, 3.0, "Hardware: Independent Flip"
            elif kind == "fondo":  ft = random.gauss(33.3, 0.3); cpu, gpu, mode = 33.0, 1.0, "Composed: Flip"
            elif kind == "carga":  ft = random.gauss(16.67, 0.1); cpu, gpu, mode = 16.5, 0.5, "Hardware: Independent Flip"
            ft = max(1.0, ft); t += ft / 1000.0
            fr.append((t, ft, cpu, gpu, mode, 0, 1, 10.0))
    return fr
# 1) partida GPU + fondo + carga: lo excluido se detecta y no genera tirones ni caídas
fr = gen([(60, "gpu"), (20, "carga"), (60, "gpu"), (30, "fondo"), (60, "gpu")])
fp = d.analyze_fps(fr, None, 165, "x.exe")
o = fp["out_secs"]; print(o, len(fp["spikes"]), len(fp["events"]), round(fp["avg_fps"]))
assert 18 <= o["carga"] <= 24 and 28 <= o["segundo_plano"] <= 34, o
assert len(fp["spikes"]) == 0 and len(fp["events"]) == 0
assert 155 <= fp["avg_fps"] <= 175
# 2) partida con tope de 144: la causa es 'tope', no CPU
fr = gen([(120, "tope")])
fp = d.analyze_fps(fr, None, 165, "x.exe")
print(fp["share"]); assert fp["share"]["tope"] > 95 and fp["share"]["cpu"] < 2
assert any("tope de FPS" in r for r in d.fps_recommendations(fp))
# 2b) menú con tope de 120 (GPU sin llegar al máximo) se excluye; una caída pareja del CPU de 12 s a 111 FPS NO
def gen2(spec):
    fr, t = [], W0
    for dur, ftv, gr in spec:
        end = t + dur
        while t < end:
            ft = random.gauss(ftv, ftv * 0.08); t += ft / 1000.0
            fr.append((t, ft, ft * 0.97, ft * gr, "Hardware: Independent Flip", 0, 1, 10.0))
    return fr
fp = d.analyze_fps(gen2([(60, 5.0, 0.97), (30, 8.333, 0.6), (60, 5.0, 0.97), (12, 9.0, 0.55), (60, 5.0, 0.97)]), None, 165, "x.exe")
print("menú/caída CPU:", fp["out_secs"], [(round(e["start"] - W0), e["cause"]) for e in fp["events"]])
assert 28 <= fp["out_secs"]["carga"] <= 34, fp["out_secs"]
assert any(e["cause"] == "cpu" and 150 <= e["start"] - W0 <= 156 for e in fp["events"])
# 3) tirón real en medio del juego: se detecta; un tirón al lado de una carga no
fr = gen([(60, "gpu")]); i = len(fr) // 2; f = fr[i]; fr[i] = (f[0], 80.0) + f[2:]
fp = d.analyze_fps(fr, None, 165, "x.exe"); assert len(fp["spikes"]) == 1, fp["spikes"]
# 4) columna CPUStartQPCTimeInMs: hora exacta
tmp = tempfile.mkdtemp(); p = os.path.join(tmp, "c.csv")
qpc0 = 5_000_000.0
with open(p, "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["Application", "ProcessID", "PresentMode", "CPUStartQPCTimeInMs", "MsBetweenPresents", "MsCPUBusy", "MsGPUBusy"])
    t = qpc0 + 2000.0
    for k in range(3000):
        t += 6.0; w.writerow(["juego.exe", 1, "Hardware: Independent Flip", "%.4f" % t, "6.0", "3.0", "5.8"])
fr2, pa, g, note = d.parse_presentmon_csv(p, qpc0, W0)
print(g, len(fr2), round(fr2[0][0] - W0, 3), repr(note))
assert abs((fr2[0][0] - W0) - 2.006) < 0.01 and not note
# 5) comparación con sesión de método viejo avisa
L = d.compare_lines(d.analyze_fps(gen([(60, "gpu")]), None, 165, "x.exe"), {"avg_fps": 100, "_folder": "v"})
assert any("método viejo" in x for x in L)
print("ETAPA6 OK")
