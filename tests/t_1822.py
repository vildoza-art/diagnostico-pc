# 1.82.2: red. El servidor que baja el ritmo no es un corte; una conexión lenta no se califica; un ping suelto no avisa
import importlib.machinery, importlib.util
l = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
s = importlib.util.spec_from_loader("diag", l); d = importlib.util.module_from_spec(s); l.exec_module(d)
def flujo(rate, seg, quita=(), lento=()):
    ts = [1000 + i / rate for i in range(int(rate * seg))]
    ts = [t for t in ts if not any(a <= t < b for a, b in quita) and not any(a <= t < b for a, b in lento)]
    for a, b in lento: ts += [a + .4 * i for i in range(int((b - a) / .4))]
    return {"in": sorted(ts), "out": len(ts)}
def linea(f, proc="bf6.exe"):
    r = d.match_net_analyze({(50000, "15.0.0.1", 21000): f}, {50000: proc}, "bf6.exe"); return d.match_net_lines(r)[0]
x = linea(flujo(60, 400)); assert x[0] == "OK" and "sin cortes" in x[2]
x = linea(flujo(60, 400, lento=[(1100, 1104)])); assert x[0] == "OK" and "sin cortes" in x[2] and "una vez el servidor bajó" in x[2], x
x = linea(flujo(60, 400, quita=[(1100, 1102.5)])); assert x[0] == "AVISO" and "1 corte(s)" in x[2], x          # un corte de verdad sigue avisando
x = linea(flujo(60, 400, quita=[(1100 + 20 * i, 1100.5 + 20 * i) for i in range(12)])); assert x[0] == "AVISO", x
x = linea(flujo(7, 230, quita=[(1100, 1102.5)])); assert x[0] == "INFO" and "No se califica" in x[2], x
x = linea(flujo(52.7, 457), "steam.exe"); assert x[0] == "OK" and "53 por segundo" in x[2], x                 # partida por la red de Steam
def red(vals):
    H = d.HudState(95); t = 0; out = []
    for v in [11.0] * 30 + vals: t += 1; out.append(H.levels(None, None, None, [t, 1.0, v], 0.0, t)["Red"])
    return out[30:]
assert red([-1] + [11.0] * 5) == [0] * 6 and red([52.0, 11.0, 11.0]) == [0, 0, 0]
assert red([60.0, 58.0])[1] == 1 and red([150.0])[0] == 1 and red([-1, 11.0, -1])[2] == 2
print("OK t_1822")
