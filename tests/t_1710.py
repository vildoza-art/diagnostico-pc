# 1.71.0: Red, en qué tramo está el problema
import os, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
F = lambda med, jit=1, loss=0, n=40: {"med": med, "jit": jit, "loss": loss, "n": n}
def R(gw=F(1, n=20), idle=F(9), down=F(12), up=F(22), sp="ok"):
    return {"gw": "192.168.88.1", "gw_stats": gw, "phases": {"idle": idle, "down": down, "up": up}, "mbps": {"down": 290, "up": 48},
            "grade": d.net_grade(idle, down, up), "region": {"med": 31, "niv": sp} if sp else None}
t = lambda r: d.red_veredicto(r)[0]
assert d.red_tramos(R()) == {"casa": "ok", "prov": "ok", "sp": "ok"} and t(R()) == "Todo el camino anda bien"
assert t(None).startswith("Todavía no") and d.red_tramos(None) == {"casa": None, "prov": None, "sp": None}
r = R(gw=F(4, loss=15, n=20), idle=F(12, loss=15))            # se pierde en casa: el proveedor no tiene la culpa
assert d.red_tramos(r)["casa"] == "bad" and d.red_tramos(r)["prov"] == "ok" and "tu casa" in t(r)
r = R(idle=F(12, loss=15)); assert d.red_tramos(r)["prov"] == "bad" and "proveedor" in t(r)
r = R(idle=F(9, loss=2.5)); assert t(r) == "Todo el camino anda bien"      # 1 ping suelto de 40 no cuenta
r = R(idle=F(None, None, 100), down=F(None), up=F(None), sp=None); assert t(r) == "No hay internet" and d.red_tramos(r)["prov"] == "bad"
r = R(up=F(140)); assert "alguien usa internet" in t(r)
r = R(sp="warn"); assert "San Pablo" in t(r)
r = R(gw=None); assert d.red_tramos(r)["casa"] is None and t(r) == "Todo el camino anda bien"      # router que no contesta
r = R(gw=F(22, jit=12, n=20), idle=F(31, jit=14)); assert d.red_tramos(r) == {"casa": "warn", "prov": "ok", "sp": "ok"}
for w in (420, 586, 1016, 1637):
    E = d.red_escena(w); a = d.red_paisaje(w, d.red_tramos(r), wifi=w == 586)
    assert a[0] == w and a[1] == E["h"] and len(a[2]) == w * E["h"] * 4 and E["sp"][-1][0] < w
print("OK t_1710")
