import importlib.machinery, importlib.util, os, tempfile, threading, json, csv, time, io
base = tempfile.mkdtemp(); os.environ["DIAGPC_DATA_ROOT"] = os.path.join(base, "C_DiagnosticoPC")
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
# formato de tiempos
assert d.fmt_dur(5) == "00:05" and d.fmt_dur(125) == "02:05" and d.fmt_dur(3725) == "1:02:05"
assert d.eta_seconds(0, 100, 0, now=10) is None and d.eta_seconds(1, 100, 0, now=10) is None and d.eta_seconds(50, 100, 0, now=10) == 10.0
print("tiempos: OK (sin datos suficientes no inventa tiempo restante)")
# descarga por partes con progreso real y cancelación
data = os.urandom(300_000)
class R:
    def __init__(s, hdr=True): s.b = io.BytesIO(data); s.headers = {"Content-Length": str(len(data))} if hdr else {}
    def __enter__(s): return s
    def __exit__(s, *a): return False
    def read(s, n=-1): return s.b.read(n)
d.urllib.request.urlopen = lambda req, timeout=60: R()
pr = []
assert d._http_get("https://x", progress=lambda a, b: pr.append((a, b))) == data
assert pr[-1] == (len(data), len(data)) and all(pr[i][0] < pr[i + 1][0] for i in range(len(pr) - 1)) and len(pr) == 5
print("descarga: %d avisos de progreso, creciente, termina en 100 %%: OK" % len(pr))
d.urllib.request.urlopen = lambda req, timeout=60: R(hdr=False); pr.clear()
d._http_get("https://x", progress=lambda a, b: pr.append((a, b))); assert pr[-1][1] is None; print("sin tamaño informado: progreso sin total (indicador sin porcentaje): OK")
ev = threading.Event(); d.urllib.request.urlopen = lambda req, timeout=60: R(); n = {"c": 0}
def cb(a, b):
    n["c"] += 1
    if n["c"] == 2: ev.set()
try: d._http_get("https://x", progress=cb, cancel=ev); raise SystemExit("debía cancelar")
except d.Cancelled: print("descarga cancelada a mitad: OK")
# download_presentmon propaga el progreso y la cancelación
import hashlib
exe = b"MZ" + os.urandom(200_000); sha = hashlib.sha256(exe).hexdigest()
rels = [{"tag_name": "v2.6.0", "assets": [{"name": "PresentMon-2.6.0-x64.exe", "size": len(exe), "browser_download_url": "https://dl/x", "digest": "sha256:" + sha}]}]
def fake_urlopen(req, timeout=60):
    body = json.dumps(rels).encode() if "api.github.com" in req.full_url else exe
    class RR:
        def __init__(s): s.b = io.BytesIO(body); s.headers = {"Content-Length": str(len(body))}
        def __enter__(s): return s
        def __exit__(s, *a): return False
        def read(s, n=-1): return s.b.read(n)
    return RR()
d.urllib.request.urlopen = fake_urlopen
pr = []; pth, err = d.download_presentmon(lambda m: None, verify_signature=lambda p: ("NotSigned", ""), progress=lambda a, b: pr.append((a, b)))
assert pth and pr and pr[-1] == (len(exe), len(exe)); print("PresentMon: progreso de la descarga real del ejecutable (no de la consulta a GitHub): OK")
os.remove(pth); os.remove(pth + ".verificado")
ev = threading.Event(); ev.set()
try: d.download_presentmon(lambda m: None, verify_signature=lambda p: ("Valid", ""), progress=lambda a, b: None, cancel=ev); raise SystemExit("debía cancelar")
except d.Cancelled: pass
assert not os.listdir(d.data_dir("temporales")); print("PresentMon cancelado: no deja archivos a medias: OK")
# migración con progreso por bytes, cancelación y continuación
esc = os.path.join(base, "Escritorio"); os.makedirs(os.path.join(esc, "sesiones", "s1"))
for i in range(6): open(os.path.join(esc, "sesiones", "s1", "f%d.csv" % i), "wb").write(os.urandom(50_000 * (i + 1)))
d.APP_DIR = esc
ev = threading.Event(); pr = []
def mig_cb(done, total, i, n):
    pr.append((done, total, i, n))
    if i == 3: ev.set()
res = d.migrate_legacy(lambda m: None, progress=mig_cb, cancel=ev)
assert res.get("cancelado") and res["copiados"] == 3 and not os.path.exists(os.path.join(d.DATA_ROOT, d.MIGRATION_MARK))
assert "cancelada" in d.migration_message(res)[0]
print("migración cancelada en el archivo 4 de 6: 3 copiados, sin marca (se retoma): OK")
pr.clear(); res2 = d.migrate_legacy(lambda m: None, progress=lambda *a: pr.append(a))
assert res2["copiados"] == 3 and res2["ya_estaban"] == 3 and os.path.exists(os.path.join(d.DATA_ROOT, d.MIGRATION_MARK))
assert pr[-1][0] == pr[-1][1] and all(pr[i][0] <= pr[i + 1][0] for i in range(len(pr) - 1))
print("migración retomada: completa los 3 que faltaban, progreso por bytes creciente hasta 100 %: OK")
# lectura de capturas: progreso real y mismo resultado con o sin progreso
p = os.path.join(base, "cap.csv")
with open(p, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["Application", "TimeInSeconds", "MsBetweenPresents", "MsCPUBusy", "MsGPUBusy"])
    t = 0.0
    for i in range(70_000): w.writerow(["bf6.exe", "%.6f" % t, "6.0", "3", "5.8"]); t += 0.006
pr = []
a = d.parse_presentmon_csv(p, None, 1000.0, 1500.0, progress=lambda x, y: pr.append((x, y)))
b = d.parse_presentmon_csv(p, None, 1000.0, 1500.0)
assert a[0] == b[0] and len(pr) >= 3 and pr[-1][0] == pr[-1][1] and all(pr[i][0] <= pr[i + 1][0] for i in range(len(pr) - 1))
print("lectura de captura: %d avisos de progreso, termina en 100 %%, mismo resultado que sin progreso: OK" % len(pr))
print("TODO OK")
