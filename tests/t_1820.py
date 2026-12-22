# 1.82.0: el indicador dice qué falla, aparece solo si algo falla y no repite el mismo aviso
import importlib.machinery, importlib.util
l = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
s = importlib.util.spec_from_loader("diag", l); d = importlib.util.module_from_spec(s); l.exec_module(d)
M = d.hud_mensaje
assert M(None, 0, {}) == ("Todo bien", "Midiendo la partida")
assert M("Tirones", 1, {"ms": 80}) == ("Hubo un tirón", "La imagen se frenó 0,08 segundos") and M("Tirones", 2, {"ms": 300})[0] == "Tirón fuerte"
assert M("Temp", 1, {"temp": ("Placa de video", 84.4)}) == ("Temperatura alta", "Placa de video a 84 °C")
assert M("RAM", 1, {"libre": 2048}) == ("Queda poca memoria", "2,0 GB libres") and M("RAM", 1, {"vram": True})[0] == "Memoria de video llena"
assert M("Red", 2, {"lost": 3})[0] == "Conexión inestable" and M("Red", 1, {"lost": 0, "ping": 140})[1].startswith("140 ms") and M("Red", 1, {"lost": 1})[1] == "Se perdió un ping"
for k in d.HUD_ITEMS:                                    # nunca falla aunque falten datos, y todos los íconos existen
    for lv in (1, 2): assert all(M(k, lv, {}))
    assert d.HUD_ICONOS[k] in d.ICON_MASKS and any(d.icon_alpha(d.HUD_ICONOS[k], 24))
assert sorted(d.HUD_ORDEN) == sorted(d.HUD_ITEMS)
bien = {k: 0 for k in d.HUD_ITEMS}; f = lambda **x: dict(bien, **x)
p = d.HudPolicy()
assert not any(p.visible(bien, t) for t in range(100))                       # todo bien: nunca aparece
assert p.visible(f(CPU=1), 100) and p.visible(bien, 104) and not p.visible(bien, 105)      # queda sus 5 s aunque se pase
assert p.causa == ("CPU", 1)
assert not p.visible(f(CPU=1), 120) and not p.visible(f(GPU=1), 125)         # mismo aviso, u otro leve muy seguido: no
assert p.visible(f(Tirones=2), 126) and p.causa == ("Tirones", 2)            # uno grave sale siempre
assert p.visible(f(GPU=1), 128) and p.causa == ("Tirones", 2)                # y uno leve no lo tapa
assert not p.visible(f(Tirones=2), 140)                                      # grave repetido enseguida: no
p.visible(bien, 141); assert p.visible(f(Tirones=2), 150)                    # a los 20 s sí
assert p.visible(f(CPU=1), 200) and p.causa == ("CPU", 1)
st = d.HudState(95); L = st.levels({"cpu_temp": 97, "gpu_temp": 60}, None, None, None, 0.0, 5.0)
print(L, st.det)
print("OK t_1820")
