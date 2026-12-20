# 1.68.2: caja negra: si Python termina sin Salir, queda anotado con lo último que pasó
import os, tempfile, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
t = tempfile.mkdtemp(); d.LOG_PATH = os.path.join(t, "error_log.txt")
for i in range(50):
    d.caja("cosa %d" % i)
assert len(d.CAJA["ev"]) == 40 and "cosa 49" in d.caja_texto() and "cosa 9" not in d.caja_texto()
d.CAJA_MAIN["activo"] = False; d.al_salir_python(); assert not os.path.exists(d.LOG_PATH)
d.CAJA_MAIN["activo"] = True; d.CIERRE["pedido"] = True; d.al_salir_python(); assert not os.path.exists(d.LOG_PATH)
d.CIERRE["pedido"] = False; d.al_salir_python()
log = open(d.LOG_PATH, encoding="utf-8").read()
assert "terminó sin tocar Salir" in log and "cosa 49" in log, log
print("OK t_1682")
