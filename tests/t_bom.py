import importlib.machinery, importlib.util, os, csv, tempfile, time, json, random
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
random.seed(2); tmp = tempfile.mkdtemp()
BASE = ["Application","ProcessID","SwapChainAddress","PresentRuntime","SyncInterval","PresentFlags","AllowsTearing","PresentMode",
        "TimeInSeconds","MsBetweenSimulationStart","MsBetweenPresents","MsBetweenDisplayChange"]
def make(path, extra_cols, extra_vals):
    t = 0.35
    with open(path, "w", newline="", encoding="utf-8-sig") as f:   # utf-8-sig = con BOM, como el archivo real
        w = csv.writer(f); w.writerow(BASE + extra_cols)
        while t < 300:
            slow = 120 <= t < 126
            ft = (9.5 if slow else 6.2) + random.uniform(-0.1, 0.1)
            w.writerow(["bf6.exe","10","0x1","DXGI","0","0","1","Hardware: Independent Flip","%.6f" % t,"NA","%.4f" % ft,"%.4f" % ft] + extra_vals(slow, ft))
            if int(t * 10) % 50 == 0:
                w.writerow(["Discord.exe","20","0x2","DXGI","1","0","0","Composed: Flip","%.6f" % t,"NA","16.6","16.6"] + extra_vals(False, 16.6))
            t += ft / 1000.0
    return path

# 1) con MsCPUBusy / MsGPUBusy (formato 2.x completo) y BOM
p1 = make(os.path.join(tmp, "a.csv"), ["MsCPUBusy", "MsGPUBusy"], lambda slow, ft: ["%.3f" % (9.0 if slow else 3.0), "%.3f" % (5.0 if slow else 6.0)])
wall0 = time.time() - 400
fr, pa, g, note = d.parse_presentmon_csv(p1, 123.0, wall0, wall0 + 310)
print("BOM + TimeInSeconds: juego=%s cuadros=%d apps=%s nota=%r" % (g, len(fr), pa, note))
assert g == "bf6.exe" and "Discord.exe" in pa and abs(fr[0][0] - (wall0 + 0.35)) < 0.01 and note == ""
fp = d.analyze_fps(fr, [], 165, g, pa, note)
ev = fp["events"]; print("caídas:", [(round(e["start"] - wall0), round(e["end"] - wall0), e["cause"]) for e in ev], "| reparto:", {k: round(v) for k, v in fp["share"].items()})
assert len(ev) == 1 and ev[0]["cause"] == "cpu" and 119 <= ev[0]["start"] - wall0 <= 121

# 2) solo con tiempo total de GPU, sin CPU (como una versión que no trae MsCPUBusy)
p2 = make(os.path.join(tmp, "b.csv"), ["MsGPUTime"], lambda slow, ft: ["%.3f" % (5.0 if slow else 6.0)])
fr2, pa2, g2, n2 = d.parse_presentmon_csv(p2, None, wall0, wall0 + 310)
fp2 = d.analyze_fps(fr2, [], 165, g2, pa2, n2)
print("sin CPU por cuadro: causa=%s | nota=%s" % (fp2["events"][0]["cause"], n2))
assert fp2["events"][0]["cause"] == "nogpu" and "aproximada" in n2 and "no es la GPU" in n2
L = "\n".join(d.fps_report_lines(fp2)); assert "no es la GPU" in L and "Límite por cuadro: GPU" in L
t, _ = d.build_report({"ram": []}, {"whea": [], "bsod": [], "kp41": []}, None, {"window_desc": "x", "fps": fp2}); assert "no es la GPU: " in t

# 3) sin datos de GPU: debe listar las columnas encontradas
p3 = make(os.path.join(tmp, "c.csv"), [], lambda slow, ft: [])
fr3, pa3, g3, n3 = d.parse_presentmon_csv(p3, None, wall0, wall0 + 310)
assert "TimeInSeconds" in n3 and "no informó el trabajo de la GPU" in n3; print("sin GPU: nota con columnas OK")

# 4) reanálisis de una captura vieja SIN datos de inicio y con una serie vieja SIN columna de hora
herr = os.path.join(tmp, "herramientas"); os.makedirs(herr)
d.APP_DIR = tmp; d.DATA_ROOT = tmp; d.tools_dirs = lambda: [herr]
cap = os.path.join(herr, "cuadros_20261123_193908.csv"); os.replace(p1, cap)
end_cap = time.time() - 30; os.utime(cap, (end_cap, end_cap))
os.makedirs(os.path.join(tmp, "informes"), exist_ok=True); ser = os.path.join(tmp, "informes", "serie_20261123_194937.csv")
with open(ser, "w", encoding="utf-8") as f:
    f.write("t_s," + ",".join(d.SERIES_COLS) + "\n")
    for s_ in range(0, 320):
        slow = 120 <= s_ < 126
        f.write("%d,80,%d,70,100,%d,2900,220,55\n" % (s_, 99 if slow else 85, 70 if slow else 96))
os.utime(ser, (end_cap + 15, end_cap + 15))
assert d.find_last_capture() == cap
fp4 = d.reanalyze_capture(cap, 165)
e4 = fp4["events"][0]
print("reanálisis: caídas=%d causa=%s gpu=%s cpu=%s archivo=%s nota=%r" % (len(fp4["events"]), e4["cause"], e4["gpu_load"], e4["cpu_max"], fp4["source_file"], fp4["note"]))
assert e4["cause"] == "cpu" and "fecha del archivo" in fp4["note"] and e4["cpu_max"] is not None
# 5) con datos de inicio guardados (captura nueva)
json.dump({"qpc0_ms": None, "wall0": wall0, "wall1": wall0 + 310}, open(os.path.splitext(cap)[0] + ".json", "w"))
fp5 = d.reanalyze_capture(cap, 165); assert abs(fp5["events"][0]["start"] - (wall0 + 120)) <= 1 and "fecha del archivo" not in fp5["note"]; print("reanálisis con datos de inicio: OK")
# 6) la serie nueva guarda la hora real y se relee igual
pth = d.write_series_csv([(0.0, {"cpu_total": 50.0, "_wall": 1234.5}), (1.0, {"gpu_load": 90.0, "_wall": 1235.5})])
sr = d.load_series_csv(pth); assert sr[0][1]["_wall"] == 1234.5 and sr[1][1]["gpu_load"] == 90.0; os.remove(pth); print("serie con hora real: OK")
# 7) columnas incorrectas: el error lista TODAS las columnas
bad = os.path.join(tmp, "x.csv"); open(bad, "w", encoding="utf-8-sig").write("Foo,Bar,Baz\n1,2,3\n")
try: d.parse_presentmon_csv(bad, None, wall0); raise SystemExit("debió fallar")
except ValueError as e: assert "Foo, Bar, Baz" in str(e) and "﻿" not in str(e); print("error con columnas:", e)
print("TODO OK")
