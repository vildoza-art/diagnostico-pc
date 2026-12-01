import importlib.machinery, importlib.util, os, tempfile
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
fp = d.reanalyze_capture("/tmp/cap9/cuadros_20261124_011222.csv", 165)      # objetivo fijado a mano en 165
print({k: fp.get(k) for k in ("target", "target_user", "target_is_screen", "below_target_pct", "avg_fps", "low1_fps")})
assert fp["display"]["w"] == 3840 and fp["display"]["fullscreen"] and fp["display"]["hz"] == 60
assert fp["target"] == 60 and fp["target_user"] == 165 and fp["target_is_screen"] and fp["below_target_pct"] < 5
recs = d.fps_recommendations(fp, {"gpu": [{"Name": "AMD Radeon RX 9070 XT"}]})
for r in recs: print("REC", r)
assert any("tope de 60 FPS" in r and "FreeSync" in r and "1 % bajo" in r for r in recs)
assert not any("no llegás al objetivo" in r or "Las caídas son mayormente" in r for r in recs)
L = d.fps_report_lines(fp); assert any("frecuencia de la pantalla donde jugaste" in l for l in L)
# FCLK: solo el del procesador
st = {("Cpu", "AMD Ryzen 5 9600X: Enhanced", "Clock", "Infinity Fabric Reloj (FCLK)"): {"min": 1996, "max": 1996, "avg": 1996.4, "n": 9, "last": 1996},
      ("Gpu", "AMD Radeon RX 9070 XT", "Clock", "GPU FCLK"): {"min": 2016, "max": 2145, "avg": 2026.7, "n": 9, "last": 2020}}
si = {"cpu": [{"Name": "AMD Ryzen 5 9600X 6-Core Processor"}], "ram": [], "gpu": []}
v, F = d.analyze(si, {"whea": [], "kp41": [], "bsod": []}, {"stats": st, "duration": 100, "series": []}, {"sensors_ok": True})
f = [x for x in F if x[1].startswith("Infinity")]; print(f)
assert f and f[0][0] == d.OK and "1996" in f[0][2]
print("ZELDA 4K OK")
