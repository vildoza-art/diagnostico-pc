# 1.64.0: barra lateral con secciones, tarjetas por sección, fundido del brillo, panel con íconos de degradado
import importlib.machinery, importlib.util, tempfile, os, time, traceback
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
R = {}
def card(txt): return next(c for c in root._deck_cards if c._base_text == txt)
def shown(c): return c._box[2] > c._box[0]
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def a():
    root.geometry("1180x760+0+0"); root.update(); root.after(1000, b)
def b():
    dk = deck()
    assert root._nav_page() == "inicio"
    assert shown(card(d.BTN_GAME)) and not shown(card(d.BTN_PCM)) and not shown(card(d.BTN_NET))
    nav = {data[0]: box for box, kind, data in root._side_hits() if kind == "nav"}
    for k in ("inicio", "juegos", "pc", "red", "chequeo", "informes", "opciones", "detalles", "reportar"):
        assert k in nav, k
    x0, y0, x1, y1 = nav["pc"]
    top = int(dk.canvasy(0))
    dk.event_generate("<Motion>", x=x0 + 30, y=y0 - top + 10); root.update()
    dk.event_generate("<ButtonRelease-1>", x=x0 + 30, y=y0 - top + 10); root.update()
    R["page_after_click"] = root._nav_page()
    root.after(300, c)
def c():
    assert R["page_after_click"] == "pc"
    # 1.70.0: Mi PC es el gabinete; sus acciones son botones de la pantalla (las tarjetas no se ven)
    assert not any(shown(card(t_)) for t_ in (d.BTN_PCM, d.BTN_RAM, d.BTN_REFRESH))
    assert {"PC Manager", "Refrescar PC"} <= {h[2][0] for h in root._deck_dict["hits"] if h[1] == "pct"}
    assert not shown(card(d.BTN_GAME))
    # las tarjetas escondidas no se ven en el lienzo
    dk = deck()
    g = card(d.BTN_GAME)
    assert all(dk.itemcget(i, "state") == "hidden" for i in dk.find_withtag(g._tag))
    for p_, want in (("juegos", d.BTN_GAME),):
        root._nav(p_); root.update()
        assert shown(card(want)), p_
        assert sum(shown(c_) for c_ in root._deck_cards) == 1, p_
    root._nav("red"); root.update()                         # 1.71.0: Red es el paisaje; sin tarjetas, con su botón
    assert not any(shown(c_) for c_ in root._deck_cards) and "Probar la red" in {h[2][0] for h in root._deck_dict["hits"] if h[1] == "pcb"}
    root._nav("informes"); root.update()                    # 1.73.0: el gráfico, sin tarjetas
    assert not any(shown(c_) for c_ in root._deck_cards)
    root._nav("chequeo"); root.update()                     # 1.72.0: la rueda
    assert not any(shown(c_) for c_ in root._deck_cards) and "Revisar mi PC" in {h[2][0] for h in root._deck_dict["hits"] if h[1] == "pcb"}
    root._nav("juegos"); root.update()
    # fundido del brillo al pasar el mouse
    c_ = card(d.BTN_GAME); x0, y0, x1, y1 = c_._box
    dk.event_generate("<Motion>", x=x0 + 40, y=y0 - int(dk.canvasy(0)) + 20); root.update()
    R["h0"] = c_._hl
    root.after(300, e)
def e():
    R["h1"] = card(d.BTN_GAME)._hl
    # muchas medidas de ventana (se juntan imágenes y se tiran las viejas) y volver a mostrar todo: sin errores
    root._nav("pc"); root.update()
    for w_ in range(900, 1400, 12):
        root.geometry("%dx760" % w_); root.update()
    for p_ in ("inicio", "juegos", "pc", "red", "chequeo", "informes", "inicio"):
        root._nav(p_); root.update()
        root.event_generate("<FocusIn>"); root.update()
        dk = deck()
        for c_ in root._deck_cards:                       # escondidas: sin imágenes colgadas (Tk podría borrarlas)
            if not shown(c_):
                assert all(dk.itemcget(i, "image") == "" for i in dk.find_withtag(c_._tag) if dk.type(i) == "image"), p_
    root._fly_open(); root.update(); root.after(700, f)
def f():
    import tkinter as tk
    p = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel) and w.overrideredirect()]
    R["panel"] = bool(p)
    log_ = ""
    for dp, _dn, fn in os.walk(t):
        for f_ in fn:
            if f_ == "error_log.txt":
                log_ += open(os.path.join(dp, f_), encoding="utf-8", errors="replace").read()
    R["warn_dibujo"] = "No se pudo dibujar" in log_
    print(R, "errores", len(ERR))
    assert not R["warn_dibujo"], log_[-1500:]
    assert R["h0"] < 1.0 and R["h1"] == 1.0 and R["panel"] and not ERR
    print("OK ui_1640"); os._exit(0)
def guard():
    print("timeout", R); os._exit(1)
root.after(15000, guard)
root.after(600, a); root.mainloop()
