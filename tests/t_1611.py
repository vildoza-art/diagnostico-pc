# 1.61.1: el panel nota cuando HWiNFO deja de actualizar (versión gratis: corta a las 12 h y deja los últimos valores)
import runpy, os, sys, time
P = os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw")
m = runpy.run_path(P, run_name="x")
sys.excepthook = sys.__excepthook__
pm = m["PanelMetricas"]()
t0 = 1_800_000_000.0
# datos que cambian: nunca congelado
for i in range(30):
    assert not pm._congelado(b"bloque %d" % i, t0 + i, ahora=t0 + i)
# el bloque deja de cambiar: a los 20 s se considera congelado
assert not pm._congelado(b"fijo", 0, ahora=t0 + 100)
assert not pm._congelado(b"fijo", 0, ahora=t0 + 119)
assert pm._congelado(b"fijo", 0, ahora=t0 + 120)
# vuelve a cambiar (se reinició HWiNFO): deja de estar congelado
assert not pm._congelado(b"nuevo", 0, ahora=t0 + 121)
# la hora de la última lectura de HWiNFO es vieja aunque el bloque cambie
pm2 = m["PanelMetricas"]()
assert pm2._congelado(b"x1", t0 - 3600, ahora=t0)
assert not pm2._congelado(b"x2", t0 - 2, ahora=t0)
assert not pm2._congelado(b"x3", 0, ahora=t0)                     # sin hora válida: solo cuenta el bloque
# _hwinfo devuelve el aviso en lugar de valores viejos
g = m["PanelMetricas"]._hwinfo.__globals__
g["read_hwinfo_buffer"] = lambda: (b"siempre-igual", "")
g["parse_hwinfo"] = lambda buf: (["CPU [#0]: X: Enhanced"], [{"type": 1, "sensor_index": 0, "name": "CPU (Tctl/Tdie)",
                                                             "unit": "°C", "value": 50.0}], {"last_update": 0})
pm3 = m["PanelMetricas"]()
d = pm3._hwinfo()
assert d["ok"] is True and d["cpu_temp"] == 50.0, d
pm3._hw_crc_t -= 25                                                # pasaron 25 s sin cambios
d = pm3._hwinfo()
assert d["ok"] is False and d.get("congelado") and "12 horas" in d["motivo"] and "cpu_temp" not in d, d
assert "dejó de actualizar" in pm3.estado_hw
html = m["PANEL_PAGINA"]
assert "h.congelado" in html and "HWiNFO congelado: reinicialo" in html
print("OK t_1611")
