# 1.84.0: cuadros legibles en vivo (la captura va a un archivo nuestro), indicador callado en cargas y pasos del panel
import importlib.util, os, stat, sys, tempfile, time, types
from importlib.machinery import SourceFileLoader
l = SourceFileLoader("d", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
d = importlib.util.module_from_spec(importlib.util.spec_from_loader("d", l)); l.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = d.DATA_ROOT = t
# un PresentMon de mentira que escribe cuadros por la salida estándar y avisos por la de error
exe = t + "/pm"
open(exe, "w").write('''#!%s -u
import sys, time
print("warning: 7 overflowed present events detected.", file=sys.stderr)
assert "--output_stdout" in sys.argv and "--output_file" not in sys.argv
if "--terminate_existing_session" in sys.argv: sys.exit()
# el de verdad (Console.cpp, InitConsole): si la salida es un archivo de disco, escribe la marca y UTF-16
import os, stat
if stat.S_ISREG(os.fstat(1).st_mode):
    if os.fstat(1).st_size == 0: os.write(1, b"\\xff\\xfe")
    sys.stdout.reconfigure(encoding="utf-16-le", newline="\\r\\n")
print("Application,ProcessID,CPUStartQPCTimeInMs,MsBetweenPresents,MsCPUBusy,MsGPUBusy")
q = time.perf_counter()*1000
for i in range(100000):
    ms = 180.0 if i == 400 else 6.25
    q += ms; print("bf6.exe,10,%%.3f,%%.3f,4,5" %% (q, ms), flush=True); time.sleep(0.004)
''' % sys.executable); os.chmod(exe, 0o755)
c = d.PresentMonCapture(exe); assert c.start(), c.error
T = d.FrameTail(c.csv_path); peor = 0.0
for _ in range(6): peor = max(peor, T.poll()); time.sleep(0.4)
assert T.game == "bf6.exe" and T.cuadros and T.cuadros[0] > 100, (T.game, T.cuadros)          # se lee mientras graba
assert c.lost_events() == 7 and open(c.csv_path, "rb").read(2) == b"\xff\xfe" and not T.fallo
c.proc.kill(); c.proc.wait(); c._close_log(); import shutil; shutil.copy(c.csv_path, t + "/u16.csv")
n16 = len(d.parse_presentmon_csv(t + "/u16.csv", c.qpc0_ms, c.wall0)[0]); antes = os.path.getsize(c.csv_path); d.csv_a_utf8(c.csv_path)
assert os.path.getsize(c.csv_path) < 0.51 * antes and d.csv_codificacion(c.csv_path) != "utf-16" and not os.path.exists(c.csv_path + ".tmp") and "overflowed" not in open(c.csv_path).read()
# si quedó muy atrás, saltea a lo último (también con la mitad de un carácter leída)
with open(t + "/u16.csv", "ab") as f: f.write(("bf6.exe,10,1.0,6.250,4,5\r\n" * 60000 + "bf6.exe,10,1.0,8.000,4,5\r\n" * 12000).encode("utf-16-le") + b"b")
T2 = d.FrameTail(t + "/u16.csv"); T2.poll(); T2.poll(); assert abs(T2.cuadros[0] - 125) < 2 and len(T2.resto) == 1, (T2.cuadros, T2.resto)
fr, per, g, _av = d.parse_presentmon_csv(c.csv_path, c.qpc0_ms, c.wall0)[:4]; assert g == "bf6.exe" and len(fr) == n16 > 300
# un renglón de aviso antes de los títulos no rompe el análisis
x = open(c.csv_path).read(); open(t + "/b.csv", "w").write("Started recording.\n" + x); assert len(d.parse_presentmon_csv(t + "/b.csv", c.qpc0_ms, c.wall0)[0]) == len(fr)
# si no se puede leer, queda anotado una sola vez
L = []; d.log_event = lambda *a, **k: L.append(a); F = d.FrameTail(t + "/no_existe"); [F.poll() for _ in range(5)]; assert len(L) == 1 and L[0][0] == "WARN"
# carga: placa que venía al 95 % y cae a 10 %; un tirón ahí no se avisa. Jugando, sí
def corre(gpu_en_carga):
    H = d.HudState(95); P = d.HudPolicy(0); r = []
    for i in range(60):
        carga = 40 <= i < 46
        s = {"cpu_max": 40, "gpu_load": gpu_en_carga if carga else 95, "cpu_temp": 60, "gpu_temp": 60}
        L_ = H.levels(s, None, None, None, 200.0 if i == 43 else 0.0, 1000 + i, (150.0, 0.9))
        r.append(1000 + i > H.quieto and P.visible(L_, 1000 + i, H.spike_ms))
    return r
assert not any(corre(10)) and any(corre(95)[43:46])
# pasos
e = lambda *a: [p[0] for p in d.vivo_pasos(*a)]
assert e(None, 0) == ["ok", "ya", "no", "no"] and e("Battlefield 6", 90) == ["ok", "ok", "ya", "no"] and e("Battlefield 6", 600) == ["ok", "ok", "ok", "ya"]
assert d.vivo_pasos("X", 30)[2][1:] == ("Jugaste 0:30", "Con 10 minutos más ya alcanza") and d.vivo_pasos("X", 541)[2][2] == "Con 1 minuto más ya alcanza" and d.vivo_pasos("X", 3661)[2][1:] == ("Jugaste 1:01:01", "Ya alcanza. Podés seguir: no hay límite")
v = d.Vivo(); v.anotar(True, "a.exe"); v.anotar(False, "a.exe"); assert (v.jug, v.game) == (1, "a.exe")
print("OK t_1840")
