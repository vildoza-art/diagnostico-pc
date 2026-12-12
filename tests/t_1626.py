# 1.62.6: íconos emoji con respaldo
import os, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
import io
from PIL import Image
for k in ("x", "chevron-right", "toggle-left", "wifi-1", "cpu"):
    assert k not in d.ICONOS
png = d.emoji_png("settings", 24)
im = Image.open(io.BytesIO(png)); assert im.size == (24, 24) and im.getbbox()
assert d.emoji_png("settings", 24) is png                 # caché
im = Image.open(io.BytesIO(d.emoji_png("rocket", 20, pad=6, canvas=30))); assert im.size == (36, 30)
assert d.icon_png("settings", 24, "#ffffff") == png
assert d.emoji_png("x", 24) is None and d.icon_png("x", 24, "#ffffff")[:4] == b"\x89PNG"
# respaldo sin la letra de emojis: se usa el dibujo y se anota una sola vez
d._EMOJI.update(font=False, png={}); d._EMOJI["fail"].clear()
logs = []; d.log_event = lambda *a, **k: logs.append(a)
assert d.emoji_png("rocket", 24) is None and d.emoji_png("bolt", 24) is None
assert len(logs) == 1 and not d.has_emoji("rocket")
assert d.icon_png("rocket", 24, "#ffffff")[:4] == b"\x89PNG"
print("OK t_1626")
