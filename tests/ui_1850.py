# 1.85.0: el indicador saluda una vez al empezar a jugar; informe: si la PC aguanta en partidas largas
import importlib.util, os, tempfile, tkinter as tk
from importlib.machinery import SourceFileLoader
l = SourceFileLoader("d", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
d = importlib.util.module_from_spec(importlib.util.spec_from_loader("d", l)); l.exec_module(d); d.APP_DIR = d.DATA_ROOT = tempfile.mkdtemp()
import sys, traceback; sys.excepthook = lambda *a: (traceback.print_exception(*a), os._exit(1))
root = tk.Tk(); d.icon = lambda *a, **k: ""
def corre(jug, spike=lambda i: 0.0, fijo=False):
    H = d.LiveHud(root, fixed=fijo); r = []
    for i in range(len(jug)): r.append((H.tick(None, None, None, None, spike(i), 1000 + i, (150.0, 0.9), jug[i])[1], H.dib[0])); root.update()
    H.close(); return r
r = corre([False] * 5 + [True] * 60); vis = [i for i, x in enumerate(r) if x[0]]
assert vis == list(range(14, 20)) and r[14][1] == "Midiendo tu partida", vis                  # a los 10 s de jugar, 6 segundos, una sola vez
r = corre([True] * 5 + [False] * 5 + [True] * 12 + [False] * 5 + [True] * 30); vis = [i for i, x in enumerate(r) if x[0]]; assert vis and vis[0] == 19 and vis[-1] == 21, vis   # sale del juego: se va y no repite
r = corre([True] * 40, lambda i: 250.0 if i == 11 else 0.0); assert r[9][1] == "Midiendo tu partida" and r[12][1].startswith("Tirón") and r[12][0], r[9:14]    # un aviso de verdad le gana
# aguante
def fp(n, fin, tg=60, k0=1000): return {"per_sec": [[k0 + i, 150 if i < n / 2 else fin] for i in range(n)], "sens_sec": {k0 + i: [50, 90, 65 if i < n / 2 else tg + 5, 58 if i < n / 2 else tg] for i in range(n)}, "out_ranges": [(k0, k0 + 5, "carga")]}
assert d.aguante_texto(fp(900, 90)) == "" and "Aguantó bien los 29 minutos: 150 FPS al principio y 148 al final" in d.aguante_texto(fp(1800, 148))
assert "el calor" in d.aguante_texto(fp(2400, 110, 88)) and "no lo explican" in d.aguante_texto(fp(2400, 110, 62)); print(d.aguante_texto(fp(2400, 110, 88)))
x = fp(2400, 110); x["sens_sec"] = {}; assert "°C" not in d.aguante_texto(x); print("OK ui_1850")
