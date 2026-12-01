import importlib.machinery, importlib.util, os, tempfile, json, hashlib, shutil, sys
base = tempfile.mkdtemp()
os.environ["DIAGPC_DATA_ROOT"] = os.path.join(base, "C_DiagnosticoPC")
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()

# 1) carpeta principal y registro de errores adentro
assert d.DATA_ROOT == os.environ["DIAGPC_DATA_ROOT"] and d.LOG_PATH == os.path.join(d.DATA_ROOT, "error_log.txt") and not d.LOG_IS_ALTERNATE
print("carpeta principal:", os.path.relpath(d.DATA_ROOT, base), "| registro:", os.path.relpath(d.LOG_PATH, base))
# si C:\ no es escribible -> %LOCALAPPDATA% con aviso
del os.environ["DIAGPC_DATA_ROOT"]
bloqueada = os.path.join(base, "raiz_bloqueada"); os.makedirs(bloqueada); os.chmod(bloqueada, 0o500)
real_writable = d._writable_dir
d._writable_dir = lambda p: False if p.startswith(bloqueada) else real_writable(p)
d.IS_WINDOWS = True; os.environ["SystemDrive"] = bloqueada; os.environ["LOCALAPPDATA"] = os.path.join(base, "LocalAppData")
d._resolve_data_root()
assert d.DATA_ROOT == os.path.join(base, "LocalAppData", "DiagnosticoPC") and "no dejó crear" in d.DATA_ROOT_NOTE
print("sin permiso en C:\\ ->", os.path.relpath(d.DATA_ROOT, base), "| aviso:", d.DATA_ROOT_NOTE[:60], "...")
d.IS_WINDOWS = False; d._writable_dir = real_writable
d.DATA_ROOT = os.path.join(base, "C_DiagnosticoPC")

# 2) escenario como el del usuario: todo suelto junto al .pyw (Escritorio de OneDrive)
esc = os.path.join(base, "Escritorio"); os.makedirs(esc)
def w(rel, data):
    p = os.path.join(esc, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "wb").write(data); return p
w("diagnostico_bios.pyw", b"programa")
w("error_log.txt", b"log viejo")
w("informe_diagnostico_20261123_195755.txt", b"informe")
w("serie_20261123_194937.csv", b"t_s,cpu_total\n0,50\n")
w("sensores_20261121_215247.txt", b"volcado")
w("ajustes.json", json.dumps(dict(d.SETTINGS_KEYS, target=144)).encode())
w("herramientas/PresentMon-2.6.0-x64.exe", b"MZ" + os.urandom(4000))
w("herramientas/PresentMon-2.6.0-x64.exe.verificado", b"sha256=...")
w("herramientas/cuadros_20261123_193906.csv", b"Application,MsBetweenPresents\n" + b"bf6.exe,6\n" * 1000)
w("herramientas/presentmon_20261123_193906.log", b"log")
w("sesiones/20261123_200755_bf6.exe/informe.html", b"<html>")
w("sesiones/20261123_200755_bf6.exe/resumen.json", json.dumps({"game": "bf6.exe", "avg_fps": 175.0}).encode())
w("Foto de las vacaciones.jpg", b"no tocar")
w("otro_documento.txt", b"no tocar")
w("herramientas/.cuadros.tmp", b"basura")
antes = {r: H(os.path.join(esc, r)) for r in ("error_log.txt", "ajustes.json", "herramientas/PresentMon-2.6.0-x64.exe", "sesiones/20261123_200755_bf6.exe/informe.html")}
d.APP_DIR = esc
os.environ["LOCALAPPDATA"] = os.path.join(base, "LocalAppData_vacio")
msgs = []
res = d.migrate_legacy(msgs.append)
print("migración:", res["copiados"], "copiados,", res["ya_estaban"], "ya estaban, conflictos:", res["conflictos"], "errores:", res["errores"])
for line in d.migration_message(res): print("  >", line[:150])
R = d.DATA_ROOT
esperados = ["informes/error_log_anterior_Escritorio.txt", "informes/informe_diagnostico_20261123_195755.txt", "informes/serie_20261123_194937.csv",
             "informes/sensores_20261121_215247.txt", "ajustes.json", "herramientas/PresentMon-2.6.0-x64.exe",
             "herramientas/PresentMon-2.6.0-x64.exe.verificado", "herramientas/cuadros_20261123_193906.csv",
             "herramientas/presentmon_20261123_193906.log", "sesiones/20261123_200755_bf6.exe/informe.html", "sesiones/20261123_200755_bf6.exe/resumen.json"]
for e in esperados: assert os.path.exists(os.path.join(R, e)), e
assert res["copiados"] == len(esperados), res["copiados"]
for bad in ("Foto de las vacaciones.jpg", "otro_documento.txt", "diagnostico_bios.pyw", "herramientas/.cuadros.tmp", "informes/otro_documento.txt"):
    assert not os.path.exists(os.path.join(R, bad)) and not os.path.exists(os.path.join(R, "informes", os.path.basename(bad))), bad
for r, h in antes.items(): assert H(os.path.join(esc, r)) == h, "original modificado: " + r
assert H(os.path.join(R, "herramientas/PresentMon-2.6.0-x64.exe")) == antes["herramientas/PresentMon-2.6.0-x64.exe"]
assert not [f for _, _, fs in os.walk(R) for f in fs if f.endswith(".copiando")]
print("copias verificadas, originales intactos, archivos ajenos sin tocar: OK")
# el programa encuentra todo en la carpeta nueva
assert d.find_local_presentmon() == os.path.join(R, "herramientas", "PresentMon-2.6.0-x64.exe")
assert d.load_settings()["target"] == 144
assert d.previous_session("bf6.exe") is None   # desde 1.6.1 no compara con sesiones del cálculo viejo
assert d.find_last_capture().endswith("cuadros_20261123_193906.csv")
assert d.find_latest_html().endswith(os.path.join("20261123_200755_bf6.exe", "informe.html"))
print("PresentMon, ajustes, sesión anterior, última captura y último informe se encuentran en la carpeta nueva: OK")
# 3) solo una vez
assert d.migrate_legacy(msgs.append) is None; print("segunda vez: no repite (marca migracion.json): OK")
# 4) conflictos y errores
os.remove(os.path.join(R, d.MIGRATION_MARK))
open(os.path.join(R, "informes", "sensores_20261121_215247.txt"), "w").write("distinto")
real_copy = shutil.copy2
def falla(src, dst, *a, **k):
    if "presentmon_" in src: raise OSError("disco lleno simulado")
    return real_copy(src, dst, *a, **k)
d.shutil.copy2 = falla
w("herramientas/presentmon_20261124_100000.log", b"nuevo")
res2 = d.migrate_legacy(msgs.append)
d.shutil.copy2 = real_copy
assert len(res2["conflictos"]) == 1 and open(os.path.join(R, "informes", "sensores_20261121_215247.txt")).read() == "distinto"
assert len(res2["errores"]) == 1 and res2["ya_estaban"] >= 10
msg2 = " ".join(d.migration_message(res2)); assert "No toqué 1" in msg2 and "No se pudieron copiar 1" in msg2 and "podés borrar" not in msg2 and "no borres nada" in msg2
print("conflicto: no sobrescribe | error de copia: avisa y no sugiere borrar originales: OK")
# 5) programa guardado dentro de la carpeta principal: no hay nada que migrar
d.APP_DIR = R; assert d.legacy_sources() == []; print(".pyw dentro de la carpeta principal: no migra: OK")
# 6) captura directa en su carpeta y renombre final
cap = os.path.join(d.data_dir("sesiones"), "20261124_101010_captura"); os.makedirs(cap); open(os.path.join(cap, "cuadros_x.csv"), "w").write("x")
fin = d.finalize_capture_dir(cap, "bf6.exe"); assert fin.endswith("20261124_101010_bf6.exe") and os.path.exists(os.path.join(fin, "cuadros_x.csv")) and not os.path.exists(cap)
cap2 = os.path.join(d.data_dir("sesiones"), "20261124_101010_captura"); os.makedirs(cap2)
assert d.finalize_capture_dir(cap2, "bf6.exe").endswith("20261124_101010_bf6.exe_2"); print("carpeta de captura renombrada al juego (sin pisar otra): OK")
# 7) temporales
t = d.data_dir("temporales"); open(os.path.join(t, "viejo.tmp"), "w").write("x"); os.utime(os.path.join(t, "viejo.tmp"), (1, 1)); open(os.path.join(t, "nuevo.tmp"), "w").write("x")
assert d.clean_temporales(max_age_s=86400) == 1 and os.listdir(t) == ["nuevo.tmp"] and d.clean_temporales() == 1 and os.listdir(t) == []
print("temporales: al iniciar borra lo viejo, al cerrar borra todo: OK")
# 8) estructura final
print("estructura:", sorted(n for n in os.listdir(R)))
print("TODO OK")
