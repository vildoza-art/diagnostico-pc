import importlib.machinery, importlib.util, random
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
random.seed(3)
t0 = 1795921700.0; ts = []; t = t0; gaps_at = [t0 + 200, t0 + 400, t0 + 600]
while t < t0 + 900:
    ts += [t, t + 0.0001]                              # pktmon: el mismo paquete dos veces
    t += 1 / 63.0 + random.uniform(-0.002, 0.002)
    if gaps_at and t >= gaps_at[0]: t += 0.3; gaps_at.pop(0)
st = d._gaps_stats(sorted(ts))
assert 60 < st["rate"] < 66 and st["gaps"] == 3 and len(st["gap_at"]) == 3 and st["jit_p95"] < 5, st
p = dict(st, ip="1.2.3.4", port=1, proc="x.exe", ping_med=None, ping_p95=None, ping_loss=None, geo={"server": True})
q = d.match_net_in_play(p, [[int(t0 + 395), int(t0 + 405), "carga"]])
assert q["gaps"] == 2 and q["gaps_out"] == 1 and len(q["gap_times"]) == 2
F = d.match_net_lines({"peers": [p]}, None, [[int(t0 + 395), int(t0 + 405), "carga"]])
assert "en plena partida" in F[0][2] and "no cuentan" in F[0][2] and "unos 63 por segundo" in F[0][2], F
old = dict(p); old.pop("gap_at")
assert "pueden incluir" in d.match_net_lines({"peers": [old]})[0][2]
print("OK t_1421")
