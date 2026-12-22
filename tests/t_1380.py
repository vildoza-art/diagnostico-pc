import runpy, os
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
who = m["spike_who"]
assert who({"worst": 83, "w_cpu": 83, "w_gpu": 2})[0] == "juego"
assert who({"worst": 80, "w_cpu": 10, "w_gpu": 75})[0] == "gpu"
assert who({"worst": 80, "w_cpu": 10, "w_gpu": 8})[0] == "otro"
assert who({"worst": 80, "w_cpu": None, "w_gpu": 8}) == (None, "")
pat = m["spike_pattern"]
E = lambda ts: [{"start": t, "notable": True} for t in ts]
assert pat(E([0, 1, 2])) is None
p_ = pat(E([0, 30, 60.5, 90, 119.8, 150]))
assert p_["kind"] == "ritmo" and 29 < p_["every"] < 31
p_ = pat(E([0, 3, 6, 9, 200, 204, 207, 400, 403, 406]))
assert p_["kind"] == "rachas" and p_["big_n"] >= 3 and p_["calm_s"] > 150, p_
p_ = pat(E([0, 40, 130, 135, 260, 330, 345, 500]))
assert p_["kind"] == "sueltas", p_
fp = {"spike_episodes": [dict(e, who="juego") for e in E([0, 3, 6, 9, 200, 204, 207, 400, 403, 406])]}
fp["spike_pattern"] = pat(fp["spike_episodes"])
t_, main = m["spike_summary"](fp)
assert main == "juego" and "10 de 10" in t_ and "rachas" in t_
# los consejos: tirones del propio juego con disco y memoria tranquilos → no culpar a la PC
fp.update(spike_rate_after=1.5, notable_episodes=10, sysplay={"ctx_count": {"nada": 10}, "lat_p95": 0.4, "disk_letter": "E:"})
R = m["fps_recommendations"](fp, {})
assert any("sombreadores" in r and "no una falla de tu PC" in r and "Cómo bajarlos" in r for r in R), R
assert not any("compilación de sombreadores o el propio juego" in r for r in R), R
print("OK t_1380")
