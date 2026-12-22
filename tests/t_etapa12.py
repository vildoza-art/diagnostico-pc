import importlib.machinery, importlib.util, os, tempfile, sys
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
fp = d.reanalyze_capture("/home/claude/cap13/cuadros_20261124_233641.csv", 165)
F = d.fps_findings(fp) + [(d.OK, "Errores WHEA", "Ninguno", ""), (d.OK, "Temperatura del CPU", "75", "")]
L = {n: (l, w) for n, l, w in d.status_lights(fp, F)}
for k, v in L.items(): print(k, v)
assert L["CPU"][0] == 0 and fp["event_causes"].get("ambos", 0) >= 3, fp["event_causes"]   # 1.77.0: los dos al límite, no es falla del CPU
assert L["RAM"][0] == 0 and L["Red"][0] == 0 and L["Disco"][0] == 0 and L["Estabilidad"][0] == 0
assert L["Tirones"][0] == 0 and L["Video"][0] == 0
F2 = F + [(d.CRIT, "Errores WHEA detectados", "3", ""), (d.WARN, "Internet durante el juego (ping a 1.1.1.1)", "x", "")]
L2 = {n: l for n, l, w in d.status_lights(fp, F2)}
assert L2["Estabilidad"] == 2 and L2["Red"] == 1
assert {n: l for n, l, w in d.status_lights({"error": "x"}, [])}["CPU"] is None
html = d.build_html_report(fp, "ok", F, None, None, ["x"])
assert 'class="lights"' in html and "__LIGHTS__" not in html
open("/tmp/luces.html", "w").write(html)
print("ETAPA 12 OK")
fp = d.reanalyze_capture("/home/claude/cap14/cuadros_20261125_000827.csv", 165)
L = {n: l for n, l, w in d.status_lights(fp, d.fps_findings(fp))}
print(L); assert L["CPU"] == 0 and L["GPU"] == 0 and L["Tirones"] == 0 and L["Red"] == 0
print("ETAPA 12 partida corta OK")
