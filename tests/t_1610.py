# 1.61.0: panel para tablet, red separada en router e internet (promedio, variación, pérdida y dónde está el problema)
import runpy, os, sys, json, socket, urllib.request, collections
P = os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw")
m = runpy.run_path(P, run_name="x")
sys.excepthook = sys.__excepthook__
st, res = m["_panel_stats"], m["panel_red_resumen"]
D = collections.deque

# estadísticas
assert st(D()) == (None, None, None)
assert st(D([10, 20, 10, 20])) == (15.0, 10.0, 0.0)
assert st(D([10, -1, 10, -1])) == (10.0, 0.0, 50.0)
assert st(D([-1, -1])) == (None, None, 100.0)

# veredictos
r = res(D([1, 1, 1, 1, 1]), D([10, 11, 10, 12, 10]), "192.168.5.1")
assert r["veredicto"] == "estable" and r["router"] == 1.0 and r["inet_prom"] == 10.6, r
r = res(D([1, 1, 1, 1, 1]), D([8, 24, 18, 38, 12]), "192.168.5.1")      # lo que se vio en la tablet
assert r["veredicto"] == "proveedor" and r["inet_jit"] > 8, r
r = res(D([1, 9, 1, 12, 1]), D([8, 24, 18, 38, 12]), "192.168.5.1")       # el router ya varía: es la casa
assert r["veredicto"] == "casa", r
r = res(D([1, -1, 1, 1, 1]), D([10, 10, 10, 10, 10]), "192.168.5.1")      # se pierde un ping al router
assert r["veredicto"] == "casa", r
r = res(D(), D([10, 10, 10, 10, 10, 10]), None)                             # sin router conocido: solo internet
assert r["veredicto"] == "estable" and r["router"] is None, r
assert res(D([1]), D([10, 10]), "x")["veredicto"] == "midiendo"

# PanelMetricas con un ping simulado: una medición por pedido como mucho por segundo, y se cierra al detener
class FakeNet:
    cerrado = False
    def __init__(self):
        self.gw, self.inet, self.n = "192.168.5.1", "1.1.1.1", 0
    def ping(self, ip, timeout_ms=1000):
        self.n += 1
        return 1.0 if ip == self.gw else 15.0
    def stop(self):
        FakeNet.cerrado = True
g = m["PanelMetricas"].__init__.__globals__
g["NetSampler"], g["IS_WINDOWS"] = FakeNet, True
pm = m["PanelMetricas"]()
lat, red = pm._red()
assert lat == 15.0 and red["router"] == 1.0 and red["muestras"] == 1, (lat, red)
lat2, red2 = pm._red()                     # enseguida: no vuelve a medir
assert pm._net.n == 2 and red2["muestras"] == 1
pm._net_t -= 1.0
pm._red()
assert pm._net.n == 4 and len(pm._pi) == 2
pm.cerrar()
assert FakeNet.cerrado and pm._net is None and not pm._pi

# sin el ping de Windows (falla al prepararlo): vuelve a la medición simple, sin romperse
class Roto:
    def __init__(self):
        raise OSError("sin iphlpapi")
g["NetSampler"] = Roto
pm2 = m["PanelMetricas"]()
pm2._latencia = lambda: 22.0
lat3, red3 = pm2._red()
assert lat3 == 22.0 and red3 == {"router": None} and pm2._net_ok is False

# la página muestra el veredicto y los datos del router
html = m["PANEL_PAGINA"]
assert all(x in html for x in ('id="red_ver"', 'id="red_s2"', "VAR&Iacute;A EL PROVEEDOR", "VAR&Iacute;A EN TU CASA", "rd.router"))

# de punta a punta por el servidor (con el ping simulado)
g["NetSampler"] = FakeNet
m["read_hwinfo_buffer"] = lambda: (None, "sin HWiNFO")
m["PanelMetricas"]._cpu = lambda self: None          # en Linux no hay contadores de Windows
m["PanelMetricas"]._ram = lambda self: None
s_ = socket.socket(); s_.bind(("127.0.0.1", 0)); puerto = s_.getsockname()[1]; s_.close()
srv = m["PanelServidor"](); srv.iniciar(puerto)
d = json.loads(urllib.request.urlopen("http://127.0.0.1:%d/datos" % puerto, timeout=5).read())
assert d["lat"] == 15.0 and d["red"]["router"] == 1.0 and d["red"]["gw"] == "192.168.5.1", d
FakeNet.cerrado = False
srv.detener()
assert FakeNet.cerrado, "al detener el panel se debe cerrar el ping"
print("OK t_1610")
