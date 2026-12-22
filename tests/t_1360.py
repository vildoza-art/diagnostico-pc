import runpy, os, json, tempfile, datetime
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
G = m["gpu_driver_check"].__globals__
D = datetime.date
chk = m["gpu_driver_check"]
assert chk([{"name": "AMD Radeon RX 9070 XT", "date": D(2026, 3, 4), "version": "1"}], today=D(2026, 11, 28))["kind"] == "old"
r = chk([{"name": "AMD Radeon(TM) Graphics", "date": D(2024, 1, 1), "version": "0"},
         {"name": "NVIDIA GeForce RTX 4060 Laptop GPU", "date": D(2026, 1, 1), "version": "2"}], today=D(2026, 11, 28))
assert r["kind"] == "old" and "nvidia" in r["url"] and r["days"] > 300
assert chk([{"name": "AMD Radeon RX 9070 XT", "date": D(2026, 10, 1), "version": "1"}], today=D(2026, 11, 28)) is None
assert chk([{"name": "Microsoft Basic Display Adapter", "date": None, "version": ""}])["kind"] == "basic"
assert chk([{"name": "Intel(R) UHD Graphics 620", "date": D(2020, 1, 1), "version": ""}]) is None   # solo integrada
assert chk([]) is None
gl = m["game_label"]
assert gl("SparkingZERO-Win64-Shipping.exe") == "DRAGON BALL: Sparking! ZERO" and gl("eFootball.exe") == "eFootball" and gl("gta5.exe") == "Grand Theft Auto V"
assert gl("FortniteClient-Win64-Shipping.exe") == "Fortnite" and gl("OtroJuego-Win64-Shipping.exe") == "OtroJuego"
s = lambda g, gm, low, nt, play=1200: ("x", {"game": g, "game_mode": gm, "low1_fps": low, "notable_episodes": nt, "play_duration": play})
c = m["gm_compare"]("e", [s("e", True, 56, 1), s("e", False, 49, 5), s("e", False, 51, 3), s("o", True, 1, 99)])
assert c["with"]["n"] == 1 and c["without"]["n"] == 2 and abs(c["without"]["trabas10"] - 2.0) < 1e-9
assert "te ayuda" in m["gm_compare_text"](c)
assert m["gm_compare"]("e", [s("e", False, 50, 1)]) is None and m["gm_compare_text"](None) == ""
c2 = m["gm_compare"]("e", [s("e", True, 50, 2), s("e", False, 50, 2)])
assert "no se nota" in m["gm_compare_text"](c2)
c3 = m["gm_compare"]("e", [s("e", True, 40, 6), s("e", False, 50, 2)])
assert "no ayudó" in m["gm_compare_text"](c3)
# sesiones recientes + el resumen guarda si estaba el modo juego
tmp = tempfile.mkdtemp(); G["DATA_ROOT"] = tmp
G["gm_state_load"] = lambda: {"on": True}
sd = os.path.join(tmp, "sesiones", "20261128_190000_e.exe"); os.makedirs(sd)
m["save_session"](sd, {"game": "e.exe", "avg_fps": 60, "play_duration": 300, "events": [], "spikes": []})
assert json.load(open(os.path.join(sd, "resumen.json")))["game_mode"] is True
assert [x[1]["game"] for x in m["recent_sessions"]()] == ["e.exe"]
assert m["_norm_hz"](59) == 60 and m["_norm_hz"](143) == 144 and m["_norm_hz"](0) is None and m["_norm_hz"](100) == 100
assert m["monitor_hz_check"]() == []          # fuera de Windows: nada
print("OK t_1360")
txt = open(os.path.join(os.path.dirname(__file__), "informe_muestra.txt"), encoding="utf-8").read()
v, it, nok = m["report_summary"](txt)
assert v.startswith("SIN ERRORES") and nok == 11 and [x[1] for x in it if x[0] == "AVISO"][0].startswith("RAM por debajo")
assert it[2][3].startswith("Revisá en el BIOS")
g = m["sessions_by_game"]([("a", {"game": "e"}), ("b", {"game": "s"}), ("c", {"game": "e", "low1_fps": 5}), ("d", {"game": "e"})])
assert g[0][0] == "a" and g[0][2] == 3 and g[0][3]["low1_fps"] == 5 and g[1][2] == 1 and g[1][3] is None
print("OK t_1370")
