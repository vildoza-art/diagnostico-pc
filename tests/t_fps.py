import re
import importlib.machinery, importlib.util, sys, os, time, json, random, hashlib, tempfile, csv
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
random.seed(1)
tmp = tempfile.mkdtemp()

# --- 1) CSV sintético con el formato de columnas documentado de PresentMon 2.x
wall0 = 1_800_000_000.0     # hora real ficticia de inicio
qpc0 = 5_000_000.0          # contador en ms al inicio
cols = ["Application","ProcessID","SwapChainAddress","PresentRuntime","SyncInterval","PresentFlags","AllowsTearing","PresentMode",
        "CPUStartQPCTime","MsBetweenPresents","MsCPUBusy","MsCPUWait","MsGPULatency","MsGPUTime","MsGPUBusy","MsGPUWait","DisplayLatency","DisplayedTime"]
rows = []
t = qpc0 + 500
# 120 s de juego: normal GPU-bound ~160 fps; caída CPU en s 40-44 (~110 fps); caída GPU en s 80-83 (~120 fps); 3 tirones
while t < qpc0 + 120_500:
    s = (t - qpc0) / 1000.0
    if 40 <= s < 45:
        ft = 9.0; cb = 8.6; gb = 5.0            # límite CPU
    elif 80 <= s < 84:
        ft = 8.3; cb = 4.0; gb = 8.1            # límite GPU fuerte
    else:
        ft = 6.25; cb = 3.5; gb = 6.0           # normal, GPU casi al límite
    ft += random.uniform(-0.1, 0.1)
    rows.append(["bf6.exe","1234","0x1","DXGI","0","0","1","Hardware: Independent Flip", "%.4f" % t, "%.4f" % ft, "%.3f" % cb, "%.3f" % (ft-cb), "1.0", "%.3f" % gb, "%.3f" % gb, "NA", "12.0", "%.3f" % ft])
    t += ft
for k in (20_000, 60_000, 100_000):      # tirones
    rows.append(["bf6.exe","1234","0x1","DXGI","0","0","1","x", "%.4f" % (qpc0 + k + 0.5), "48.0", "45.0", "3.0", "1", "6", "6", "NA", "12", "48"])
for i in range(300):                      # otra app (navegador) que no es el juego
    rows.append(["msedge.exe","99","0x2","DXGI","1","0","0","Composed: Flip", "%.4f" % (qpc0 + 600 + i * 16.6), "16.6", "1", "15", "1", "1", "1", "NA", "16", "16.6"])
rows.sort(key=lambda r: float(r[8]))
p = os.path.join(tmp, "cuadros.csv")
with open(p, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(cols); w.writerows(rows)

frames, per_app, game, note = d.parse_presentmon_csv(p, qpc0, wall0, wall0 + 125)
print("juego detectado:", game, "| cuadros:", len(frames), "| apps:", per_app, "| nota:", repr(note))
assert game == "bf6.exe" and per_app["msedge.exe"] == 300 and note == ""
assert abs(frames[0][0] - (wall0 + 0.5)) < 0.01

# series de sensores por segundo con hora real
series = []
for s_ in range(0, 121):
    gl = 97 if not (40 <= s_ < 45) else 70
    cm = 80 if not (40 <= s_ < 45) else 99
    series.append((float(s_), {"_wall": wall0 + s_, "gpu_load": gl, "cpu_max": cm, "cpu_temp": 70.0}))
fp = d.analyze_fps(frames, series, 165, game, per_app, note)
print("prom %.1f | med %.1f | 1%% %.1f | 0.1%% %.1f | bajo objetivo %.0f%% | reparto %s" % (fp["avg_fps"], fp["median_fps"], fp["low1_fps"], fp["low01_fps"], fp["below_target_pct"], {k: round(v) for k, v in fp["share"].items()}))
ev = fp["events"]
for e in ev: print("  caída", round(e["start"]-wall0), "-", round(e["end"]-wall0), "s | mín", e["min_fps"], "| causa", e["cause"], round(e["cause_pct"] or 0), "| gpu", e["gpu_load"], "| cpu", e["cpu_max"])
assert len(ev) == 2
cpu_ev = [e for e in ev if e["cause"] == "cpu"][0]; gpu_ev = [e for e in ev if e["cause"] == "gpu"][0]
assert 39 <= cpu_ev["start"] - wall0 <= 41 and cpu_ev["cpu_max"] >= 95 and cpu_ev["gpu_load"] <= 75
assert 79 <= gpu_ev["start"] - wall0 <= 81
assert len(fp["spikes"]) == 3 and fp["spikes"][0][1] == 48.0
assert fp["share"]["gpu"] > 60

ctx = {"admin": True, "sensors_ok": True, "window_desc": "desde la marca", "ram_test_marked": True, "source": "HWiNFO", "fps": fp}
txt, verdict = d.build_report({"ram": [{"ConfiguredClockSpeed": 6000, "Capacity": 17179869184}]*2}, {"whea": [], "bsod": [], "kp41": []}, None, ctx)
sec = txt[txt.index("FPS (PresentMon)"):txt.index("PENDIENTE")]
print(sec)
assert "Caídas (peores primero" in sec and "causa: CPU" in sec and "causa: GPU al límite" in sec and re.search(r"Tirones: \d+ \(\d+ que se notan, >= 50 ms\) con 3 cuadros lentos", sec) is not None
assert "[INFO] FPS en Battlefield 6" in txt and "[INFO] Quién limita los cuadros" in txt and "[INFO] Caídas de FPS — 2 caída(s)" in txt
print("veredicto:", verdict)

# --- 2) casos límite
fp2 = d.analyze_fps(frames[:20], [], 165, "x"); assert "Muy pocos" in fp2["error"]
txt2, _ = d.build_report({"ram": []}, {"whea": [], "bsod": [], "kp41": []}, None, dict(ctx, fps=fp2)); assert "[AVISO] Medición de FPS" in txt2
# CSV sin columna de GPU y con tiempo relativo
p3 = os.path.join(tmp, "v1.csv")
with open(p3, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["Application","ProcessID","TimeInSeconds","MsBetweenPresents"])
    for i in range(3000): w.writerow(["game.exe", "1", "%.4f" % (i*0.006), "6.0"])
fr3, pa3, g3, n3 = d.parse_presentmon_csv(p3, qpc0, wall0, wall0+30)
fp3 = d.analyze_fps(fr3, [], 165, g3, pa3, n3)
assert not fp3["gpu_data"] and "share" not in fp3 and round(fp3["avg_fps"]) == 167
assert "no informó el trabajo de la GPU" in "\n".join(d.fps_report_lines(fp3)); print("CSV sin datos de GPU: OK")
# QPC que no coincide con el reloj -> nota y tiempo relativo
fr4, _, _, n4 = d.parse_presentmon_csv(p, qpc0 + 9_999_999, wall0, wall0 + 125); assert "no coincidió" in n4 and len(fr4) == len(frames); print("reloj no coincidente: OK")
# CSV vacío / columnas incorrectas
p5 = os.path.join(tmp, "vacio.csv"); open(p5, "w").write("Application,MsBetweenPresents\n")
assert d.parse_presentmon_csv(p5, qpc0, wall0)[0] == []
p6 = os.path.join(tmp, "malo.csv"); open(p6, "w").write("a,b\n1,2\n")
try: d.parse_presentmon_csv(p6, qpc0, wall0); raise SystemExit("debió fallar")
except ValueError as e: print("columnas incorrectas rechazadas:", e)
# juego elegido aunque esté en la lista de no-juegos si es lo único
p7 = os.path.join(tmp, "solo.csv")
with open(p7, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["Application","CPUStartQPCTime","MsBetweenPresents"])
    for i in range(500): w.writerow(["chrome.exe", "%.3f" % (qpc0 + i*10), "10"])
r7 = d.parse_presentmon_csv(p7, qpc0, wall0); assert r7[0] == [] and r7[2] is None and "ningún juego" in r7[3]; print("solo apps no-juego: OK")

# --- 3) descarga simulada
d.tools_dirs = lambda: [os.path.join(tmp, "herr")]
exe = b"MZ" + os.urandom(5000)
sha = hashlib.sha256(exe).hexdigest()
def mk_http(rels, data=exe):
    def g(url, timeout=60):
        return json.dumps(rels).encode() if "api.github.com" in url else data
    return g
rels = [{"tag_name": "v2.7.0-beta", "prerelease": True, "assets": [{"name": "PresentMon-2.7.0-x64.exe", "size": 1, "browser_download_url": "u0"}]},
        {"tag_name": "v2.6.0", "assets": [{"name": "PresentMon-2.6.0-x86.exe", "size": len(exe), "browser_download_url": "u1"},
                                         {"name": "PresentMon-2.6.0-x64.exe", "size": len(exe), "browser_download_url": "u2", "digest": "sha256:" + sha},
                                         {"name": "PresentMon-v2.6.0.msi", "size": 9, "browser_download_url": "u3"}]}]
tag, a = d.pick_presentmon_asset(rels); assert tag == "v2.6.0" and a["name"] == "PresentMon-2.6.0-x64.exe"
logs = []
path, err = d.download_presentmon(logs.append, http_get=mk_http(rels), verify_signature=lambda p_: ("NotSigned", ""))
print("descarga con huella:", os.path.basename(path or ""), err, "|", logs[-1]); assert path and os.path.exists(path + ".verificado") and d.find_local_presentmon() == path
os.remove(path); os.remove(path + ".verificado")
bad = json.loads(json.dumps(rels)); bad[1]["assets"][1]["digest"] = "sha256:" + "0"*64
path, err = d.download_presentmon(logs.append, http_get=mk_http(bad), verify_signature=lambda p_: ("Valid", "Intel")); print("huella distinta:", err); assert path is None and "no coincide" in err
nod = json.loads(json.dumps(rels)); del nod[1]["assets"][1]["digest"]
path, err = d.download_presentmon(logs.append, http_get=mk_http(nod), verify_signature=lambda p_: ("NotSigned", "")); print("sin huella ni firma:", err[:60]); assert path is None and not os.listdir(os.path.join(tmp, "herr"))
path, err = d.download_presentmon(logs.append, http_get=mk_http(nod), verify_signature=lambda p_: ("Valid", "CN=Intel Corporation")); assert path; print("sin huella con firma válida: OK |", logs[-1])
os.remove(path); os.remove(path + ".verificado")
path, err = d.download_presentmon(logs.append, http_get=mk_http(rels, data=b"<html>"), verify_signature=lambda p_: ("Valid", "")); assert path is None; print("descarga incompleta/no ejecutable:", err)
def boom(url, timeout=60): raise OSError("sin conexión")
path, err = d.download_presentmon(logs.append, http_get=boom); assert path is None and "GitHub" in err; print("sin internet:", err)
print("TODO OK")
