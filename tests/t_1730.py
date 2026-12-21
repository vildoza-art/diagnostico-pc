# 1.73.0: Informes, la evolución de cada juego (partes sin ventana)
import os, json, tempfile, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
T = tempfile.mkdtemp(); d.APP_DIR = T; d.DATA_ROOT = T
def sm(g="bf6.exe", avg=190, low=110, tope=0, tgt=165, **k):
    return dict({"game": g, "avg_fps": avg, "low1_fps": low, "play_duration": 600, "target": tgt, "share": {"gpu": 80, "tope": tope}, "metodo": 3,
                 "display": {"w": 1920, "h": 1080, "hz": 165}, "game_mode": False, "notable_episodes": 3}, **k)
for g in ("winbox64.exe", "claude.exe", "brave.exe", "Opera.exe", "captura", "", None, "explorer.exe"): assert not d.inf_es_juego(g), g
for g in ("bf6.exe", "eFootball.exe", "OperationHarshDoorstop.exe", "RDR2.exe", "ExplorerGame.exe"): assert d.inf_es_juego(g), g
for x in (None, [], {}, sm(avg=0), sm(play_duration=20), sm(low=None), sm(g="claude.exe")): assert d.inf_partida(x) is None, x
p = d.inf_partida(sm()); assert p["trabas"] == 3 and p["res"] == (1920, 1080)
assert d.inf_partida({"game": "a.exe", "avg_fps": 60, "low1_fps": 40, "play_duration": 60})["trabas"] is None     # resumen viejo
P = lambda *a, **k: d.inf_partida(sm(*a, **k))
# tope: como en Battlefield 6
v = [P(low=l) for l in (115, 110, 113)] + [P(avg=153, low=l, tope=15, tgt=t) for l, t in ((100, 165), (105, 160), (101, 160))]
r = d.inf_tope(v); assert r == {"i": 3, "cap": 160, "antes": 113, "ahora": 101}, r
assert d.inf_tope(v[:4]) is None and d.inf_tope(v[3:]) is None and d.inf_tope(v + [P()]) is None and d.inf_tope([]) is None
assert d.inf_tope([P(), P(tope=20), P(tope=20)])["cap"] is None
assert d.inf_diferencias(P(), P()) == []
L = d.inf_diferencias(P(), P(tope=20, game_mode=True, metodo=2, play_duration=90, display={"w": 2560, "h": 1440})); assert len(L) == 5 and "1920x1080 y 2560x1440" in L[0], L
for vals in ([60], [153, 101, 210, 90], [59.9, 60.1], [600, 300], [3, 2]):
    lo, hi, m = d.inf_escala(vals); assert lo <= min(vals) and hi >= max(vals) and 2 <= len(m) <= 8 and lo >= 0, (vals, lo, hi, m)
assert [d.inf_resultado(x)[0] for x in (None, (0, 0, 0), (0, 0, 5), (0, 2, 5), (1, 0, 5))] == [None, None, "ok", "warn", "bad"]
# lectura del disco
S = os.path.join(T, "sesiones"); I = os.path.join(T, "informes"); os.makedirs(S, exist_ok=True); os.makedirs(I, exist_ok=True)
def ses(n, m, rep=True):
    os.makedirs(os.path.join(S, n)); open(os.path.join(S, n, "resumen.json"), "w").write(m if isinstance(m, str) else json.dumps(m))
    if rep: open(os.path.join(S, n, "informe.html"), "w").write("x")
ses("20261124_200000_bf6.exe", sm()); ses("20261125_200000_bf6.exe", sm(avg=200)); ses("20261126_200000_RDR2.exe", sm("RDR2.exe"), False)
ses("20261126_210000_WinBox.exe", sm("WinBox.exe")); ses("20261126_220000_bf6.exe", "{roto"); os.makedirs(os.path.join(S, "20261126_230000_captura")); ses("cualquiera", sm())
inf = lambda sev: "INFORME\nVEREDICTO: X\n\nHALLAZGOS\n" + "".join("[%s] A — b\n" % s for s in sev)
for n, t in (("informe_diagnostico_20261219_175700.txt", inf(["OK", "AVISO"])), ("informe_red_prueba_20261220_101500.txt", inf(["OK"])), ("informe_red_20261218_101500_muestra.txt", "x"),
             ("informe_red_20261218_101500.txt", "otra cosa"), ("informe_red_estabilidad_20261217_101500.txt", inf(["CRÍTICO"])), ("sensores_20261218_101500.txt", "x")):
    open(os.path.join(I, n), "w", encoding="utf-8").write(t)
r = d.inf_leer()
assert [(g, len(v)) for g, v in r["juegos"]] == [("RDR2.exe", 1), ("bf6.exe", 2)] and [x["avg"] for x in r["juegos"][1][1]] == [190, 200], r
assert r["juegos"][0][1][0]["rep"] is None and r["juegos"][1][1][0]["rep"].endswith("informe.html")
assert [(o["nom"], o["niv"], o["txt"]) for o in r["otros"]] == [("Prueba de red", "ok", "Todo bien"), ("Chequeo de la PC", "warn", "1 aviso"),
    ("Red de una partida", None, "Ver el informe"), ("Prueba de estabilidad", "bad", "1 problema")], r["otros"]
n0 = len(d._INF_CACHE); assert d.inf_leer() == r and len(d._INF_CACHE) == n0                     # la segunda vez no relee
a = d.evolucion_rgba(400, 200, [(20, 40), (200, 60), (380, 90)], [(20, 150), (200, 140), (380, 160)], [10, 100, 199], 290.0); assert a[:2] == (400, 200) and len(a[2]) == 400 * 200 * 4
assert d.evolucion_rgba(200, 100, [(100, 30)], [(100, 70)])[0] == 200
assert len(d.apagar_rgba((4, 4, bytes(64)), 0.5)[2]) == 64
print("OK t_1730")
