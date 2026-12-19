# 1.62.6 → 1.64.0: íconos de la tabla ICONOS, ahora con degradado (regla 25) y respaldo de una sola tinta
import os, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
import io
from PIL import Image
for k in ("x", "chevron-right", "toggle-left", "wifi-1"):
    assert k not in d.ICONOS and not d.has_tile(k)
for k, (a, b) in d.ICONOS.items():                       # cada uso tiene su dibujo y un degradado válido
    assert k in d.ICON_MASKS, k
    assert a.startswith("#") and len(a) == 7 and b.startswith("#") and len(b) == 7
png = d.tile_png("settings", 24)
im = Image.open(io.BytesIO(png)).convert("RGBA"); assert im.size == (24, 24) and im.getbbox()
assert d.tile_png("settings", 24) is png                 # caché
assert im.getpixel((0, 0))[3] == 0                        # esquina redondeada: transparente
c = im.getpixel((12, 3)); assert c[3] == 255 and max(c[:3]) - min(c[:3]) < 120   # cuadradito de color
im2 = Image.open(io.BytesIO(d.tile_png("rocket", 20, pad=6, canvas=30))); assert im2.size == (36, 30)
assert d.tile_png("x", 24) is None                        # sin degradado propio: se usa el dibujo de una tinta
g = d.tile_grad("#39ff88"); assert g[0] != g[1]
assert d.tile_png("wifi", 24, grad=g) != d.tile_png("wifi", 24)
# el dibujo en blanco se nota en el centro
im3 = Image.open(io.BytesIO(d.tile_png("device-gamepad-2", 64))).convert("RGBA")
assert max(sum(im3.getpixel((x, 32))[:3]) for x in range(64)) > 700
# respaldo si falla: se anota una sola vez
logs = []; d.log_event = lambda *a, **k: logs.append(a)
orig = d.icon_alpha; d.icon_alpha = lambda *a: (_ for _ in ()).throw(ValueError("x"))
d._TILE["png"].clear()
assert d.tile_png("bolt", 24) is None and d.tile_png("brush", 24) is None and len(logs) == 1
d.icon_alpha = orig
assert d.icon_png("rocket", 24, "#ffffff")[:4] == b"\x89PNG"
# vidrio: color en formato de Windows (AABBGGRR) y en Linux no se usa
assert d.vidrio_abgr("#0e1118", 0xB4) == 0xB418110E
assert d.vidrio_disponible() is False
print("OK t_1626")
# 1.64.5: con vidrio, bordes sin suavizar (opaco o transparente del todo)
r = d.alpha_duro(bytes([1, 2, 3, 127, 4, 5, 6, 128, 7, 8, 9, 0]))
assert r == bytes([1, 2, 3, 0, 4, 5, 6, 255, 7, 8, 9, 0])
imh = Image.open(io.BytesIO(d.tile_png("wifi", 30, hard=True))).convert("RGBA")
assert set(p[3] for p in imh.getdata()) <= {0, 255}
print("OK t_1626 (vidrio)")
