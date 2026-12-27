import importlib.machinery, importlib.util, os, tempfile, json, ctypes, urllib.error, io
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp

# 1) versión
assert d.VERSION == "1.87.0" and d.WINDOW_TITLE == "Diagnóstico PC" and all(v in d.__doc__ for v in ("1.87.0", "1.86.0", "1.85.0", "1.84.1", "1.84.0", "1.83.0", "1.82.2", "1.82.1", "1.82.0", "1.81.2", "1.81.1", "1.81.0", "1.80.0", "1.79.0", "1.78.0", "1.77.1", "1.77.0", "1.76.0", "1.75.0", "1.74.1", "1.74.0", "1.73.0", "1.72.0", "1.71.0", "1.70.1", "1.70.0", "1.69.4", "1.69.3", "1.69.2", "1.69.1", "1.69.0", "1.68.9", "1.68.8", "1.68.7", "1.68.6", "1.68.5", "1.68.4", "1.68.3", "1.68.2", "1.68.1", "1.68.0", "1.67.9", "1.67.8", "1.67.7", "1.67.6", "1.67.5", "1.67.4", "1.67.3", "1.67.2", "1.67.1", "1.67.0", "1.66.9", "1.66.8", "1.66.7", "1.66.6", "1.66.5", "1.66.4", "1.66.3", "1.66.2", "1.66.1", "1.66.0", "1.65.1", "1.65.0", "1.64.5", "1.64.4", "1.64.3", "1.64.2", "1.64.1", "1.64.0", "1.63.0", "1.62.9", "1.62.8", "1.62.7", "1.62.6", "1.62.5", "1.62.4", "1.62.3", "1.62.2", "1.62.1", "1.62.0", "1.61.1", "1.61.0", "1.60.0", "1.59.1", "1.59.0", "1.58.3", "1.58.0", "1.57.7", "1.57.6", "1.57.5", "1.57.4", "1.57.3", "1.57.2", "1.57.1", "1.57.0", "1.56.2", "1.56.1", "1.56.0", "1.55.2", "1.55.1", "1.55.0", "1.54.0", "1.53.4", "1.53.3", "1.53.2", "1.53.1", "1.53.0", "1.52.0", "1.51.1", "1.51.0", "1.50.0", "1.49.0", "1.48.2", "1.48.1", "1.48.0", "1.47.2", "1.47.1", "1.47.0", "1.46.2", "1.46.1", "1.46.0", "1.45.2", "1.45.1", "1.45.0", "1.44.2", "1.44.1", "1.44.0", "1.43.0", "1.42.1", "1.42.0", "1.41.0", "1.40.1", "1.40.0", "1.39.2", "1.39.1", "1.39.0", "1.38.0", "1.37.1", "1.37.0", "1.36.0", "1.35.0", "1.34.0", "1.33.0", "1.32.0", "1.31.1", "1.31.0", "1.30.1", "1.30.0", "1.29.0", "1.28.4", "1.28.3", "1.28.2", "1.28.1", "1.28.0", "1.27.2", "1.27.1", "1.27.0", "1.26.1", "1.26.0", "1.25.0", "1.24.2", "1.24.1", "1.24.0", "1.23.0", "1.22.0", "1.21.1", "1.21.0", "1.20.0", "1.19.2", "1.19.1", "1.19.0", "1.18.1", "1.18.0", "1.17.5", "1.17.4", "1.17.3", "1.17.2", "1.17.1", "1.17.0", "1.16.0", "1.15.0", "1.14.0", "1.13.4", "1.13.3", "1.13.2", "1.13.1", "1.13.0", "1.12.1", "1.12.0", "1.11.1", "1.11.0", "1.10.2", "1.10.1", "1.10.0", "1.9.1", "1.9.0", "1.8.3", "1.8.2", "1.8.1", "1.8.0", "1.7.0", "1.6.2", "1.6.1", "1.6.0", "1.5.0", "1.4.0", "1.3.0", "1.2.0", "1.1.0"))
print("versión:", d.WINDOW_TITLE)

# 2) guardado atómico
p = os.path.join(tmp, "a.json")
d.atomic_write_text(p, "uno"); d.atomic_write_text(p, "dos", backup=True)
assert open(p).read() == "dos" and open(p + ".bak").read() == "uno"
assert not [n for n in os.listdir(tmp) if n.endswith(".tmp")]
class Boom(str):
    pass
real_open = open
def falla_al_escribir(*a, **k):
    f = real_open(*a, **k)
    if str(a[0]).endswith(".tmp"):
        class F:
            def __enter__(s): return s
            def __exit__(s, *x): f.close(); return False
            def write(s, t): f.write(t[:2]); raise IOError("corte simulado")
            def flush(s): pass
            def fileno(s): return f.fileno()
        return F()
    return f
import builtins
builtins.open = falla_al_escribir
try:
    d.atomic_write_text(p, "tres-contenido-largo", backup=True); raise SystemExit("debía fallar")
except IOError:
    pass
finally:
    builtins.open = real_open
assert open(p).read() == "dos" and not [n for n in os.listdir(tmp) if n.endswith(".tmp")]
print("guardado atómico: OK (un corte en medio deja el archivo anterior intacto y sin temporales)")

# 3) ajustes dañados -> respaldo -> valores por defecto
d.save_settings(dict(d.SETTINGS_KEYS, target=144)); d.save_settings(dict(d.SETTINGS_KEYS, target=120))
sp = d.settings_path(); assert d.load_settings()["target"] == 120
open(sp, "w").write("{esto no es json")
assert d.load_settings()["target"] == 144; print("ajustes dañados -> se usó el respaldo (144): OK")
open(sp + ".bak", "w").write("[]")
assert d.load_settings() == d.SETTINGS_KEYS; print("ajustes y respaldo dañados -> valores por defecto: OK")

# 4) red: reintentos
calls = []
def fake_urlopen_factory(seq):
    def f(req, timeout=60):
        calls.append(req.full_url); r = seq.pop(0)
        if isinstance(r, Exception): raise r
        class R:
            def __enter__(s): return s
            def __exit__(s, *a): return False
            def read(s): return r
        return R()
    return f
sleeps = []
d.urllib.request.urlopen = fake_urlopen_factory([urllib.error.URLError("sin red"), TimeoutError("lento"), b"ok"])
assert d._http_get("https://x", sleep=sleeps.append) == b"ok" and len(calls) == 3 and sleeps == [2, 5]
print("dos fallos y luego éxito: 3 intentos, esperas", sleeps)
calls.clear(); sleeps.clear()
d.urllib.request.urlopen = fake_urlopen_factory([urllib.error.HTTPError("u", 404, "no", {}, io.BytesIO())])
try: d._http_get("https://x", sleep=sleeps.append); raise SystemExit("debía fallar")
except urllib.error.HTTPError: pass
assert len(calls) == 1; print("404: no reintenta: OK")
calls.clear(); sleeps.clear()
d.urllib.request.urlopen = fake_urlopen_factory([urllib.error.URLError("a")] * 3)
try: d._http_get("https://x", sleep=sleeps.append); raise SystemExit("debía fallar")
except OSError as e: print("sin internet:", e)
assert len(calls) == 3
calls.clear()
d.urllib.request.urlopen = fake_urlopen_factory([urllib.error.HTTPError("u", 503, "x", {}, io.BytesIO()), b"ok"])
assert d._http_get("https://x", sleep=lambda s: None) == b"ok"; print("503: reintenta: OK")

# 5) instancia única (Windows simulado)
class FakeK32:
    def __init__(s, seq): s.seq = seq; s.closed = 0
    def CreateMutexW(s, *a): h, e = s.seq.pop(0); ctypes._last = e; return h
    def CloseHandle(s, h): s.closed += 1
for name in ("CreateMutexW", "CloseHandle"):
    pass
ctypes.get_last_error = lambda: ctypes._last
d.IS_WINDOWS = True
def run(seq, wait=0.0):
    k = FakeK32(seq)
    class Fn:
        def __init__(s, f): s.f = f; s.argtypes = None; s.restype = None
        def __call__(s, *a): return s.f(*a)
    class W:
        CreateMutexW = Fn(k.CreateMutexW); CloseHandle = Fn(k.CloseHandle)
    ctypes.WinDLL = lambda *a, **kw: W
    return d.acquire_single_instance(wait), k
ok, k = run([(111, 0)]); assert ok; print("primera copia: se abre")
ok, k = run([(111, 183)]); assert not ok and k.closed == 1; print("segunda copia: detectada (ya existe)")
ok, k = run([(0, 5)]); assert not ok; print("otra copia como administrador (acceso denegado): detectada")
ok, k = run([(111, 183), (111, 183), (112, 0)], wait=3.0); assert ok; print("reabrir como administrador: espera a que la vieja cierre y arranca")
ok, k = run([(0, 87)]); assert ok; print("si Windows no deja crear el bloqueo: no impide abrir el programa")

# 6) main: segunda copia no abre la interfaz
d.sys.argv = ["x"]; d.sys.version_info  # noqa
d.acquire_single_instance = lambda wait_s=0.0: False
d.bring_existing_to_front = lambda: False
msgs = []; d.notify_error = lambda t, m: msgs.append(m)
d.build_ui = lambda: (_ for _ in ()).throw(SystemExit("no debía abrir la interfaz"))
d.main(); assert msgs and "ya está abierto" in msgs[0]; print("segunda copia sin ventana para traer: avisa '%s'" % msgs[0])
print("TODO OK")
