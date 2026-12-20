# 1.68.3: nombre corto, accesos directos renombrados, texto del ícono de la bandeja con CPU y GPU
import os, tempfile, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
assert d.APP_TITLE == "Diagnóstico PC" and d.WINDOW_TITLE == "Diagnóstico PC"
src = open(_ld.path, encoding="utf-8").read()
assert d.UPDATE_MARK in src                     # las versiones viejas siguen aceptando esta como actualización
a, b, c = tempfile.mkdtemp(), tempfile.mkdtemp(), tempfile.mkdtemp()
open(os.path.join(a, "Diagnóstico de PC y juegos.lnk"), "w").write("x")
open(os.path.join(b, "Diagnóstico de PC y juegos.lnk"), "w").write("viejo")
open(os.path.join(b, "Diagnóstico PC.lnk"), "w").write("nuevo")          # ya existe: no se pisa
r = d.accesos_renombrar([a, b, c])
assert r == [os.path.join(a, "Diagnóstico PC.lnk")], r
assert open(os.path.join(b, "Diagnóstico PC.lnk")).read() == "nuevo"
snap = {("Cpu", "Ryzen", "Temperature", "Core (Tctl/Tdie)"): 66.0, ("Cpu", "Ryzen", "Power", "Package"): 88.0,
        ("Cpu", "Ryzen", "Load", "CPU Total"): 45.0, ("GpuAmd", "RX", "Temperature", "GPU Core"): 70.0,
        ("GpuAmd", "RX", "Temperature", "GPU Hot Spot"): 90.0, ("GpuAmd", "RX", "Load", "GPU Core"): 98.0,
        ("GpuAmd", "RX", "Load", "GPU Memory"): 50.0, ("GpuAmd", "RX", "Power", "GPU Package"): 250.0}
v = d.live_summary(snap)
assert v == (66.0, 88.0, 45.0, 70.0, 250.0, 98.0), v
t = d.tray_tip_texto(v)
assert t == "Diagnóstico PC · midiendo\nCPU 66 °C · 45 % · 88 W\nGPU 70 °C · 98 % · 250 W", t
assert "GPU" not in d.tray_tip_texto((60.0, None, 10.0, None, None, None)) and len(t) <= 127
print("OK t_1683")
