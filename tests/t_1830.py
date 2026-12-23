"""1.83.0: se cuenta solo lo jugado, el informe no se contradice, y las portadas."""
import importlib.util, io, json, os, sys, tempfile
from importlib.machinery import SourceFileLoader
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "diagnostico_bios.pyw")
l = SourceFileLoader("d1830", P); m = importlib.util.module_from_spec(importlib.util.spec_from_loader("d1830", l)); l.exec_module(m)
# --- ventana de adelante
T = 1000000
def cuadros(comp):                                  # 200 s a 100 FPS
    return [(T + i / 100.0, 10.0, 6.0, 5.0, "Composed: Flip" if comp(i // 100) else "Hardware: Independent Flip", 0, 0, 5.0) for i in range(20000)]
atras = lambda k: 40 <= k < 160                     # mayoría del tiempo atrás: el caso que se contaba mal
fr = cuadros(atras)
ex = ([[T - 5, "claude.exe"], [T - 1, "bf6.exe"], [T + 40, "claude.exe"], [T + 160, "bf6.exe"]], True)
c5 = ([[T + k, "claude.exe" if atras(k) else "bf6.exe"] for k in range(-3, 200, 5)], False)
for fg in (ex, c5):
    lab = m.classify_seconds(fr, None, fg, "bf6.exe")
    malos = [k - T for k, v in lab.items() if (v == "segundo_plano") != (39 <= k - T <= 160)]
    assert not malos, malos
    r = m.analyze_fps(fr, game="bf6.exe", fg=fg, display={"hz": 165, "w": 1, "h": 1, "fullscreen": True})
    assert 76 <= r["play_duration"] <= 80 and r["fg_ok"] and r["present_mode"][0].startswith("Hardware"), r["play_duration"]
    assert "Jugaste" in m.resumen_claro(r)[2][0] and "Es poco" in m.resumen_claro(r)[2][0]
assert m.fondo_secs([[T, "otro.exe"]], True, "bf6.exe", {T: 0}) is None                 # el juego nunca figuró: no se decide nada
assert m.classify_seconds(fr)[T + 100] != "segundo_plano"                               # sin el dato, como antes
v = cuadros(lambda k: True); lab = m.classify_seconds(v, None, c5, "bf6.exe")           # juego en ventana: mitad y mitad
assert lab[T + 10] != "segundo_plano" and lab[T + 100] == "segundo_plano" and lab[T + 190] != "segundo_plano"
# --- programa que abriste vos no es un overlay; Discord sí
fp = {"game": "bf6.exe", "play_duration": 100, "per_app": {"claude.exe": 5000, "discord.exe": 5000}, "fg_apps": ["claude.exe", "discord.exe"]}
assert [a for a, _ in m.covering_apps(fp)] == ["discord.exe"]
# --- red: corte en una pantalla de carga, no cuenta
s_ = {T + k: [80, 95 if not 50 <= k < 55 else 12, 60, 60] for k in range(100)}
out = m.net_out_ranges({"sens_sec": s_, "out_ranges": []})
p = {"gap_at": [[T + 48, 1100.0], [T + 49.2, 480.0]], "play_s": 300, "jit_p95": 10}
assert m.match_net_in_play(p, out)["gaps"] == 0 and m.match_net_in_play(p, [])["gaps"] == 1
assert m.net_out_ranges({"sens_sec": {T + k: [80, 30 if k % 2 else 5, 0, 0] for k in range(100)}}) == []   # juego liviano
b = {"gaps_min": .2, "gap_max": 470, "gap_long": 1100, "jit_p95": 10}
assert m.match_net_grade(b)[1] == "Buena" and m.match_net_grade(dict(b, gap_max=1100))[1] == "Regular" and m.match_net_grade(dict(b, gap_long=2500))[1] == "Regular"
# --- causas: mismos números en la tabla y arriba, aunque se llame dos veces
fp = {"sysplay": {"ctx_count": {"carga": 2, "nada": 1}}, "matchnet": {"peers": [{"rate": 60, "gap_at": [[T, 900]]}]},
      "spike_episodes": [{"start": T, "end": T, "notable": True, "ctx": "carga"}, {"start": T + 60, "end": T + 60, "notable": True, "ctx": "carga"},
                         {"start": T + 90, "end": T + 90, "notable": True, "ctx": "nada"}]}
for _ in (1, 2): assert m.marcar_escenas(fp) == 1 and fp["sysplay"]["ctx_count"] == {"carga": 1, "nada": 1, "escena": 1}, fp
# --- sesión vieja mal contada: no se usa para comparar
d_ = tempfile.mkdtemp()
json.dump({"game_mem": [[0, "claude.exe", 1, 1]] * 80 + [[0, "bf6.exe", 1, 1]] * 44}, open(os.path.join(d_, "cuadros_1.json"), "w"))
assert m.medida_con_otra_ventana(d_, {"game": "bf6.exe", "play_duration": 698}) and not m.medida_con_otra_ventana(d_, {"game": "bf6.exe", "play_duration": 230})
assert not m.medida_con_otra_ventana(d_, {"game": "bf6.exe", "play_duration": 698, "fg_ok": True})
# --- portadas (tienda simulada)
it = [{"type": "app", "name": "Battlefield™ 6 Season Pack", "id": 1}, {"type": "app", "name": "Battlefield™ 6", "id": 2807960}, {"type": "app", "name": "Grand Theft Auto V Legacy", "id": 271590}]
assert m.portada_elige(it, "Battlefield 6") == 2807960 and m.portada_elige(it, "Grand Theft Auto V") == 271590
assert m.portada_elige(it, "Fortnite") is None and m.portada_elige(it[:1], "Battlefield 6") is None and m.portada_elige([{"name": "Red Dead Redemption 2", "id": 3}], "Red Dead Redemption") is None
from PIL import Image
o_ = io.BytesIO(); Image.new("RGB", (1920, 620), (90, 60, 40)).save(o_, "JPEG"); ped = []
def web(u, tope=0):
    ped.append(u)
    if "storesearch" in u: return json.dumps({"items": it if "Battlefield" in u else []}).encode()
    if "GetItems" in u: return json.dumps({"response": {"store_items": [{"assets": {"asset_url_format": "steam/apps/2807960/${FILENAME}?t=1", "library_hero": "abc/library_hero.jpg"}}]}}).encode()
    if "abc/library_hero" in u: return o_.getvalue()
    raise OSError(404)
m._portada_get = web; m.data_dir = lambda n=None: d_
f = m.portada_bajar("Battlefield 6"); assert f and Image.open(f).size == (1600, 516) and len(ped) == 3, ped
assert m.portada_bajar("Fortnite") is None and os.path.isfile(os.path.join(d_, "fortnite.no"))
print("OK t_1830")
