# 1.58.2: icon_v/autostart_v sobreviven al guardar y leer; al iniciar oculto la escala sale del monitor principal
import runpy, os, tempfile
P = os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw")
m = runpy.run_path(P, run_name="x")
tmp = tempfile.mkdtemp()
m["settings_path"] = lambda: os.path.join(tmp, "ajustes.json")
st = m["load_settings"](); st["icon_v"] = m["ICON_V"]; st["autostart_v"] = m["AUTOSTART_V"]
m["save_settings"](st)
st2 = m["load_settings"]()
assert st2["icon_v"] == m["ICON_V"] and st2["autostart_v"] == m["AUTOSTART_V"], st2
assert "monitor_at(0, 0) if START_HIDDEN[0] else monitor_at()" in open(P, encoding="utf-8").read()
print("OK t_1582")
