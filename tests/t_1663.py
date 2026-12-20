# 1.66.3: si el bucle de la ventana termina sin close(), se anota y sigue (hasta 3 veces)
import os, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
logs = []
d.log_event = lambda *a, **k: logs.append(a)
class R:
    n = 0
    def mainloop(s): s.n += 1
    def winfo_exists(s): return True
r = R(); d.CIERRE["pedido"] = False
d.bucle_ventana(r)
assert r.n == 4 and len(logs) == 3 and "cerrar solo" in logs[0][1], (r.n, logs)
class R2(R):
    def mainloop(s):
        s.n += 1
        if s.n == 2: d.CIERRE["pedido"] = True     # en la segunda vuelta el usuario tocó Salir
r2 = R2(); d.CIERRE["pedido"] = False; logs.clear()
d.bucle_ventana(r2)
assert r2.n == 2 and len(logs) == 1
d.CIERRE["pedido"] = True; r3 = R(); logs.clear(); d.bucle_ventana(r3)
assert r3.n == 1 and not logs                        # cierre normal: nada que anotar
print("OK t_1663")
