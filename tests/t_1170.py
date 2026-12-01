from importlib.machinery import SourceFileLoader
d = SourceFileLoader("d", "diagnostico_bios.pyw").load_module()
# sesión BF6 con Discord encima (datos reales del 25/11 22:53): compuesto + Discord 13700 cuadros en 565 s
fp = {"game": "bf6.exe", "per_app": {"bf6.exe": 102661, "Discord.exe": 13700, "EACefSubProcess.exe": 377, "claude.exe": 284},
      "play_duration": 565.3, "present_mode": ["Composed: Flip", 100.0], "display": {"hz": 165, "w": 1920, "h": 1080},
      "target": 165, "avg_fps": 181.6, "below_target_pct": 26, "share": {"gpu": 81, "cpu": 19, "tope": 0}, "events": []}
cov = d.covering_apps(fp)
assert [a for a, _ in cov] == ["Discord.exe"], cov
R = d.fps_recommendations(fp, {})
assert any("Discord.exe = Discord" in r and "Independent Flip" in r for r in R), R
# misma sesión sin overlay (Independent Flip): no se nombra a nadie
fp2 = dict(fp, present_mode=["Hardware: Independent Flip", 95.0], per_app={"bf6.exe": 1, "Discord.exe": 1829})
assert not any("dibujando encima" in r for r in d.fps_recommendations(fp2, {}))
# tope: FPS por segundo entre ~140 y ~210 sin tope -> aviso; con tope del juego -> nada
import random; random.seed(1)
ps = [[1000 + i, random.choice([145, 150, 160, 170, 185, 195, 205, 210])] for i in range(600)]
fp3 = dict(fp2, per_sec=ps, avg_fps=162, out_ranges=[])
sw = d.uncapped_swing(fp3, 165)
assert sw and sw[0] <= 150 and sw[1] >= 205, sw
assert any(r.startswith("Sin tope de FPS") and "tope de 160" in r for r in d.fps_recommendations(fp3, {}))
assert d.uncapped_swing(dict(fp3, share={"tope": 30}), 165) is None
flat = dict(fp3, per_sec=[[1000 + i, 164 + (i % 3)] for i in range(600)])
assert d.uncapped_swing(flat, 165) is None
print("OK t_1170")
fp4 = dict(fp, hud_cover_pct=100.0, per_app={"bf6.exe": 1, "EACefSubProcess.exe": 4688})
r4 = [r for r in d.fps_recommendations(fp4, {}) if "compuesto" in r][0]
assert "indicador de colores de este programa" in r4 and "EA" in r4, r4
print("OK fijo")
