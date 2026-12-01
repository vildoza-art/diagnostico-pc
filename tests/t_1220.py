import runpy, os, types
d = types.SimpleNamespace(**runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x"))
now = 1_800_000_000
G = 2 ** 30
procs = [{"N": "chrome", "I": i, "W": int(0.25 * G), "P": int(0.2 * G), "S": now - 7200 - i} for i in range(12)]
procs += [{"N": "steamwebhelper", "I": 100, "W": int(0.5 * G), "P": int(0.4 * G), "S": now - 3600},
          {"N": "steam", "I": 101, "W": int(0.3 * G), "P": int(0.2 * G), "S": None},
          {"N": "pythonw", "I": 555, "W": 80 * 2 ** 20, "P": 60 * 2 ** 20, "S": now - 60},
          {"N": "Idle", "I": 0, "W": 0, "P": 0, "S": None}]
data = {"when": now, "uptime_s": 6 * 86400 + 4 * 3600, "fast_startup": True,
        "ram": {"total_mb": 31892, "used_mb": 12700, "commit_mb": 19000, "commit_limit_mb": 37000},
        "disks": [{"letter": "C:", "total_gb": 998, "free_gb": 137}, {"letter": "E:", "total_gb": 240, "free_gb": 120}],
        "procs": procs, "startup": [("a", True)] * 9 + [("b", False)] * 3, "errors": []}
r = d.pcm_analyze(data, None, 555)
t = {x[0]: x for x in r["tiles"]}
assert t["Sin reiniciar hace"][1] == "6 d 4 h" and t["Sin reiniciar hace"][3] == "warn"
assert t["RAM en uso"][3] == "ok" and t["Libre en C:"][3] == "warn" and t["Arrancan con Windows"][1] == "9"
names = [x[0] for x in r["rows"]]
assert names[0] == "Google Chrome (12 procesos)" and any(n.startswith("Steam (2") for n in names) and "Este programa" in names
assert "abierto hace 2 h" in r["rows"][0][2]
adv = " ".join(r["advice"])
assert "Reiniciar" in adv and "inicio rápido" in adv and "En C:" in adv and "E:" not in adv
# segunda lectura: Chrome creció 2.4 GB privados
procs2 = [dict(p) for p in procs]
for p in procs2:
    if p["N"] == "chrome":
        p["P"] += int(0.2 * G)
r2 = d.pcm_analyze(dict(data, procs=procs2, uptime_s=3600, disks=data["disks"][1:]), r["groups"], 555)
assert r2["rows"][0][2].startswith("▲ creció 2.4 GB"), r2["rows"][0]
assert any("Google Chrome fue sumando" in a for a in r2["advice"]) and r2["rows"][1][2] == "estable"
r3 = d.pcm_analyze(dict(data, uptime_s=3600, disks=data["disks"][1:]), r["groups"], 555)
assert r3["advice"] == ["Todo en orden: no hace falta hacer nada."], r3["advice"]
# datos faltantes: no se rompe
r4 = d.pcm_analyze({"when": now, "errors": ["x"]})
assert len(r4["tiles"]) == 4 and r4["advice"] == ["x"]
assert d.pcm_collect()["errors"]          # fuera de Windows avisa en vez de fallar
print("OK t_1220")
