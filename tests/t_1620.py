# 1.62.0: panel para tablet con diseños (Neón, Cockpit, Terminal, Mosaico) e ícono del juego en el cartel "JUGANDO"
import runpy, os, sys, json, time, socket, tempfile, urllib.request, struct, zlib
P = os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw")
m = runpy.run_path(P, run_name="x")
sys.excepthook = sys.__excepthook__
g = m["PanelIconos"].__init__.__globals__
tmp = tempfile.mkdtemp()
g["data_dir"] = lambda n=None: (os.makedirs(os.path.join(tmp, n or ""), exist_ok=True) or os.path.join(tmp, n or ""))

def png_1x1():
    raw = b"\x00\xff\x00\x00\xff"
    def ch(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b"")
PNG = png_1x1()
exe_falso = os.path.join(tmp, "SparkingZERO-Win64-Shipping.exe"); open(exe_falso, "wb").write(b"MZ")
llamadas = []
g["panel_exe_path"] = lambda n: exe_falso if n.lower() == "sparkingzero-win64-shipping.exe" else None
def fake_ps(cmd, timeout=None):
    llamadas.append(cmd)
    destino = cmd.split("Save('")[1].split("'")[0]
    open(destino, "wb").write(PNG); return True, ""
g["run_ps"] = fake_ps

# nombre crudo del .exe en el resumen
L = [("PresentMon [SparkingZERO-Win64-Shipping.exe]", "other", "Cuadros por segundo Displayed (avg)", "FPS", 60.0),
     ("PresentMon [SparkingZERO-Win64-Shipping.exe]", "other", "GPU Busy (avg)", "ms", 15.0)]
r = m["panel_resumir"](L)
assert r["fps_exe"] == "SparkingZERO-Win64-Shipping.exe" and r["fps_app"] == "SparkingZERO", r

ic = m["PanelIconos"]()
assert ic.url("SparkingZERO-Win64-Shipping.exe") is None          # primera vez: se busca en segundo plano
for _ in range(50):
    if ic.get("sparkingzero-win64-shipping"):
        break
    time.sleep(0.05)
u = ic.url("SparkingZERO-Win64-Shipping.exe")
assert u == "/icono/sparkingzero-win64-shipping.png", u
assert len(llamadas) == 1 and ic.get("sparkingzero-win64-shipping") == PNG
# otra vez (y otra instancia): sale del archivo guardado, sin PowerShell
ic2 = m["PanelIconos"]()
ic2.url("SparkingZERO-Win64-Shipping.exe")
for _ in range(50):
    if ic2.get("sparkingzero-win64-shipping"):
        break
    time.sleep(0.05)
assert ic2.get("sparkingzero-win64-shipping") == PNG and len(llamadas) == 1
# juego que no se encuentra: no reintenta en cada pedido
ic.url("NoExiste.exe"); time.sleep(0.3)
assert ic.url("NoExiste.exe") is None and ic.get("noexiste") is None and len(llamadas) == 1

# por el servidor: el ícono se sirve y los datos traen la dirección
m["read_hwinfo_buffer"] = lambda: (None, "x")
s_ = socket.socket(); s_.bind(("127.0.0.1", 0)); puerto = s_.getsockname()[1]; s_.close()
srv = m["PanelServidor"](); srv.metricas.iconos = ic; srv.iniciar(puerto)
b = urllib.request.urlopen("http://127.0.0.1:%d/icono/sparkingzero-win64-shipping.png" % puerto, timeout=5)
assert b.headers["Content-Type"] == "image/png" and b.read() == PNG
try:
    urllib.request.urlopen("http://127.0.0.1:%d/icono/otro.png" % puerto, timeout=5); raise AssertionError
except urllib.error.HTTPError as e:
    assert e.code == 404
srv.detener()

# temas en la página
html = m["PANEL_PAGINA"]
for t in ("steam:", ".t-steam", "neon:", "cockpit:", "terminal:", "mosaico:", ".t-cockpit", ".t-terminal", ".t-mosaico", "function aguja", "function barra", "function relleno", "id=\"c_ram\"", "localStorage", "img class=\"ico\""):
    assert t in html, t
print("OK t_1620")
