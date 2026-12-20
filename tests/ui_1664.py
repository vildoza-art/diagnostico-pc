# 1.66.4: con botón a la derecha, solo el botón hace la acción; el brillo del borde sigue al pasar el mouse
import importlib.machinery, importlib.util, tempfile, traceback
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def card(txt): return next(c for c in root._deck_cards if c._base_text == txt)
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def a():
    root.geometry("1280x800+0+0"); root.update(); root._nav("juegos"); root.update(); root.after(900, b)
def b():
    dk = deck(); c_ = card(d.BTN_GAME); top = int(dk.canvasy(0))
    assert c_._cta_box, "sin botón"
    n = {"k": 0}; c_.invoke = lambda: n.__setitem__("k", n["k"] + 1)
    x0, y0, x1, y1 = c_._box
    bx = (c_._cta_box[0] + c_._cta_box[2]) // 2; by = (c_._cta_box[1] + c_._cta_box[3]) // 2
    # cuerpo de la tarjeta: brilla el borde pero no hace nada
    dk.event_generate("<Motion>", x=x0 + 40, y=y0 - top + 20); root.update()
    dk.event_generate("<ButtonPress-1>", x=x0 + 40, y=y0 - top + 20)
    dk.event_generate("<ButtonRelease-1>", x=x0 + 40, y=y0 - top + 20); root.update()
    assert n["k"] == 0 and dk.cget("cursor") == ""
    R["n"] = n; R["b"] = (bx, by - top); R["c"] = c_
    root.after(350, c)
def c():
    c_ = R["c"]; dk = deck()
    assert c_._hl and c_._hl > 0.9, c_._hl                     # luz del borde en el cuerpo
    bx, by = R["b"]
    dk.event_generate("<Motion>", x=bx, y=by); root.update()
    assert dk.cget("cursor") == "hand2"
    # soltar sobre el botón sin haber apretado ahí: nada
    dk.event_generate("<ButtonRelease-1>", x=bx, y=by); root.update()
    assert R["n"]["k"] == 0
    dk.event_generate("<ButtonPress-1>", x=bx, y=by); root.update()
    dk.event_generate("<ButtonRelease-1>", x=bx, y=by); root.update()
    assert R["n"]["k"] == 1
    root.after(300, e)
def e():
    assert R["c"]._hl > 0.9 and not ERR
    print("OK ui_1664"); root.destroy()
root.after(300, a); root.mainloop()
