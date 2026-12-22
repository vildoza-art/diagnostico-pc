# 1.79.0: dirección del celular, sombreadores preparados, chequeo sin avisos falsos y pings sueltos
import importlib.machinery, importlib.util
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
o = d.panel_ips_ordenar
assert o(["192.168.5.20"], "192.168.5.1") == ["192.168.5.20"]
assert o(["10.8.0.2", "192.168.56.1", "172.25.0.1", "192.168.5.20"], None)[0] == "192.168.5.20"      # VPN + VirtualBox + Hyper-V
assert o(["192.168.56.1", "192.168.1.33"], "192.168.1.1")[0] == "192.168.1.33"
assert o(["10.0.0.7"], None) == ["10.0.0.7"] and o(["169.254.3.3", "10.0.0.7"], None)[0] == "10.0.0.7"
assert o(["8.8.8.8", "127.0.0.1"], None) == [] and o([], None) == []
RX = {"name": "AMD Radeon RX 9070 XT", "sw": "26.12.1", "version": "32.0.32031.5009"}
V = {"name": "SudoMaker Virtual Display Adapter", "sw": "", "version": "1"}
a = d.asd_estado
assert a(26200, [V, RX], "37.114.1.0") == (True, [])
assert a(26200, [dict(RX, sw="26.5.2")], "37.114.1.0")[1] == ["el driver Adrenalin 26.6.1 o más nuevo"]
assert len(a(22631, [dict(RX, sw="")], None)[1]) == 3
assert a(26200, [{"name": "NVIDIA GeForce RTX 4060", "version": "32.0.16.2101", "sw": ""}], "37.113.11003.0") == (True, [])
assert a(26200, [{"name": "NVIDIA GeForce RTX 4060", "version": "32.0.15.6636", "sw": ""}], "38.0")[0] is False
assert a(26200, [{"name": "AMD Radeon RX 580", "sw": "26.12.1", "version": "1"}], "38.0") is None and a(0, [], None) is None
SI = {"cpu": [{"Name": "AMD Ryzen 5 9600X 6-Core Processor", "SocketDesignation": "AM5"}], "ram": [{"Capacity": 17179869184, "ConfiguredClockSpeed": 6000, "Speed": 6000, "PartNumber": "F5-6400J3039G16G", "ConfiguredVoltage": 1100, "SMBIOSMemoryType": 34}] * 2, "board": {"Product": "B850 AORUS ELITE WIFI7"}}
def ha(**k): return {f[1]: (f[0], f[2]) for f in d.analyze(SI, {}, None, dict({"admin": True, "sensors_ok": False}, **k))[1]}
h = ha(sensors_later=True); assert "Sin lecturas de sensores del CPU" not in h and h["Temperaturas"][0] == d.INFO, h
assert "Sin lecturas de sensores del CPU" in ha(sensors_later=False)
r = [x for x in h if "RAM" in x]; print(r, [h[x] for x in r])
assert h["Velocidad de la RAM"][0] == d.OK and "RAM por debajo de lo esperado (6400 MT/s, elegida a mano)" in ha(expected_mts=6400)
i = {"med": 12.0, "jit": 2.0, "loss": 0.0, "n": 40}; dn = dict(i, loss=100 / 21, n=21)
t = d.net_summary({"phases": {"idle": i, "down": dn, "up": i}, "mbps": {"down": 454, "up": 78}, "grade": d.net_grade(i, dn, i)})[0]
print(t); assert "1 ping suelto" in t and "5 %" not in t
print("OK t_1790")
import datetime
n = datetime.datetime(2026, 12, 22, 0, 40).timestamp()
assert d.ago_text(n - 3700, n) == "hace 1 h" and d.ago_text(n - 8 * 3600, n) == "ayer" and d.ago_text(n - 600, n) == "hace 10 min"

g = lambda *n: d.chequeo_general([{"id": i, "niv": v} for i, v in zip(("bsod", "espacio", "energia", "voltaje", "ram", "reinicios", "whea", "discos"), n)])
O, W, B = "ok", "warn", "bad"
assert g(W, B, O, O, O, O, O, O) == W and g(O, B, O, O, O, O, O, O) == W and g(B, B, B, O, O, O, O, O) == W      # el caso de él: 6 bien, 1 naranja, 1 rojo
assert g(O, O, O, O, O, O, O, O) == O and g(B, B, B, B, O, O, O, O) == B and g(O, O, O, O, O, O, O, B) == B and g(None, None) is None
