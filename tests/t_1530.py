import importlib.machinery, importlib.util, os, tempfile, struct, random
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
import sys; sys.excepthook = sys.__excepthook__
# paquete DNS bien armado
p = d.dns_packet("www.google.com", 0x1234)
assert p[:4] == b"\x12\x34\x01\x00" and b"\x03www\x06google\x03com\x00" in p and p.endswith(b"\x00\x01\x00\x01")
# bench con servidores simulados
lat = {"192.168.5.1": (2, 40), "1.1.1.1": (12, 35), "8.8.8.8": (14, 50), "9.9.9.9": (30, 80), "208.67.222.222": (25, None)}
def fq(ip, name):
    c, u = lat[ip]
    unc = name.count(".") == 2 and len(name.split(".")[0]) == 12
    if unc:
        return (None, None) if u is None else (u + random.random(), 3)
    return c + random.random(), 0
servers = [("Tu router", "192.168.5.1")] + list(d.DNS_PUBLIC)
rk = d.dns_bench(servers, query=fq)
assert rk[0]["ip"] == "192.168.5.1", rk[0]
assert rk[-1]["ip"] in ("9.9.9.9", "208.67.222.222")
op = [x for x in rk if x["ip"] == "208.67.222.222"][0]
assert op["uncached"] is None and op["fail_pct"] > 0
sev, det, act = d.dns_verdict(rk, "192.168.5.1", "192.168.5.1")
assert sev == d.OK and "no hace falta" in det and "(tu router)" in det, det
assert all(x["fail_pct"] == 0 for x in rk if x["ip"] != "208.67.222.222"), rk
sev, det, act = d.dns_verdict(rk, "9.9.9.9", "192.168.5.1")
assert sev in (d.WARN, d.INFO) and "Windows" in act and "192.168.5.1" in act and "ping dentro del juego" in act, act
# todos sin respuesta
assert d.dns_verdict([], "1.1.1.1")[0] == d.WARN
# región
f = d.region_finding("San Pablo", [28, 27, 29, 28, -1, 28, 27, 30, 28, 28], 12)
assert f[0] == d.OK and "28 ms" in f[2] and "suma unos 16 ms" in f[2] and "Cloudflare" in f[2], f
f = d.region_finding("San Pablo", [28, -1, 90, -1, 28, 140, 27, 30, 28, 28], 12)
assert f[0] == d.WARN
# caso real del usuario (hora pico): mejor 41, normal ~54, peor 78, variación ~22 -> dato, no aviso
f = d.region_finding("San Pablo", [41, 78, 45, 60, 50, 72, 44, 58, 52, 66, 47, 55, 53, 70, 49, 56, 54, 62, 48, 57], 12)
assert f[0] == d.INFO and "hora pico" in f[3], f
f = d.region_finding("San Pablo", [40, 75, 42, 80, 70, 85, 66, 90, 72, 88, 69, 77, 81, 74, 68, 79, 83, 71, 76, 70], 12)
assert f[0] == d.WARN, f
assert d.region_finding("San Pablo", [-1] * 5)[0] == d.WARN
# informe completo
ph = {"idle": {"med": 12.0, "jit": 2.0, "loss": 0.0, "n": 40}, "down": {"med": 14.0, "jit": 3, "loss": 0, "n": 40},
      "up": {"med": 15.0, "jit": 3, "loss": 0, "n": 40}}
res = {"gw": "192.168.5.1", "phases": ph, "mbps": {"down": 600.0, "up": 40.0}, "err": None,
       "grade": d.net_grade(ph["idle"], ph["down"], ph["up"]), "gw_stats": {"med": 0.0, "jit": 0, "loss": 0.0, "n": 20}}
txt = d.net_full_report(res, [("San Pablo, Brasil (Amazon)", [28] * 10)], rk, "192.168.5.1", "192.168.5.1")
v, items, n_ok = d.report_summary(txt)
print(txt)
assert v == "RED BUENA PARA JUGAR.", v
titles = [x[1] for x in items]
assert titles[0] == "Para jugar online" and any(t.startswith("Ping a San Pablo") for t in titles) and any(t.startswith("DNS") for t in titles)
assert "← el que usás" in txt and "DNS MEDIDOS" in txt
# estabilidad: casa bien, proveedor con pérdidas en un minuto
t0 = 1_800_000_000
rows = []
for i in range(300):
    g = 0.0
    inet = 12.0 if not (120 <= i < 150) else (-1 if i % 3 == 0 else 95.0)
    rows.append([t0 + i, g, inet])
txt2 = d.net_long_report({"gw": "192.168.5.1", "inet": "1.1.1.1", "rows": rows}, 300)
print(txt2)
v2, it2, _ = d.report_summary(txt2)
assert v2.startswith("HUBO PROBLEMAS"), v2
assert any(x[1].startswith("Internet durante la prueba") and x[0] == d.WARN for x in it2)
assert any(x[1].startswith("Red de tu casa") and x[0] == d.OK for x in it2)
ml = [l for l in txt2.splitlines() if "router" in l and "internet" in l and l.startswith("  ") and "perdido(s) ·" in l]
assert len(ml) == 5 and sum("← proveedor" in l for l in ml) == 1 and not any("← casa" in l for l in ml)
m = d.net_minutes(rows)
assert len(m) == 5 and m[2][2][2] > 0
txt3 = d.net_long_report({"gw": "192.168.5.1", "inet": "1.1.1.1", "rows": rows[:100]}, 900, cut=True)
assert "cortada antes" in txt3
print("OK t_1530")
