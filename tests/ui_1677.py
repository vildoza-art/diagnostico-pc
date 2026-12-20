# 1.67.7: PC Manager con barra propia (minimizar / cerrar) y estilo Steam
import importlib.machinery, importlib.util, tempfile, os, traceback
os.environ["DIAGPC_BARRA_PRUEBA"] = "1"
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
MOV = []; d.marco_mover = lambda w, borde=None: MOV.append(w)
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def a():
    root.geometry("1200x780+0+0"); root._nav("pc"); root.update()
    next(c for c in root._deck_cards if c._base_text == d.BTN_PCM).invoke(); root.after(1500, b)
def b():
  try:
    w = [x for x in root.winfo_children() if x.winfo_class() == "Toplevel" and "PC Manager" in x.title()][0]
    h = w.winfo_children()[0]
    assert h.winfo_class() == "Frame" and h.winfo_ismapped()
    lab, cv = h.winfo_children()[0], h.winfo_children()[1]
    lab.event_generate("<ButtonPress-1>", x=40, y=10); root.update()
    assert MOV and MOV[-1] is w
    W = int(cv.cget("width"))
    cv.event_generate("<Motion>", x=W - 5, y=10); root.update()
    assert any(cv.itemcget(i, "fill") == "#c42b1c" for i in cv.find_all() if cv.type(i) == "rectangle")
    cv.event_generate("<ButtonPress-1>", x=W - 5, y=10); cv.event_generate("<ButtonRelease-1>", x=W - 5, y=10); root.update()
    assert w.state() == "withdrawn", w.state()
    # Opciones: también con barra propia (solo cerrar)
    [x for x in root.winfo_children() if x.winfo_class() == "TButton" and x.cget("text") == d.ADV_BUTTON][0].invoke()
    root.update()
    adv = [x for x in root.winfo_children() if x.winfo_class() == "Toplevel" and "Opciones" in x.title()][0]
    ha = [c for c in adv.winfo_children() if c.winfo_class() == "Frame" and any(
        x.winfo_class() == "Canvas" for x in c.winfo_children())][0]
    assert ha.winfo_ismapped() and int(ha.winfo_children()[1].cget("width")) == root._barra_bw
    # lista de secciones: se ve una sola por vez
    cvs = [c for c in adv.winfo_children() if c.winfo_class() == "Canvas"][0]
    lfs = [c for c in cvs.winfo_children()[0].winfo_children() if c.winfo_class() == "TLabelframe"]
    root._adv_show("panel"); root.update()
    vis = [c.cget("text").strip() for c in lfs if c.winfo_ismapped()]
    assert vis == ["PANEL PARA TABLET"], vis
    assert not ERR
    print("OK ui_1677")
  except Exception:
    traceback.print_exc()
  root.destroy()
root.after(300, a); root.mainloop()
