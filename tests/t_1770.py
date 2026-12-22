# 1.77.0: medir un juego: solo juegos, causa "los dos", cambios de escena, resumen claro e informe
import os, csv, json, tempfile, random, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
random.seed(3); T = tempfile.mkdtemp(); W0 = 1796870000.0
def cap(apps, seg=120, lento=(), hueco=None):
    p = os.path.join(T, "c%d.csv" % random.randrange(10 ** 9))
    with open(p, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["Application", "CPUStartQPCTime", "MsBetweenPresents", "MsCPUBusy", "MsGPUBusy"])
        for app, n in apps:
            t = 0.0
            while t < seg * n:
                k = next((x for x in lento if x[0] <= t < x[1]), None)
                ft, cb, gb = (6.2 + random.uniform(-.3, .3), 4.0, 5.9) if not k else (8.2 + random.uniform(-.9, .9) + (0.9 if int(t) % 3 else -0.4),) + ((7.6, 5.0) if random.random() < k[2] else (5.0, 8.2))
                if not (hueco and hueco[0] <= t < hueco[1]): w.writerow([app, "%.3f" % (1000 + t * 1000), "%.3f" % ft, cb, gb])
                t += ft / 1000
    return p
def leer(p, **k): return d.parse_presentmon_csv(p, 1000.0, W0, W0 + 200, **k)
fr, pa, g, n = leer(cap([("brave.exe", 0.3), ("claude.exe", 0.1)])); assert fr == [] and g is None and "ningún juego" in n and "brave" in n, n
fr, pa, g, n = leer(cap([("brave.exe", 1), ("RDR2.exe", 0.2)])); assert g == "RDR2.exe"                       # aunque el navegador dibuje más
assert leer(cap([("brave.exe", 1), ("RDR2.exe", 0.2)]), game="rdr2.exe")[2] == "RDR2.exe"
def ana(p, gpu=95): fr, pa, g, n = leer(p); return d.analyze_fps(fr, [(W0 + i, {"_wall": W0 + i, "gpu_load": gpu, "cpu_max": 90, "cpu_temp": 70}) for i in range(130)], 160, g, pa, n)
causa = lambda parte, gpu=95: ana(cap([("bf6.exe", 1)], lento=[(40, 60, parte)]), gpu)["events"][0]["cause"]
assert [causa(0.5), causa(0.95), causa(0.05), causa(0.5, 40)] == ["ambos", "cpu", "gpu", causa(0.5, 40)] and causa(0.6, 40) == "cpu"
fp = ana(cap([("bf6.exe", 1)], lento=[(40, 60, 0.5)], hueco=(80, 90)))
fp["spike_episodes"] = [{"start": W0 + s, "end": W0 + s, "n": 3, "worst": w, "worst_t": W0 + s, "cause": "cpu", "notable": w >= 50, "ctx": c, "ctx_txt": "x", "who": "juego", "who_txt": ""} for s, w, c in ((20, 300, "nada"), (70, 80, "nada"), (100, 90, "disco"))]
fp["notable_episodes"] = 3; fp["matchnet"] = {"peers": [{"rate": 60, "gap_at": [[W0 + 23, 400], [W0 + 101, 300]]}, {"rate": 8, "gap_at": [[W0 + 70, 500]]}]}
assert d.marcar_escenas(fp) == 1 and [e["escena"] for e in fp["spike_episodes"]] == [True, False, False]      # ni el chat de voz ni un tirón de disco cuentan
assert d.marcar_escenas({}) == 0 and d.marcar_escenas(None) == 0
fp["matchnet"] = {}; t, niv, F = d.resumen_claro(fp); tx = " ".join(F); assert "Hubo 1 caída" in tx and "3 tirones que se notan" in tx and "0,30 segundos" in tx and "1 coincide" in tx and "70 °C: está bien" in tx, tx
h = d.build_html_report(fp, "SIN ERRORES", d.fps_findings(fp), {}, None, d.fps_recommendations(fp, {})); assert "Los dos al límite" in h and "Battlefield 6" in h and "None" not in h.split("<script>")[0]
ps = json.loads(h.split("const D=")[1].split(";\nfunction")[0].replace("<\\/", "</"))["ps"]; assert any(r[1] is None for r in ps), "el hueco no se corta"
bueno = ana(cap([("bf6.exe", 1)])); assert d.resumen_claro(bueno)[1] == "ok" and "No hubo tirones que se noten." in d.resumen_claro(bueno)[2]
assert all(k in d.CAUSE_TXT and k in d.CAUSE_SHORT for k in ("ambos", "cpu", "gpu", "tiron"))
print("OK t_1770")
