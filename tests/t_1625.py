# 1.62.5: regla 23 (autoría) y 24 (campos)
import os, json, tempfile, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
import re
assert re.fullmatch(r"SV-[A-Z0-9]{6}", d.PROGRAM_ID) and d.CREDITO == "By: Vildoza-art"
assert d.WINDOW_TITLE == "Diagnóstico PC"          # 1.68.3: nombre corto (la marca queda en Acerca de y en el registro)
src = open(_ld.path, encoding="utf-8").read()
assert "© 2026 Vildoza-art. Todos los derechos reservados." in src[:600] and d.PROGRAM_ID in src[:600]
# primera línea del registro, también en un registro viejo, una sola vez
t = tempfile.mkdtemp(); p = os.path.join(t, "error_log.txt")
open(p, "w", encoding="utf-8").write("[viejo] linea\n")
d._log_header(p); d._log_header(p)
L = open(p, encoding="utf-8").read().splitlines()
assert L[0] == d.LOG_HEADER and L[1] == "[viejo] linea" and len(L) == 2, L
# campos
assert d.campo_limpiar("juego", "bf6\n.exe\x07") == "bf6 .exe"
assert len(d.campo_limpiar("juego", "a" * 500)) == 64
assert d.campo_error("fps", "abc") and not d.campo_error("fps", "165") and not d.campo_error("fps", "Automático")
assert d.campo_error("fps", "5") and d.campo_error("puerto", "80") and not d.campo_error("puerto", "8765")
assert d.campo_error("juego", r"C:\juegos\bf6.exe") and not d.campo_error("juego", "bf6.exe")
assert not d.campo_error("co", "-10 -5 -15, -5 -15 -10") and d.campo_error("co", "-10 hola") and d.campo_error("co", "-99")
assert d.campo_valor("juego", "a/b.exe", "viejo.exe") == "viejo.exe"
assert len(d.campo_limpiar("reporte", "x" * 60000)) == 50000 and d.campo_limpiar("reporte", "a\r\nb") == "a\nb"
# ajustes importados con basura
d.DATA_ROOT = t
pth = d.settings_path()
os.makedirs(os.path.dirname(pth), exist_ok=True)
json.dump({"game": "x\\y.exe", "expected": "99999", "days": 500, "panel_port": 22, "co_values": "-10 -5", "target": 3}, open(pth, "w"))
st = d.load_settings()
assert st["game"] == "" and st["expected"] == "Automático" and st["days"] == 7 and st["panel_port"] == 8765, st
assert st["co_values"] == "-10 -5" and st["target"] == 0
print("OK t_1625")
