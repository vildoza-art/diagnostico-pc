# 1.66.7: rastro tras tocar la versión: se borra si sigue vivo; si quedó, al abrir pasa al registro
import os, time, tempfile, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
t = tempfile.mkdtemp(); d.LOG_PATH = os.path.join(t, "error_log.txt")
d.rastro_iniciar(0.8, "prueba"); d.rastro_paso("paso 1"); time.sleep(1.2)
r = d.rastro_ruta(); txt = open(r, encoding="utf-8").read()
assert "paso 1" in txt and "Thread" in txt or "Current thread" in txt, txt[:300]
d.rastro_fin(); assert not os.path.exists(r) and d.RASTRO["f"] is None
# simula caída: queda el archivo
os.makedirs(os.path.dirname(r), exist_ok=True); open(r, "w").write("== 13:00 clic\nFile x line 3")
d.rastro_revisar()
log = open(d.LOG_PATH, encoding="utf-8").read()
assert "cerró de golpe" in log and "File x line 3" in log and not os.path.exists(r)
print("OK t_1667")
