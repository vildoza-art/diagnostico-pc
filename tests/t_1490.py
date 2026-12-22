import importlib.machinery, importlib.util, sys
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
sys.excepthook = sys.__excepthook__
eps = [{"start": i * 100, "end": i * 100, "n": 1, "worst": 120, "worst_t": i * 100, "notable": True, "who": "juego",
        "cause": "x"} for i in range(139)]
fp = {"game": "RDR2.exe", "avg_fps": 147, "display": {"hz": 60, "w": 3840, "h": 2160, "fullscreen": True}, "share": {"gpu": 85, "cpu": 15, "tope": 0.2},
      "notable_episodes": 139, "spike_rate_after": 0.6, "spike_episodes": eps, "target": 60, "events": [],
      "spike_pattern": {"kind": "rachas", "groups": 23, "big_n": 11, "big_s": 82, "calm_s": 3600, "n": 139},
      "per_app": {"SocialClubHelper.exe": 723845}, "play_duration": 14066,
      "sysplay": {"ctx_count": {"vram": 125, "nada": 11, "carga": 3}, "vram_max_mb": 16018, "vram_total_mb": 16304,
                  "vram_pct_max": 98.2, "vram_start_mb": 8400, "vram_minutes": 240}}
assert d.spikes_significant(fp)
fx = d.trabas_fixes(fp)
for f in fx: print("-", f[:150])
assert "memoria de video llena" in fx[0] and "125" in fx[0]
assert any("tope de 60 FPS" in f for f in fx) and any("rachas" in f for f in fx) and any("sombreadores" in f for f in fx)
L = dict((n, l) for n, l, _w in d.status_lights(fp, []))
assert L["Tirones"] == 1, L
R = d.fps_recommendations(fp)
assert sum("memoria de video" in r for r in R) == 1 and sum("tope" in r.lower() for r in R) == 1, R
small = dict(fp, notable_episodes=2, spike_rate_after=0.1)
assert not d.spikes_significant(small) and dict((n, l) for n, l, _w in d.status_lights(small, []))["Tirones"] == 0
other = dict(fp, spike_episodes=[dict(e, who="otro") for e in eps], sysplay={"ctx_count": {}},
             per_app={"Discord.exe": 200000, "SocialClubHelper.exe": 723845})
fo = d.trabas_fixes(other)
assert "overlays que estaban activos" in fo[0] and "SocialClubHelper" in fo[0], fo[0]
print("OK t_1490")
