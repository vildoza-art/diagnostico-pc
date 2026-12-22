# 1.82.1: las cargas no son tirones, un tirón mucho peor se avisa igual, y "Hardware Composed" no es un problema
import importlib.machinery, importlib.util
l = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
s = importlib.util.spec_from_loader("diag", l); d = importlib.util.module_from_spec(s); l.exec_module(d)
H = d.HudState(95); t = 1000; lv = lambda fps, g=.9, ms=0.0: H.levels(None, None, None, None, ms, t, (fps, g) if fps else None)
for _ in range(29): L = lv(1050); t += 1; assert not any(L.values())          # carga de BF6 (lo primero que se ve)
assert not lv(249, .18, 2033)["Tirones"]; t += 1                              # el frenazo con que termina la carga
assert not lv(None)["Tirones"]; t += 3
for _ in range(60): L = lv(115); t += 1; assert not L["CPU"] and not L["GPU"], "la carga no cuenta como lo normal del juego"
assert lv(100, .9, 180)["Tirones"] == 2; t += 1                               # en la partida sí
for _ in range(20): lv(1200); t += 1
assert not lv(458, .5, 409)["Tirones"]; t += 60
G = d.HudState(95); t = 5000                                                  # un juego que de verdad da 500 FPS: se acostumbra
for _ in range(60): G.levels(None, None, None, None, 0.0, t, (500, .9)); t += 1
assert G.levels(None, None, None, None, 200.0, t, (450, .9))["Tirones"] == 2
B = {k: 0 for k in d.HUD_ITEMS}; T2 = dict(B, Tirones=2); p = d.HudPolicy()
assert p.visible(T2, 100, 289) and p.visible(T2, 105, 289) and p.until == 106
assert p.visible(T2, 106, 1565) and p.until == 112                            # 0,29 s y enseguida 1,57 s: se dice
assert not p.visible(T2, 113, 1700)
fp = {"game": "x.exe", "avg_fps": 98, "low1_fps": 70, "target": 100, "share": {"gpu": 50, "cpu": 50, "tope": 0}, "display": {"hz": 100, "w": 1920, "h": 1080}, "play_duration": 900, "per_app": {"Discord.exe": 3000}, "events": [], "vsync_pct": 0}
R = lambda m: " ".join(d.fps_recommendations(dict(fp, present_mode=(m, 100.0)), {}))
assert "compuesto" not in R("Hardware Composed: Independent Flip") and "compuesto" in R("Composed: Flip")
assert "csrss.exe" in d.NOT_GAMES
print("OK t_1821")
