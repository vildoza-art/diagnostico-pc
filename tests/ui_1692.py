# 1.69.2: Inicio con "Medir un juego" grande y "Jugado últimamente" al lado; angosta: uno debajo del otro
import importlib.machinery, importlib.util, tempfile, traceback, time, subprocess, sys
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
ahora = time.time()
REC = [{"name": n, "exe": n.lower() + ".exe", "exes": [n.lower() + ".exe"], "last": ahora - 3600 * (i + 1), "mins": 60,
        "running": False, "src": "Steam", "appid": str(i), "dir": n} for i, n in enumerate(("Uno", "Dos", "Tres", "Cuatro", "Cinco"))]
d.steam_recent = lambda n=5: []
d.juegos_recientes = lambda *a, **k: [dict(x) for x in REC]
CAP = sys.argv[1] if len(sys.argv) > 1 else None
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def card(txt): return next(c for c in root._deck_cards if c._base_text == txt)
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def textos(): dk = deck(); return [dk.itemcget(i, "text") for i in dk.find_all() if dk.type(i) == "text" and dk.itemcget(i, "state") != "hidden"]
def a():
    root.geometry("1280x800+0+0"); root.update(); root._nav("inicio"); root.update(); root.after(2500, b)
def b():
  try:
    tx = textos()
    assert "Jugado últimamente" in tx and "ÚLTIMA PARTIDA" not in tx and "ÚLTIMO JUEGO" not in tx, tx
    nombres = [x for x in ("Uno", "Dos", "Tres", "Cuatro", "Cinco") if x in tx]
    assert len(nombres) == 5, nombres                                      # 1.75.0: el último en la tarjeta grande y 4 al lado
    g = card(d.BTN_GAME); assert g._hero
    gx0, gy0, gx1, gy1 = g._box; px0, py0, px1, py1 = max((h[0] for h in root._deck_dict["hits"] if h[1] == "tile"), key=lambda b: b[2]); px0 = gx0
    assert gx1 - gx0 < 0.7 * (px1 - px0), g._box                 # al lado de la lista
    assert py0 > gy1                                                        # los relojes, abajo
    cb = g._cta_box; assert cb and cb[3] <= gy1 and cb[1] > (gy0 + gy1) // 2 - 10, (cb, g._box)   # botón abajo
    # el botón grande hace la acción; el cuerpo no
    dk = deck(); top = int(dk.canvasy(0)); n = {"k": 0}; g.invoke = lambda: n.__setitem__("k", n["k"] + 1)
    bx, by = (cb[0] + cb[2]) // 2, (cb[1] + cb[3]) // 2 - top
    dk.event_generate("<Motion>", x=gx0 + 30, y=gy0 - top + 20); root.update()
    dk.event_generate("<ButtonPress-1>", x=gx0 + 30, y=gy0 - top + 20); dk.event_generate("<ButtonRelease-1>", x=gx0 + 30, y=gy0 - top + 20); root.update()
    assert n["k"] == 0
    dk.event_generate("<Motion>", x=bx, y=by); root.update()
    dk.event_generate("<ButtonPress-1>", x=bx, y=by); dk.event_generate("<ButtonRelease-1>", x=bx, y=by); root.update()
    assert n["k"] == 1, n
    # 1.69.3: sin flechita; el botón "Opciones" abre el menú de la medición
    assert dk.itemcget(g._items["chev"], "state") == "hidden" and dk.itemcget(g._items["sep"], "state") == "hidden"
    ob = g._opt_box; assert ob and ob[0] > cb[2], (ob, cb)
    antes = [w for w in root.winfo_children() if w.winfo_class() == "Toplevel" and w.winfo_ismapped()]
    ox, oy = (ob[0] + ob[2]) // 2, (ob[1] + ob[3]) // 2 - top
    dk.event_generate("<Motion>", x=ox, y=oy); root.update()
    dk.event_generate("<ButtonPress-1>", x=ox, y=oy); dk.event_generate("<ButtonRelease-1>", x=ox, y=oy); root.update()
    root.after(400); root.update()
    menus = [w for w in root.winfo_children() if w.winfo_class() == "Toplevel" and w.winfo_ismapped() and w not in antes]
    assert menus, "no abrió el menú de opciones"
    for w in menus: w.destroy()
    assert n["k"] == 1
    if CAP: subprocess.run(["import", "-window", "root", CAP + "_ancha.png"])
    # Juegos: la tarjeta vuelve a ser normal (ancho completo)
    root._nav("juegos"); root.update()
    assert not g._hero and g._box[2] - g._box[0] > 0.9 * (px1 - px0), g._box
    root._nav("inicio"); root.geometry("700x800+0+0"); root.update(); root.after(900, c)
  except Exception:
    traceback.print_exc(); root.destroy()
def c():
  try:
    g = card(d.BTN_GAME); dk = deck()
    w = dk.winfo_width()
    assert g._box[2] - g._box[0] > 0.6 * (w - 64 - 44), (g._box, w)      # angosta: ancho completo
    assert "Jugado últimamente" in textos()
    if CAP: subprocess.run(["import", "-window", "root", CAP + "_angosta.png"])
    # midiendo: la tarjeta grande muestra el progreso sin botón
    root.geometry("1280x800+0+0"); root.update()
    root._prog_show_test = True
    R["ok"] = True
  except Exception:
    traceback.print_exc()
  root.after(300, fin)
def fin():
    assert not ERR
    if R.get("ok"): print("OK ui_1692")
    root.destroy()
root.after(300, a); root.mainloop()
