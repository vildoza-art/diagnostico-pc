import importlib.machinery, importlib.util, sys, os, tempfile, gzip
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
sys.excepthook = sys.__excepthook__
root = tempfile.mkdtemp()
for n in ("20261128_100000_A.exe", "20261129_160528_RDR2.exe"):
    os.makedirs(os.path.join(root, n))
data = ("Application,ProcessID,MsBetweenPresents\n" + "RDR2.exe,1,6.9\n" * 200000).encode()
open(os.path.join(root, "20261128_100000_A.exe", "cuadros_x.csv"), "wb").write(data)
open(os.path.join(root, "20261128_100000_A.exe", "cuadros_y.csv.gz.tmp"), "wb").write(b"basura")
open(os.path.join(root, "20261129_160528_RDR2.exe", "cuadros_z.csv"), "wb").write(data)
n, saved = d.compress_old_captures(os.path.join(root, "20261129_160528_RDR2.exe"), root=root)
old = os.path.join(root, "20261128_100000_A.exe")
assert n == 1 and saved > 0 and sorted(os.listdir(old)) == ["cuadros_x.csv.gz"], os.listdir(old)
assert gzip.open(os.path.join(old, "cuadros_x.csv.gz")).read() == data
assert os.path.exists(os.path.join(root, "20261129_160528_RDR2.exe", "cuadros_z.csv"))     # la última queda igual
# tramos largos de tirones
assert "con tirones seguidos" in d.ep_when({"start": 1795983033, "end": 1795984833}) and "–" not in d.ep_when({"start": 1, "end": 5})
# memoria de video que se fue llenando
sp = {"vram_max_mb": 16018, "vram_total_mb": 16304, "vram_pct_max": 98.2, "vram_start_mb": 8400, "vram_minutes": 240}
F = d.sysplay_findings({"sysplay": sp})
v = [f for f in F if f[1] == "Memoria de video durante el juego"][0]
assert "Se fue llenando con las horas" in v[2] and "cada 1 o 2 horas" in v[3], v
sp2 = dict(sp, vram_start_mb=15900)
v2 = [f for f in d.sysplay_findings({"sysplay": sp2}) if f[1] == "Memoria de video durante el juego"][0]
assert v2[3].startswith("Se llenó"), v2
print("OK t_1480")
