# 1.59.0: panel para tablet dentro del programa
#  - servidor: página, datos, 404, solo red local, se detiene sin dejar hilos y sin despertares en reposo
#  - lector: nombres reales de HWiNFO en español (CPU, GPU, VRAM, red, WHEA, FPS de PresentMon por juego)
#  - firewall: regla solo red privada y red local; se borra al apagar
#  - ajustes: panel_on / panel_port / panel_fw se guardan y se leen
import runpy, os, sys, json, time, tempfile, threading, socket, urllib.request, struct
P = os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw")
m = runpy.run_path(P, run_name="x")
sys.excepthook = sys.__excepthook__

# --- lector con nombres reales (anonimizados) de un Ryzen 5 9600X + RX 9070 XT con HWiNFO en español ---
L = [
    ("CPU [#0]: AMD Ryzen 5 9600X", "clock", "Core 0 Reloj (perf #2)", "MHz", 5195.63),
    ("CPU [#0]: AMD Ryzen 5 9600X", "clock", "Core 2 Reloj (perf #3)", "MHz", 2597.82),
    ("CPU [#0]: AMD Ryzen 5 9600X", "clock", "Core 0 T0 Reloj efectivo", "MHz", 1338.45),
    ("CPU [#0]: AMD Ryzen 5 9600X", "clock", "Reloj del bus", "MHz", 99.82),
    ("CPU [#0]: AMD Ryzen 5 9600X: Enhanced", "temperature", "CPU (Tctl/Tdie)", "°C", 52.62),
    ("CPU [#0]: AMD Ryzen 5 9600X: Enhanced", "temperature", "CPU CCD1 (Tdie)", "°C", 36.25),
    ("CPU [#0]: AMD Ryzen 5 9600X: Enhanced", "power", "Potencia total de CPU", "W", 42.28),
    ("CPU [#0]: AMD Ryzen 5 9600X: Enhanced", "power", "CPU PPT", "W", 42.39),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "temperature", "Temperatura de la GPU", "°C", 35.0),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "temperature", "Temperatura de unión de la memoria de la GPU", "°C", 36.0),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "temperature", "Temperatura de punto caliente de GPU", "°C", 38.0),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "temperature", "GPU Hot Spot Temperatura (Max)", "°C", 77.38),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "power", "Total Board Power (TBP)", "W", 29.63),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "power", "Total Board Potencia (TBP) Limit", "W", 330.0),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "clock", "Reloj GPU", "MHz", 2910.0),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "clock", "Reloj de memoria GPU", "MHz", 909.0),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "load", "Utilización de GPU", "%", 97.0),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "load", "Utilización de D3D GPU", "%", 3.9),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "other", "Memoria dedicada D3D GPU", "MB", 7680.0),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "other", "Uso de memoria de GPU", "MB", 547152.0),
    ("dGPU [#0]: AMD Radeon RX 9070 XT", "other", "Cuadros por segundo", "FPS", 0.0),
    ("iGPU [#1]: AMD Radeon", "temperature", "Temperatura de la GPU", "°C", 99.0),
    ("PresentMon [claude.exe]", "other", "Cuadros por segundo Displayed (avg)", "FPS", 165.0),
    ("PresentMon [claude.exe]", "other", "GPU Busy (avg)", "ms", 0.21),
    ("PresentMon [SparkingZERO-Win64-Shipping.exe]", "other", "Cuadros por segundo Presented (avg)", "FPS", 61.0),
    ("PresentMon [SparkingZERO-Win64-Shipping.exe]", "other", "Cuadros por segundo Displayed (avg)", "FPS", 59.9),
    ("PresentMon [SparkingZERO-Win64-Shipping.exe]", "other", "Cuadros por segundo Displayed (1% low)", "FPS", 52.1),
    ("PresentMon [SparkingZERO-Win64-Shipping.exe]", "other", "Cuadros por segundo Displayed (0.1% low)", "FPS", 40.0),
    ("PresentMon [SparkingZERO-Win64-Shipping.exe]", "other", "Frame Time Presented (avg)", "ms", 16.7),
    ("PresentMon [SparkingZERO-Win64-Shipping.exe]", "other", "GPU Busy (avg)", "ms", 15.2),
    ("Red: Ethernet", "other", "Tasa de descarga actual", "KB/s", 1500.0),
    ("Red: Ethernet", "other", "Tasa de subido actual", "KB/s", 125.0),
    ("Red: Wi-Fi", "other", "Tasa de descarga actual", "KB/s", 0.0),
    ("Windows Hardware Errors (WHEA)", "other", "Errores totales", "", 0.0),
]
r = m["panel_resumir"](L)
esperado = {"cpu_temp": 52.6, "cpu_w": 42.3, "cpu_ghz": 5.2, "gpu_temp": 35.0, "gpu_hot": 38.0, "gpu_w": 29.6,
            "gpu_ghz": 2.91, "gpu_uso": 97.0, "vram_gb": 7.5, "fps": 59.9, "fps_low": 52.1, "frametime": 16.7,
            "fps_app": "SparkingZERO", "red_down_mbps": 12.0, "red_up_mbps": 1.0, "whea": 0.0,
            "cpu_nombre": "Ryzen 5 9600X", "gpu_nombre": "RX 9070 XT"}       # 1.60.0: modelos cortos
for k, v in esperado.items():
    assert r.get(k) == v, (k, r.get(k), v)
# sin juego (solo la app de Claude y el 0 FPS de la GPU): no inventa FPS
r2 = m["panel_resumir"]([x for x in L if "SparkingZERO" not in x[0]])
assert "fps" not in r2 and "fps_app" not in r2, r2

# --- del formato de parse_hwinfo() al del panel ---
sens = ["CPU [#0]: X: Enhanced", "dGPU [#0]: Y"]
ents = [{"type": 1, "sensor_index": 0, "name": "CPU (Tctl/Tdie)", "unit": "°C", "value": 61.0},
        {"type": 1, "sensor_index": 1, "name": "Temperatura de la GPU", "unit": "°C", "value": 55.0},
        {"type": 1, "sensor_index": 1, "name": "nan", "unit": "°C", "value": float("nan")}]
lec = m["panel_lecturas"](sens, ents)
assert lec == [("CPU [#0]: X: Enhanced", "temperature", "CPU (Tctl/Tdie)", "°C", 61.0),
               ("dGPU [#0]: Y", "temperature", "Temperatura de la GPU", "°C", 55.0)], lec
assert m["panel_resumir"](lec) == {"cpu_temp": 61.0, "gpu_temp": 55.0, "cpu_nombre": "X", "gpu_nombre": "Y"}

# --- red local ---
ok = m["panel_ip_permitida"]
assert ok("192.168.5.147") and ok("10.0.0.2") and ok("127.0.0.1") and ok("::ffff:192.168.1.2")
assert not ok("8.8.8.8") and not ok("200.45.1.1") and not ok("basura")

# --- servidor: página, datos, 404, cierre limpio, sin despertares ---
s_ = socket.socket(); s_.bind(("127.0.0.1", 0)); puerto = s_.getsockname()[1]; s_.close()
m["read_hwinfo_buffer"] = lambda: (None, "sin HWiNFO")      # en Linux no hay HWiNFO: debe avisar sin romperse
srv = m["PanelServidor"]()
antes = {t.name for t in threading.enumerate()}
srv.iniciar(puerto)
assert srv.activo
html = urllib.request.urlopen("http://127.0.0.1:%d/" % puerto, timeout=5).read().decode("utf-8")
assert "<title>Panel PC</title>" in html and ">TEMP<" in html and "TEMPERATURA" not in html
assert all(i in html for i in ('id="m_cpu_u"', 'id="m_cpu_t"', 'id="m_gpu_u"', 'id="m_gpu_t"'))   # 1.59.1: uso + temp
assert all(i in html for i in ('id="jugando"', 'id="g_lat"', 'id="segs"', 'class="marca"', "function animar("))  # 1.60.0
d = json.loads(urllib.request.urlopen("http://127.0.0.1:%d/datos" % puerto, timeout=5).read())
assert d["version"] == m["VERSION"] and d["hw"]["ok"] is False and "HWiNFO" in d["hw"]["motivo"], d
assert d["hora"].count(":") == 2 and d["fecha"].split()[0] in m["_PANEL_DIAS"], d
try:
    urllib.request.urlopen("http://127.0.0.1:%d/otra" % puerto, timeout=5)
    raise AssertionError("debía dar 404")
except urllib.error.HTTPError as e:
    assert e.code == 404
assert srv.ultima_ip == "127.0.0.1" and srv.ultimo_acceso
# en reposo el hilo del servidor queda bloqueado esperando (no hace ciclos): medimos su CPU durante 1,5 s
import resource
hilo = srv.hilo
c0 = resource.getrusage(resource.RUSAGE_SELF)
time.sleep(1.5)
c1 = resource.getrusage(resource.RUSAGE_SELF)
assert (c1.ru_utime - c0.ru_utime) + (c1.ru_stime - c0.ru_stime) < 0.05, "el servidor gasta CPU en reposo"
t_ = time.time(); srv.detener(); dt = time.time() - t_
assert not srv.activo and not hilo.is_alive() and dt < 2, dt
time.sleep(0.2)
sobran = {t.name for t in threading.enumerate()} - antes
assert not sobran, sobran
# el puerto queda libre: se puede volver a prender
srv.iniciar(puerto); assert urllib.request.urlopen("http://127.0.0.1:%d/" % puerto, timeout=5).status == 200
srv.detener()

# --- firewall: comandos que se usan (simulados) ---
llamadas = []
class R:
    returncode, stdout, stderr = 0, "Aceptar.", ""
def fake_run(cmd, **kw):
    llamadas.append(cmd); return R()
g = m["panel_fw_agregar"].__globals__
g["subprocess"].run, run_real = fake_run, g["subprocess"].run
g["IS_WINDOWS"], g["is_admin"] = True, (lambda: True)
okf, msg = m["panel_fw_agregar"](8765)
assert okf and "privada" in msg, msg
add = [c for c in llamadas if "add" in c][0]
for parte in ("dir=in", "action=allow", "protocol=TCP", "localport=8765", "profile=private", "remoteip=localsubnet"):
    assert parte in add, (parte, add)
assert any(x.startswith("program=") for x in add)
assert any("delete" in c for c in llamadas[:1])                   # primero borra la vieja (sin duplicados)
llamadas.clear()
okq, _ = m["panel_fw_quitar"]()
assert okq and llamadas and "delete" in llamadas[0] and "name=%s" % m["PANEL_FW_RULE"] in llamadas[0]
g["is_admin"] = lambda: False
okn, msgn = m["panel_fw_agregar"](8765)
assert not okn and "administrador" in msgn
g["subprocess"].run = run_real

# --- ajustes ---
tmp = tempfile.mkdtemp()
m["load_settings"].__globals__["settings_path"] = lambda: os.path.join(tmp, "ajustes.json")
st = m["load_settings"]()
assert st["panel_on"] is False and st["panel_port"] == 8765 and st["panel_fw"] == 0      # apagado de fábrica
st.update(panel_on=True, panel_port=8800, panel_fw=8800)
m["save_settings"](st)
st2 = m["load_settings"]()
assert st2["panel_on"] is True and st2["panel_port"] == 8800 and st2["panel_fw"] == 8800, st2

# --- la ventana: sección, arranque condicionado y cierre ---
src = open(P, encoding="utf-8").read()
assert '("panel", "Panel para tablet")' in src
assert 'if ST.get("panel_on"):' in src and 'PANEL["srv"].detener()' in src
assert "import http.server                           # se carga recién al activar el panel" in src
print("OK t_1590")
