# 1.62.1: antes de medir la conexión se apaga una captura de pktmon que haya quedado prendida
import os, io, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
m = d.__dict__
calls = []
def fake_pktmon(*a, timeout=20):
    calls.append(a)
    if a[:2] == ("filter", "list"):
        return 0, ""
    if a == ("stop",):
        return 0, "Se detuvo la supervisión."
    return 0, ""
class P:
    def __init__(self, *a, **k):
        calls.append(("popen",) + tuple(a[0][1:2])); self.stdout = io.BytesIO(b"")
    def wait(self, timeout=None): return 0
    def kill(self): pass
m["mn_available"] = lambda: (True, "")
m["_pktmon"] = fake_pktmon
m["subprocess"].Popen = P
m["DATA_ROOT"] = None
mn = m["MatchNet"]()
mn._local_ips = lambda: set()
assert mn.start(), mn.error
i_stop = calls.index(("stop",)); i_pop = [i for i, c in enumerate(calls) if c[0] == "popen"][0]
assert i_stop < i_pop, calls
os._exit(0) if print("OK t_1621") is None else None
