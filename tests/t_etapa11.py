import importlib.machinery, importlib.util, os, tempfile, json, shutil, random, struct, sys
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
ok = True
def chk(c, m):
    global ok; print(("OK  " if c else "FALLA ") + m); ok &= bool(c)
src = "/home/claude/cap12/cuadros_20261124_225947"
m0 = json.load(open(src + ".json"))
w0, w1 = m0["wall0"], m0["wall1"]
def run(gen, gw="192.168.5.1"):
    random.seed(1)
    m = dict(m0); m["net"] = {"gw": gw, "inet": "1.1.1.1", "rows": [[w0 + i, *gen(i)] for i in range(int(w1 - w0))]}
    tmp = tempfile.mkdtemp(); shutil.copy(src + ".csv", tmp)
    json.dump(m, open(os.path.join(tmp, os.path.basename(src) + ".json"), "w"))
    return d.reanalyze_capture(os.path.join(tmp, os.path.basename(src) + ".csv"), 165)
F = lambda fp: {f[1].split(" (")[0]: f for f in d.net_findings(fp)}
# 1) todo bien
fp = run(lambda i: [1.0 if i % 7 else 0.0, 12 + random.random() * 2])
f = F(fp); [print("  ", x) for x in f.values()]
chk(f["Red de tu casa"][0] == d.OK and f["Internet durante el juego"][0] == d.OK and "Peores momentos de la red" not in f, "red sana")
chk(fp["netplay"]["rows"] < len(m0["sys"]) and fp["net_sec"], "solo segundos jugados")
# 2) proveedor con pérdidas y picos; router bien
fp = run(lambda i: [1.0, -1 if i % 37 == 0 else (90.0 if i % 53 == 0 else 13.0)])
f = F(fp); [print("  ", x) for x in f.values()]
chk(f["Red de tu casa"][0] == d.OK and f["Internet durante el juego"][0] == d.WARN and "proveedor" in f["Internet durante el juego"][3], "falla del proveedor")
chk("Peores momentos de la red" in f, "lista peores momentos")
chk(any("Internet durante el juego" in r for r in d.fps_recommendations(fp)), "recomendación de red")
# 3) wifi/cable malo: router con picos
fp = run(lambda i: [25.0 if i % 4 == 0 else 2.0, 40.0 if i % 4 == 0 else 14.0])
f = F(fp); chk(f["Red de tu casa"][0] == d.WARN and "cable" in f["Red de tu casa"][3], "falla en la red de casa")
# 4) sin router y sin datos
fp = run(lambda i: [None, 13.0], gw=None); f = F(fp)
chk("Red de tu casa" in f and f["Red de tu casa"][0] == d.INFO, "sin router: lo dice")
fp = d.reanalyze_capture(src + ".csv", 165); chk(not d.net_findings(fp) and "netplay" not in fp, "captura vieja sin red: nada")
# 5) informe HTML con el gráfico de red
fp = run(lambda i: [1.0, -1 if i % 37 == 0 else 13.0])
html = d.build_html_report(fp, "ok", [], None, None, ["x"])
chk('id="c4"' in html and "Red durante el juego" in html and "r[7]" in html, "HTML con sección de red")
chk(any("Internet durante el juego" in l for l in d.fps_report_lines(fp)), "informe de texto con red")
chk("netplay" in d.SUMMARY_KEYS, "resumen guarda la red")
# 6) lectura de la respuesta de IcmpSendEcho (simulada)
class FakeIp:
    def IcmpSendEcho(self, h, addr, data, n, opt, buf, size, tmo):
        import ctypes
        ctypes.memmove(buf, struct.pack("<III", 0, 0, 17), 12); return 1
ns = d.NetSampler.__new__(d.NetSampler)
import ctypes, socket
ns._ct, ns._sock, ns._ip, ns._h = ctypes, socket, FakeIp(), 1
chk(ns.ping("1.1.1.1") == 17.0, "ping leído (17 ms)")
ns._ip.IcmpSendEcho = lambda *a: 0
chk(ns.ping("1.1.1.1") == -1, "ping perdido = -1")
chk(ns._addr("1.1.1.1") == struct.unpack("<I", bytes([1, 1, 1, 1]))[0] and ns._addr("192.168.5.1") == 0x0105A8C0, "dirección en orden de red")
print("TODO OK" if ok else "HAY FALLAS"); sys.exit(0 if ok else 1)
