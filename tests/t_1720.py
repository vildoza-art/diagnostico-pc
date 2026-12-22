# 1.72.0: Chequeo, las 8 pruebas de la rueda
import os, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
G = 10 ** 9
def info(**k):
    i = {"cpu": [{"Name": "AMD Ryzen 5 9600X 6-Core Processor", "NumberOfCores": 6}], "board": [{"Manufacturer": "Gigabyte", "Product": "B850 AORUS ELITE WIFI7"}],
         "ram": [{"PartNumber": "F5-6400J3039G16G", "Capacity": 16 * 2 ** 30, "Speed": 6400, "ConfiguredClockSpeed": 6400, "ConfiguredVoltage": 1100, "SMBIOSMemoryType": 34}] * 2,
         "chassis": [3], "battery": [], "power": "GUID de plan de energía: 381b4222 (Equilibrado)", "bios": [], "gpu": [{"Name": "AMD Radeon RX 9070 XT"}],
         "disks": [{"Id": "0", "Name": "SK hynix P41", "Media": "SSD", "Bus": "NVMe", "Size": 1000 * G, "Health": "Healthy", "Rel": True, "Wear": 4, "Temp": 41},
                   {"Id": "1", "Name": "Kingston", "Media": "SSD", "Bus": "SATA", "Size": 480 * G, "Health": "Healthy", "Rel": True, "Wear": 9, "Temp": 33}],
         "vols": [{"L": "C", "Disk": "0", "Size": 998 * G, "Free": 210 * G}, {"L": "E", "Disk": "1", "Size": 480 * G, "Free": 11 * G}]}
    i.update(k); return i
EV = {"whea": [], "kp41": [], "bsod": []}
P = lambda i, e: {x["id"]: x for x in d.chequeo_pruebas(i, e, "últimos 7 día(s)")}
r = P(info(), EV)
assert len(r) == 8 and [r[k]["niv"] for k in ("bsod", "discos", "energia", "voltaje", "ram", "reinicios", "whea")] == ["ok"] * 7, {k: (v["niv"], v["corto"]) for k, v in r.items()}
assert r["espacio"]["niv"] == "warn" and r["espacio"]["corto"].startswith("E: casi lleno, 10 GB") and r["espacio"]["acc"][0] == "disco:E:" and "C:" in r["espacio"]["txt"]
assert r["ram"]["corto"].startswith("6400")
r = P(info(vols=[{"L": "C", "Disk": "0", "Size": 998 * G, "Free": 9 * G}]), EV); assert r["espacio"]["acc"][0] == "limpiar"
ev = {"whea": [{"t": "2026-12-10T10:00:00", "LevelDisplayName": "Error", "msg": "Processor core. Cache Hierarchy Error. Processor APIC ID: 4"}],
      "kp41": [{"t": "2026-12-08T22:14:03", "bug": "0", "btn": "0"}, {"t": "2026-12-09T08:00:00", "bug": "292", "btn": "0"}],
      "bsod": [{"t": "2026-12-09T08:00:10", "msg": "bugcheck was: 0x00000124 (0x0...)"}]}
r = P(info(), ev)
assert r["reinicios"]["niv"] == "warn" and r["reinicios"]["corto"] == "1 vez" and r["reinicios"]["fechas"] == ["8/12 a las 22:14"], r["reinicios"]
assert r["bsod"]["niv"] == "bad" and r["bsod"]["fechas"] == ["9/12 a las 08:00"] and "0x00000124" in r["bsod"]["txt"], r["bsod"]
assert r["whea"]["niv"] == "bad" and r["whea"]["corto"] == "1 error", r["whea"]
r = P(info(ram=[{"PartNumber": "F5-6400J3039G16G", "Capacity": 16 * 2 ** 30, "ConfiguredClockSpeed": 4800, "SMBIOSMemoryType": 34}] * 2, power="x (Economizador)",
      disks=[{"Id": "0", "Name": "Viejo", "Media": "SSD", "Size": G, "Health": "Warning"}]), EV)
assert (r["ram"]["niv"], r["energia"]["niv"], r["discos"]["niv"]) == ("warn", "warn", "warn"), r
r = P(info(), None); assert r["bsod"]["niv"] is None and r["discos"]["niv"] == "ok"      # a mitad del chequeo
r = P(None, None); assert all(x["niv"] is None for x in r.values())
r = P(info(ram=[], disks=[], vols=[], power=""), EV); assert r["ram"]["niv"] is None and r["ram"]["corto"] == "Sin datos"
a = d.rueda_rgba(470, ["ok", "ok", "bad", "ok", "ok", None, "warn", "ok"], 2); assert a[0] == 470 and len(a[2]) == 470 * 470 * 4
print("OK t_1720")
