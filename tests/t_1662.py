# 1.66.2: fallo nativo se anota la próxima vez; logo del panel Qt desde el PNG grande
import os, sys, tempfile, subprocess, importlib.machinery, importlib.util
pyw = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw")
d_ = tempfile.mkdtemp()
code = r"""
import importlib.machinery, importlib.util, os, sys
os.environ['DIAG_TEST']='1'
l=importlib.machinery.SourceFileLoader('diag', sys.argv[1]); s=importlib.util.spec_from_loader('diag', l); m=importlib.util.module_from_spec(s)
l.exec_module(m)
m.LOG_PATH=os.path.join(sys.argv[2],'error_log.txt')
m.fallo_nativo_vigilar()
if sys.argv[3]=='crash':
    import faulthandler, ctypes
    faulthandler._sigsegv()
"""
open(os.path.join(d_, "c.py"), "w").write(code)
r = subprocess.run([sys.executable, os.path.join(d_, "c.py"), pyw, d_, "crash"], capture_output=True)
assert r.returncode != 0
f = os.path.join(d_, "temporales", "fallo_nativo.txt")
assert os.path.getsize(f) > 0, "no quedó el rastro del fallo"
r = subprocess.run([sys.executable, os.path.join(d_, "c.py"), pyw, d_, "ok"], capture_output=True)
log = open(os.path.join(d_, "error_log.txt"), encoding="utf-8").read()
assert "se cerró de golpe" in log and "Fatal" in log, log[-800:]
assert os.path.getsize(f) == 0                       # se pasó al registro y quedó vacío
src = open(pyw, encoding="utf-8").read()
assert 'lg.loadFromData(base64.b64decode("".join(APP_ICON_96)))' in src
print("OK t_1662")
