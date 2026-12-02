# 1.57.2: si al Python del programa le falta pip, se instala una vez desde el instalador oficial (sin internet: falla
# limpio y no reintenta); el archivo temporal se borra.
import importlib.machinery, importlib.util, tempfile, subprocess, sys, os, shutil
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.DATA_ROOT = t
venv = os.path.join(t, "nopip")
subprocess.check_call([sys.executable, "-m", "venv", "--without-pip", venv])
py = os.path.join(venv, "bin", "python")
d.pip_python = lambda: py
calls = []
def fail(url, timeout=60, **k):
    calls.append(url); raise OSError("sin internet")
d._http_get = fail
assert d.pip_ensure(lambda m: None) is False and d.pip_ensure(lambda m: None) is False and len(calls) == 1
ok, err = d.pip_install("algo", lambda m: None)
assert not ok and "pip" in err
d.PIP_BOOT["tried"] = False
d._http_get = lambda url, timeout=60, **k: b"# get-pip de prueba: pip\nimport ensurepip\nensurepip.bootstrap(upgrade=True)\n" + b"#" * 120000
assert d.pip_ensure(lambda m: None) is True
assert not os.path.exists(os.path.join(t, "temporales", "get-pip.py"))
shutil.rmtree(t, ignore_errors=True)
print("OK t_1572")
