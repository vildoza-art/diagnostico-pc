import importlib.machinery, importlib.util, os, tempfile, json, shutil
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
fp = d.reanalyze_capture("/home/claude/cap11/cuadros_20261124_193311.csv", 165)
sp = fp["sysplay"]
print({k: sp[k] for k in ("disk", "ram_pct_max", "vram_pct_max", "lat_avg", "lat_max", "pgr_p95", "pgr_lowram_p95", "ram_low_secs", "ctx_count")})
assert sp["disk"] == "0 C:" and sp["ram_low_secs"] == 0 and sp["pgr_lowram_p95"] is None
assert "ram" not in sp["ctx_count"]
F = {f[1]: f for f in d.fps_findings(fp)}
assert not any(k.startswith("Paginación") for k in F), F.keys()
recs = d.fps_recommendations(fp)
for r in recs: print("REC", r[:110])
assert not any("La RAM llegó" in r for r in recs) and any("tope de" in r for r in recs)
fp["admin"] = False
assert any(f[1] == "Medido sin permisos de administrador" for f in d.fps_findings(fp))
for e in fp["spike_episodes"]:
    if e["notable"]: print(d._hms(e["start"]), round(e["worst"]), e["ctx"], "|", e["ctx_txt"])
# RAM realmente justa: sí se marca
m = json.load(open("/home/claude/cap11/cuadros_20261124_193311.json"))
for r in m["sys"]: r[1] = r[2] - 1500; r[5] = 900.0
tmp = tempfile.mkdtemp(); shutil.copy("/home/claude/cap11/cuadros_20261124_193311.csv", tmp)
json.dump(m, open(os.path.join(tmp, "cuadros_20261124_193311.json"), "w"))
fp2 = d.reanalyze_capture(os.path.join(tmp, "cuadros_20261124_193311.csv"), 165)
assert fp2["sysplay"]["ctx_count"].get("ram") and any(f[1].startswith("Paginación") for f in d.fps_findings(fp2))
assert any("La RAM llegó" in r for r in d.fps_recommendations(fp2))
print("BF6 1.9.1 OK")
