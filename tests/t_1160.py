import os, tempfile, datetime, time
from importlib.machinery import SourceFileLoader
d = SourceFileLoader("d", "diagnostico_bios.pyw").load_module()
root = tempfile.mkdtemp(); cc = os.path.join(root, "CoreCycler-v0.10.0.0"); logs = os.path.join(cc, "logs"); os.makedirs(logs)
open(os.path.join(cc, "script-corecycler.ps1"), "w").close()
HEAD = """--------------------------------------------------------------------------------
┤ CoreCycler v0.10.0.0 started at 2026-11-25 23:50:00 ├
Stress test program: ...... PRIME95
Selected test mode: ....... SSE
Runtime per core: ......... 6 MINUTES
# Skip a core that has thrown an error in the following iterations
skipCoreOnError = 1
"""
# 1) terminó con error en Core 2, cruzando la medianoche
A = HEAD + """23:50:05 - Iteration 1
23:50:06 - Set to Core 0 (CPU 0, 1)
           Test completed in 0h 06m 00s
23:56:06 - Set to Core 2 (CPU 4, 5)
ERROR: 23:58:31
ERROR: There has been an error while running PRIME95!
ERROR: At Core 2 (CPU 4)
ERROR MESSAGE: FATAL ERROR: Rounding was 0.5, expected less than 0.4
00:00:10 - Set to Core 3 (CPU 6, 7)
           Test completed in 0h 06m 00s
Run time:     0h 16m 05s
The following core has thrown an error: 
 - 2
"""
pa = os.path.join(logs, "CoreCycler_2026-11-25_23-50-00_PRIME95_SSE.log"); open(pa, "w", encoding="utf-8").write(A)
r = d.parse_corecycler_log(pa, now=time.time() + 9999)
assert r["finished"] and r["program"] == "PRIME95" and r["mode"] == "SSE" and r["runtime"] == "6 MINUTES", r
assert r["cores"][2]["errors"] and r["cores"][2]["errors"][0]["dt"] == datetime.datetime(2026, 11, 25, 23, 58, 31)
assert r["cores"][3]["ok"] == 1 and r["last_dt"].day == 26, r["last_dt"]       # pasó la medianoche
F = d.corecycler_findings(r, None, d.parse_co_values("-10 -5 -15 -5 -15 -10"))
crit = [f for f in F if f[0] == d.CRIT]
assert len(crit) == 1 and "Core 2" in crit[0][1] and "de -15 a -12" in crit[0][3], F
assert "Rounding" in crit[0][2]
F2 = d.corecycler_findings(r, None, [])
assert "entre 3 y 5 puntos" in [f for f in F2 if f[0] == d.CRIT][0][3]
# 2) cortado + reinicio inesperado de Windows
B = HEAD + "01:00:00 - Set to Core 4 (CPU 8, 9)\n"
pb = os.path.join(logs, "CoreCycler_2026-11-26_01-00-00_PRIME95_SSE.log"); open(pb, "w", encoding="utf-8").write(B)
end = datetime.datetime(2026, 11, 26, 1, 3, 0); os.utime(pb, (end.timestamp(), end.timestamp()))
rb = d.parse_corecycler_log(pb, now=end.timestamp() + 3600)
assert not rb["finished"] and rb["last_core"] == 4 and not rb["running"]
ev = {"kp41": [{"t": "2026-11-26T01:05:40"}]}
Fb = d.corecycler_findings(rb, ev, [])
assert any(f[0] == d.CRIT and "reinició probando Core 4" in f[1] for f in Fb), Fb
Fc = d.corecycler_findings(rb, {"kp41": []}, [])
assert any("prueba cortada" in f[1] for f in Fc), Fc
# 3) sigue corriendo
assert d.parse_corecycler_log(pb, now=end.timestamp() + 30)["running"]
# 4) limpio y terminado, corto -> OK con consejo de más horas
C = HEAD + "02:00:00 - Set to Core 0 (CPU 0, 1)\n Test completed in 0h 06m 00s\n02:06:00 - Set to Core 1 (CPU 2, 3)\n Test completed in 0h 06m 00s\nRun time: 0h 12m\nNo core has thrown an error\n"
pc = os.path.join(logs, "CoreCycler_2026-11-26_02-00-00_PRIME95_SSE.log"); open(pc, "w", encoding="utf-8").write(C)
_e = datetime.datetime(2026, 11, 26, 2, 12).timestamp(); os.utime(pc, (_e, _e))
rc = d.parse_corecycler_log(pc, now=time.time() + 9999)
Fd = d.corecycler_findings(rc, None, [])
assert rc["finished"] and Fd[0][0] == d.OK and "2 núcleo(s)" in Fd[0][2] and "varias horas" in Fd[0][3], Fd
# 5) carpeta: más nuevo, detección por carpeta o por logs, sin registros
t0 = time.time()
for i, pth in enumerate((pa, pb, pc)):
    os.utime(pth, (t0 - 3000 + i * 1000, t0 - 3000 + i * 1000))
assert d.latest_corecycler_log(cc) == pc and d.latest_corecycler_log(logs) == pc
os.utime(pc, (t0 - 20 * 86400, t0 - 20 * 86400))
assert d.latest_corecycler_log(cc) == pb                       # más viejo que 14 días: no cuenta
assert d.corecycler_findings(None, folder="X")[0][0] == d.INFO
assert d.parse_co_values("−10, -5 -15") == [-10, -5, -15] and d.parse_co_values("hola") == [] and d.parse_co_values("-99") == []
# 6) dentro del análisis: el error de CoreCycler hace el veredicto NO ESTABLE
v, FF = d.analyze({"ram": [], "cpu": {}}, {"whea": [], "kp41": []}, None,
                  {"cc_on": True, "cc": r, "co_values": [-10, -5, -15], "sensors_ok": True})
assert v.startswith("NO ESTABLE"), v
print("OK t_1160")
h = tempfile.mkdtemp(); os.makedirs(os.path.join(h, "Downloads", "CoreCycler-v0.10.0.0", "logs"))
os.environ["HOME"] = h
assert d.find_corecycler_dir() == os.path.join(h, "Downloads", "CoreCycler-v0.10.0.0"), d.find_corecycler_dir()
print("OK búsqueda automática")
