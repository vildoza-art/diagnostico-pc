# 1.62.2: RAM esperada a mano que no existe para el tipo de memoria; Kingston Fury DDR4; motivo de sensores
import os, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
assert d.rated_ram_speed("KF3200C16D4/16GX") == 3200
assert d.rated_ram_speed("KF560C36") == 6000
si = {"cpu": [{"Name": "AMD Ryzen 7 5700X 8-Core Processor"}],
      "ram": [{"PartNumber": "KF3200C16D4/16GX", "Speed": 3200, "ConfiguredClockSpeed": 3200, "SMBIOSMemoryType": 26,
               "ConfiguredVoltage": 1200}] * 2}
v, F = d.analyze(si, [], None, {"expected_mts": 6000, "sensors_ok": False, "hm_error": "pythonnet no soporta 3.14"})
titles = [f[1] for f in F]
out = []
assert "RAM esperada no corresponde a esta PC" in titles, titles
assert not any(t.startswith("RAM por debajo") for t in titles), titles
assert any(f[1] == "Velocidad de la RAM" and f[0] == d.OK for f in F), [f[:2] for f in F]
sens = [f for f in F if f[1] == "Sin lecturas de sensores del CPU"][0]
assert "pythonnet" in sens[2] and "PawnIO" not in sens[3], sens
print("OK t_1622")
