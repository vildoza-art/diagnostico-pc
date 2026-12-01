import runpy, os, types, threading
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
G = m["refresh_run"].__globals__
calls = []
class R:
    def __init__(s, rc=0): s.returncode = rc
G["refresh_find_hung"] = lambda: [{"I": 11, "N": "juego"}, {"I": 22, "N": "chrome"}]
def fake_run(cmd, **kw):
    calls.append(cmd); return R(0)
G["subprocess"] = types.SimpleNamespace(run=fake_run, Popen=lambda *a, **k: None, DEVNULL=None)
def fake_ps(script, timeout=0):
    calls.append(script)
    if "w32tm" in script: return True, "ok\n"
    if "WSearch" in script: return True, "ok\n"
    return True, "1\n"
G["run_ps"] = fake_ps
G["refresh_purge_standby"] = lambda: calls.append("standby")
G["refresh_gpu_reset"] = lambda: calls.append("gpu")
G["refresh_explorer"] = lambda: (calls.append("explorer"), "volvió solo")[1]
G["ram_trim"] = lambda extra_skip=(), cancel=None: (calls.append("ram"), {"before": 11000, "after": 6900, "n": 80, "skipped": 3})[1]
G["clean_scan"] = lambda tg, adm, cancel=None: {t["key"]: {"bytes": 5 * 2 ** 20, "files": 3, "blocked": None} for t in tg}
G["clean_run"] = lambda tg, keys, sc, cancel=None: {"freed": 10 * 2 ** 20, "skipped": 0, "per": {}}
G["time"] = types.SimpleNamespace(sleep=lambda s: None, time=__import__("time").time, strftime=__import__("time").strftime)
steps = []
allk = [s[0] for s in m["REFRESH_STEPS"]]
r = m["refresh_run"](allk, [11, 33], True, False, None, lambda *a: steps.append(a))
assert all(v[0] == "ok" for v in r.values()), r
assert ["taskkill", "/F", "/PID", "11"] in calls and ["taskkill", "/F", "/PID", "33"] not in calls   # 33 ya respondía
assert r["hung"][1] == "1 cerrado(s)" and r["temp"][1] == "10 MB liberados" and r["explorer"][1] == "volvió solo"
assert list(r) == allk                                         # en el orden de la lista
assert calls.index("explorer") == len(calls) - 1               # el Explorador va último
n_ = len(allk)
assert steps[0][:4] == (0, n_, "hung", "run") and steps[-1][:4] == (n_, n_, "explorer", "ok")
assert r["ram"] == ("ok", "4.0 GB liberados") and r["time"][0] == "ok" and r["net"] == ("ok", "conexión renovada")
assert r["search"][0] == "ok" and calls.index("ram") < calls.index("standby")
assert r["bt"] == ("ok", "servicio y adaptador reiniciados")
# sin administrador: se omiten los que lo necesitan; con juego abierto, el de video se omite
calls.clear()
r2 = m["refresh_run"](["standby", "audio", "gpu", "dns", "ram"], [], False, True)
assert r2["ram"] == ("skip", "estás midiendo un juego")
assert r2["standby"] == ("skip", "necesita administrador") and r2["audio"][0] == "skip"
assert r2["gpu"] == ("skip", "estás midiendo un juego") and r2["dns"][0] == "ok" and "gpu" not in calls
# un paso que falla no frena a los demás
def boom(): raise OSError("rechazado")
G["refresh_purge_standby"] = boom
r3 = m["refresh_run"](["standby", "dns"], [], True)
assert r3["standby"][0] == "error" and "rechazado" in r3["standby"][1] and r3["dns"][0] == "ok"
# sin colgados
G["refresh_find_hung"] = lambda: []
assert m["refresh_run"](["hung"], [5], True)["hung"] == ("skip", "no había programas colgados")
ev = threading.Event(); ev.set()
try:
    m["refresh_run"](["dns"], [], True, cancel=ev); raise SystemExit("no canceló")
except m["Cancelled"]:
    pass
G["run_ps"] = lambda script, timeout=0: (True, "0\n")
assert m["refresh_run"](["bt"], [], True)["bt"] == ("ok", "servicio reiniciado (no se encontró el adaptador)")
G["run_ps"] = lambda script, timeout=0: (False, "Acceso denegado")
assert m["refresh_run"](["bt"], [], True)["bt"] == ("error", "Acceso denegado")
assert m["refresh_run"](["bt"], [], False)["bt"] == ("skip", "necesita administrador")
G["run_ps"] = lambda script, timeout=0: (True, "desactivado\n")
assert m["refresh_run"](["time", "search"], [], True)["search"][0] == "skip"
G["run_ps"] = lambda script, timeout=0: (True, "fallo\n")
assert m["refresh_run"](["time"], [], True)["time"][0] == "error"
print("OK t_1260")
