import runpy, os, types
d = types.SimpleNamespace(**runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x"))
si = {"disks": [{"Id": 0, "Media": "SSD"}, {"Id": 1, "Media": "SSD"}, {"Id": 2, "Media": "HDD"}],
      "vols": [{"L": "C", "Disk": 0}, {"L": "E", "Disk": 1}, {"L": "F", "Disk": 2}]}
assert d.game_disk_media("E:", si) == "SSD" and d.game_disk_media("F:", si) == "HDD" and d.game_disk_media("Z:", si) is None
def rec(letter, lat):
    fp = {"spike_episodes": [{"start": 0, "end": 0, "n": 1, "worst": 60, "notable": True}] * 5, "spike_rate_after": 1.5,
          "sysplay": {"disk_letter": letter, "lat_p95": lat}}
    return " ".join(d.fps_recommendations(fp, si))
assert "esté en un SSD" not in rec("E:", 0.4) and "respondió bien" in rec("E:", 0.4)
assert "disco rígido" in rec("F:", 0.4)
assert "esté en un SSD" in rec("E:", 40) and "esté en un SSD" in rec(None, None)
print("OK t_1211")
