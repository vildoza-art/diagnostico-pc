import importlib.machinery, importlib.util, os, tempfile, json, shutil
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
assert tuple(map(int, d.VERSION.split("."))) >= tuple(map(int, "1.9.0".split(".")))
assert d.SysSampler().sample() is None and d.gpu_vram_total_mb() is None      # fuera de Windows: no hace nada
# Captura real de Zelda + datos de sistema simulados (como los guardaría Windows)
src = "/home/claude/cap10/cuadros_20261124_185537.csv"
tmp = tempfile.mkdtemp(); csv_ = os.path.join(tmp, os.path.basename(src)); shutil.copy(src, csv_)
meta = json.load(open(src[:-4] + ".json"))
w0, w1 = int(meta["wall0"]), int(meta["wall1"])
rows = []
for t in range(w0, w1):
    hh = d._hms(t)
    slow = "19:05:32" <= hh <= "19:05:38"           # el disco tarda justo en el tirón de las 19:05:36
    rows.append([t + 0.3, 14000, 32000, 18000, 37000, 5.0, 9000 if hh < "19:00:00" else 12500,
                 {"0 C:": [2.0, 0.4, 3.0], "1 D:": [180.0 if slow else 8.0, 45.0 if slow else 0.6, 95.0 if slow else 12.0]}])
meta.update(sys=rows, game_mem=[[w0 + 60, "longshot.exe", 2600, 2900]], game_paths={"longshot.exe": "D:\\Juegos\\Zelda\\longshot.exe"},
            vram_total_mb=16304)
json.dump(meta, open(csv_[:-4] + ".json", "w"))
fp = d.reanalyze_capture(csv_, 0)
sp = fp["sysplay"]; print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in sp.items()})
assert sp["disk"] == "1 D:" and sp["disk_letter"] == "D:" and 40 <= sp["lat_max"] <= 46 and 43 <= sp["ram_pct_max"] <= 44
assert 76 <= sp["vram_pct_max"] <= 77 and sp["game_ws_max_mb"] == 2600
eps = {d._hms(e["start"]): e for e in fp["spike_episodes"]}
print({k: (e.get("ctx"), e["notable"]) for k, e in eps.items()})
assert eps["19:05:33"]["ctx"] == "disco" and eps["18:57:43"]["ctx"] in ("nada", "carga")
F = {f[1]: f for f in d.fps_findings(fp)}
for k in F:
    if k.startswith(("Memoria", "Disco", "Qué pasaba")): print(F[k][0], k, "|", F[k][2], "|", F[k][3])
assert F["Disco del juego (disco D:)"][0] == d.WARN and F["Memoria RAM durante el juego"][0] == d.OK
recs = d.fps_recommendations(fp)
assert any("coincidieron con el disco" in r for r in recs), recs
h = d.build_html_report(fp, "v", d.fps_findings(fp), {}, None, recs)
assert "Memoria y disco" in h and "id=\"c3\"" in h and "el disco del juego tardó" in h
open("/tmp/e9.html", "w", encoding="utf-8").write(h)
L = d.fps_report_lines(fp); assert any(l.startswith("Disco del juego") for l in L)
# sin datos de sistema (capturas viejas): nada cambia
fp2 = d.reanalyze_capture(src, 0); assert "sysplay" not in fp2 and not any(f[1].startswith("Disco") for f in d.fps_findings(fp2))
# tirones con disco tranquilo -> recomendación de "no es el SSD"
for r in rows: r[7]["1 D:"] = [8.0, 0.6, 12.0]
meta["sys"] = rows; json.dump(meta, open(csv_[:-4] + ".json", "w"))
fp3 = d.reanalyze_capture(csv_, 0)
assert any("no es el SSD ni la RAM" in r for r in d.fps_recommendations(fp3))
print("ETAPA 9 OK")
