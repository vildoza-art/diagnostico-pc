# 1.58: el logo nuevo está embebido (32/48/96) y icono.ico se rehace con todos los tamaños
import runpy, tempfile, os, types, ctypes, base64, io
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
from PIL import Image
for n, sz in (("APP_ICON_32", 32), ("APP_ICON_48", 48), ("APP_ICON_96", 96)):
    assert Image.open(io.BytesIO(base64.b64decode("".join(m[n])))).size == (sz, sz)
f = m["icon_file_refresh"]; g = f.__globals__
t = tempfile.mkdtemp(); g["ICON_PATH"] = os.path.join(t, "icono.ico"); g["IS_WINDOWS"] = True; g["is_admin"] = lambda: True
g["log_event"] = lambda *a, **k: None
ctypes.windll = types.SimpleNamespace(shell32=types.SimpleNamespace(SHChangeNotify=lambda *a: None))
assert f() is True
assert {(16, 16), (32, 32), (48, 48), (96, 96)} <= set(Image.open(g["ICON_PATH"]).info["sizes"])
g["is_admin"] = lambda: False
assert f() is False                     # sin permiso no toca nada
print("OK t_1580")
