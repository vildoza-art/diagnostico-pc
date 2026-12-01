import runpy, os, zlib, struct
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
for n in m["ICON_MASKS"]:
    a = m["icon_alpha"](n, 20)
    assert len(a) == 400 and max(a) > 200 and min(a) == 0, n          # dibujo visible, fondo transparente
png = m["icon_png"]("refresh", 18, "#00e5ff", pad=6)
assert png[:8] == b"\x89PNG\r\n\x1a\n"
w, h = struct.unpack(">II", png[16:24]); assert (w, h) == (24, 18)
for sz in (12, 16, 24, 36, 48):
    assert len(m["icon_alpha"]("wifi", sz)) == sz * sz
# el área de tinta se mantiene al achicar (promedio por área, sin perder trazos)
big = sum(m["icon_alpha"]("x", 64)) / 64 ** 2; small = sum(m["icon_alpha"]("x", 16)) / 16 ** 2
assert abs(big - small) < 2, (big, small)
print("OK t_1280")
