# 1.67.3: sin barra de Windows ni franja: minimizar / maximizar / cerrar en el lienzo, arrastre desde arriba
import importlib.machinery, importlib.util, tempfile, os, traceback
os.environ["DIAGPC_BARRA_PRUEBA"] = "1"
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
MOV = []; d.marco_mover = lambda w, borde=None: MOV.append(borde)
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def a(): root.geometry("1200x780+0+0"); root.after(900, b)
def b():
  try:
    dk = deck(); W = dk.winfo_width(); bw = root._barra_bw
    assert not root._barra.winfo_ismapped()                   # sin franja aparte
    assert dk.find_withtag("wbar"), "sin botones"
    def clic(x, y):
        dk.event_generate("<Motion>", x=x, y=y)
        dk.event_generate("<ButtonPress-1>", x=x, y=y); dk.event_generate("<ButtonRelease-1>", x=x, y=y); root.update()
    llam = []; root._cerrar_x = lambda: llam.append("x")
    ic = []; root.iconify = lambda: ic.append(1)
    clic(W - 10, 14); assert llam == ["x"], llam
    clic(W - bw * 3 + 5, 14); assert ic == [1], ic
    clic(500, 14); assert MOV == [None], MOV                  # arrastrar desde arriba
    clic(500, 1); assert MOV[-1] == "n", MOV                  # borde de arriba: agrandar
    clic(60, 40); assert MOV[-1] is None and len(MOV) == 3    # desde el logo
    pg = root._nav_page()
    dk.event_generate("<Motion>", x=W - 10, y=14); root.update()
    assert any(dk.itemcget(i, "fill") == "#c42b1c" for i in dk.find_withtag("wbar") if dk.type(i) == "rectangle")
    # 1.68.4: la flecha de agrandar (borde de arriba) no queda puesta al salir del borde
    dk.event_generate("<Motion>", x=500, y=1); root.update()
    assert dk.cget("cursor") == "sb_v_double_arrow", dk.cget("cursor")
    dk.event_generate("<Motion>", x=500, y=14); root.update()
    assert dk.cget("cursor") == "", dk.cget("cursor")
    dk.event_generate("<Motion>", x=500, y=1); root.update()
    dk.event_generate("<Motion>", x=500, y=300); root.update()
    assert dk.cget("cursor") != "sb_v_double_arrow", dk.cget("cursor")
    assert not ERR
    print("OK ui_1671")
  except Exception:
    traceback.print_exc()
  root.destroy()
root.after(300, a); root.mainloop()
