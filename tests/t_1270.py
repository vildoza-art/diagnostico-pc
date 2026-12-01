import runpy, os, types, threading, io
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
st = m["net_stats"]
a = st([10, 12, 11, -1, 13]); assert a["med"] == 12 and a["loss"] == 20.0 and abs(a["jit"] - 5 / 3) < 1e-9
assert st([-1, -1])["med"] is None and st([-1, -1])["loss"] == 100.0 and st([])["loss"] is None
g = m["net_grade"]
I = {"med": 12, "jit": 2, "loss": 0}
assert g(I, {"med": 15, "loss": 0}, {"med": 16, "loss": 0})[0] == "Excelente para jugar"
assert g(I, {"med": 30, "loss": 0}, {"med": 16, "loss": 0})[0] == "Bien para jugar"
w = g(I, {"med": 120, "loss": 0}, {"med": 20, "loss": 0}); assert w[1] == "bad" and "bajada" in w[2] and "CAKE" in w[2]
w = g(I, {"med": 20, "loss": 0}, {"med": 60, "loss": 0}); assert w[1] == "warn" and "subida" in w[2]
assert g({"med": None, "jit": None, "loss": 100}, I, I)[1] == "bad"
assert "con cable" in g(dict(I, loss=4), {"med": 13, "loss": 0}, {"med": 13, "loss": 0})[2]
# test completo con red simulada
G = m["net_quick_test"].__globals__
class NS:
    def __init__(s): s.gw = "192.168.5.1"
    def ping(s, ip, t=1000):
        if ip == s.gw: return 1.0
        return 40.0 if any(t.name == "test_red" for t in threading.enumerate()) else 12.0
    def stop(s): pass
LOAD = {"on": False}
G["NetSampler"] = NS
class Resp(io.BytesIO):
    def __enter__(s): return s
    def __exit__(s, *a): return False
def urlopen(req, timeout=0):
    LOAD["on"] = True
    return Resp(b"x" * 3000 if req.get_method() == "GET" else b"ok")
G["urllib"] = types.SimpleNamespace(request=types.SimpleNamespace(Request=__import__("urllib.request").request.Request, urlopen=urlopen))
real_load = G["_net_load"]
def load(kind, stop, box, cap):
    try: real_load(kind, stop, box, cap)
    finally: LOAD["on"] = False
G["_net_load"] = load
prog = []
r = m["net_quick_test"](None, lambda d, n, lb: prog.append((d, n, lb)), phase_s=0.6)
P = r["phases"]
assert P["idle"]["med"] == 12.0 and r["gw_stats"]["med"] == 1.0, P
assert r["mbps"]["down"] > 0 and r["mbps"]["up"] > 0
assert r["grade"][0] in ("Bien para jugar", "Regular"), r["grade"]
assert abs(prog[-1][1] - 1.8) < 1e-6 and all(x[0] <= x[1] for x in prog) and {x[2] for x in prog} == {"ping sin carga", "ping descargando", "ping subiendo"}
txt, tip = m["net_summary"](r)
assert txt.startswith(r["grade"][0]) and "Ping 12 ms" in txt and "descargando a" in txt, txt
print("OK t_1270")
nr = m["net_reason"]
I0 = {"med": 11, "jit": 2, "loss": 0}
assert nr(I0, {"med": 13, "loss": 0}, {"med": 13, "loss": 3.4}) == "se perdió el 3 % de los pings subiendo"
assert "descargando el ping sube +40 ms" in nr(I0, {"med": 51, "loss": 0}, {"med": 13, "loss": 0})
assert nr(I0, {"med": 12, "loss": 0}, {"med": 13, "loss": 0}).startswith("ping estable")
w = m["net_grade"](I0, {"med": 13, "loss": 0}, {"med": 13, "loss": 3.4})
assert w[0] == "Regular" and "solo con la conexión cargada" in w[2]
print("OK t_1270 b")
