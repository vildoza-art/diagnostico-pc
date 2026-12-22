import importlib.machinery, importlib.util, json, sys
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
sys.excepthook = sys.__excepthook__
fp = {"share": {"gpu": 51, "cpu": 29, "tope": 19, "nogpu": 0}, "below_target_pct": 37, "target": 160, "avg_fps": 154,
      "display": {"hz": 165}, "events": [{"start": 1, "end": 3, "min_fps": 48, "cause": "spike"},
                                        {"start": 10, "end": 10, "min_fps": 131, "cause": "cpu"},
                                        {"start": 20, "end": 20, "min_fps": 86, "cause": "cpu"}]}
R = d.fps_recommendations(fp)
assert not any("mayormente del procesador" in r for r in R), R
fp["events"] += [{"start": 30, "end": 33, "min_fps": 90, "cause": "cpu"}]           # ahora sí es un patrón
R = d.fps_recommendations(fp)
assert any("aunque el resto del tiempo limita la GPU" in r for r in R) and not any("casi no ayuda" in r for r in R), R
sm = json.load(open("/mnt/user-data/uploads/59fded38-resumen.json"))
F = d.match_net_lines(sm["matchnet"], sm["netplay"]["inet_st"], [])
assert F[0][1] == "Conexión de la partida: Buena" and "sin cortes" in F[0][2] and "una vez el servidor bajó el ritmo" in F[0][2], F[0]
assert F[1][1] == "Otra conexión del juego" and F[1][0] == d.INFO
print("OK t_1461")
