import sys, json, os, tempfile, shutil, importlib.util
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
import importlib.machinery
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
ok = True
def chk(c, m):
    global ok
    print(("OK  " if c else "FALLA ") + m); ok &= bool(c)
si = {"disks": [
  {"Id": "0", "Name": "Samsung SSD 990 PRO 2TB", "Media": "SSD", "Bus": "NVMe", "Size": 2e12, "Health": "Healthy",
   "Rel": True, "Wear": 3, "Temp": 41, "TempMax": 82, "Hours": 1520, "RdErr": 0, "WrErr": 0},
  {"Id": "1", "Name": "WD Blue", "Media": "HDD", "Bus": "SATA", "Size": 1e12, "Health": "Warning",
   "Rel": True, "Wear": None, "Temp": 38, "TempMax": 0, "Hours": 30000, "RdErr": 4, "WrErr": 0},
  {"Id": "2", "Name": "Kingston USB", "Media": "Unspecified", "Bus": "USB", "Size": 6.4e10, "Health": "Healthy", "Rel": False},
  {"Id": "3", "Name": "Viejo SSD", "Media": "SSD", "Bus": "SATA", "Size": 2.4e11, "Health": "Healthy",
   "Rel": True, "Wear": 93, "Temp": 79, "TempMax": 80, "Hours": 40000}],
 "vols": [{"L": "C", "Disk": "0", "Size": 2e12, "Free": 1.5e11}, {"L": "E", "Disk": "1", "Size": 1e12, "Free": 5e11},
          {"L": "F", "Disk": "3", "Size": 2.4e11, "Free": 3.0e10}]}
F = d.disk_findings(si)
for f in F: print("   ", f[0], "|", f[1], "|", f[2], "|", f[3])
t = {f[1].split(":")[0] + ":" + f[1].split(":")[1][:4] if f[1].startswith("Disco") else f[1]: f for f in F}
chk(F[0][0] == d.OK and "3 %" in F[0][2] and "41 °C" in F[0][2] and "C:" in F[0][1] and "NVMe" in F[0][1], "SSD sano")
chk(F[1][0] == d.WARN and "Errores sin corregir: 4" in F[1][2] and "disco rígido" in F[1][1] and "SSD" in F[1][3], "HDD con advertencia")
chk(F[2][0] == d.OK and "administrador" in F[2][2], "USB sin datos: lo explica")
chk(F[3][0] == d.CRIT and "reemplazalo" in F[3][3], "SSD gastado = crítico")
esp = [f for f in F if f[1].startswith("Espacio")]
chk(len(esp) == 2 and esp[0][1] == "Espacio libre en C:" and esp[0][0] == d.WARN and esp[1][0] == d.INFO, "espacio libre C: 7,5 % aviso, F: 12,5 % info")
chk(d.disk_findings({}) == [] and d.disk_findings(None) == [], "sin datos no rompe")
# temperatura del disco del juego en la partida (captura real de BF6, disco "0 C:")
src = "/home/claude/cap11/cuadros_20261124_193311"
m = json.load(open(src + ".json"))
m["disk_temp_start"] = {"0": [44, 82], "1": [35, 70]}
m["disk_temp_end"] = {"0": [61, 82], "1": [36, 70]}
tmp = tempfile.mkdtemp(); shutil.copy(src + ".csv", tmp)
json.dump(m, open(os.path.join(tmp, "cuadros_20261124_193311.json"), "w"))
fp = d.reanalyze_capture(os.path.join(tmp, "cuadros_20261124_193311.csv"), 165)
sp = fp["sysplay"]
chk(sp.get("ssd_temp_start") == 44 and sp.get("ssd_temp_end") == 61 and sp.get("ssd_temp_max") == 82, "temperatura del disco C: (0) al empezar y terminar")
f = [x for x in d.fps_findings(fp) if x[1] == "Temperatura del disco del juego"]
print("   ", f)
chk(f and f[0][0] == d.OK and "44 °C" in f[0][2] and "61 °C" in f[0][2], "hallazgo OK a 61 °C")
m["disk_temp_end"] = {"0": [79, 82]}
json.dump(m, open(os.path.join(tmp, "cuadros_20261124_193311.json"), "w"))
fp = d.reanalyze_capture(os.path.join(tmp, "cuadros_20261124_193311.csv"), 165)
f = [x for x in d.fps_findings(fp) if x[1] == "Temperatura del disco del juego"]
chk(f and f[0][0] == d.WARN and "disipador" in f[0][3], "a 79 °C de 82 avisa")
# sin temperaturas (sin admin o versión vieja): no aparece nada
fp = d.reanalyze_capture(src + ".csv", 165)
chk(not any(x[1] == "Temperatura del disco del juego" for x in d.fps_findings(fp)), "sin datos no muestra temperatura")
print("TODO OK" if ok else "HAY FALLAS"); sys.exit(0 if ok else 1)
