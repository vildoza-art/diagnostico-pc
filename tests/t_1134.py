from importlib.machinery import SourceFileLoader
d=SourceFileLoader("d","diagnostico_bios.pyw").load_module()
fp={"share":{"gpu":45,"cpu":33,"tope":22},"display":{"hz":165},"target":165,"avg_fps":164.2,"below_target_pct":4,
    "events":[{"min_fps":138,"cause":"cpu"}]}
R=d.fps_recommendations(fp,{})
print(R)
assert not any("procesador" in r or "CPU" in r for r in R), R
assert any("está bien así" in r for r in R), R
# sesión con problemas reales sigue aconsejando
fp2=dict(fp,below_target_pct=35,avg_fps=120,events=[{"min_fps":90,"cause":"cpu"}]*4,share={"cpu":60,"gpu":20,"tope":0})
R2=d.fps_recommendations(fp2,{})
assert any("procesador" in r for r in R2), R2
# tope 60 fijo en pantalla 165: consejo viejo
fp3=dict(fp,target=60,avg_fps=60,below_target_pct=1,events=[])
assert any("podés subirla" in r for r in d.fps_recommendations(fp3,{}))
print("OK t_1134")
