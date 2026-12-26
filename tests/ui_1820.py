# 1.82.0: el cartel en pantalla. Se ve solo cuando algo falla; el resto del tiempo la ventana está oculta
import importlib.machinery, importlib.util, sys, os, tempfile, tkinter as tk
l = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
s = importlib.util.spec_from_loader("diag", l); d = importlib.util.module_from_spec(s); l.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
PRE = sys.argv[1] if len(sys.argv) > 1 else None
root = tk.Tk(); root.geometry("1920x1080+0+0"); root.configure(bg="#3c5a3a"); root.update()
from PIL import ImageGrab
ERR = []; root.report_callback_exception = lambda *a: ERR.append(a)
for esc in (1.0, 1.3, 2.0):
    log = []; h = d.LiveHud(root, scale=esc, vis_log=log); h.saludado = True; root.update()      # el saludo se prueba en ui_1850
    niveles = {}
    h.state.levels = lambda *a, **k: dict({x: 0 for x in d.HUD_ITEMS}, **niveles)
    for i in range(20): h.tick(now=1000.0 + i)
    root.update(); assert not h.win.winfo_viewable() and not log, "todo bien: oculto"
    h.state.det.update(ms=180.0, temp=("Placa de video", 84), libre=1500, lost=3, ping=140, vram=False)
    T = 2000.0
    for k, lv in (("CPU", 1), ("GPU", 1), ("RAM", 1), ("Temp", 1), ("Red", 2), ("Tirones", 2)):
        niveles.clear(); niveles[k] = lv; T += 100
        h.tick(now=T); root.update(); assert h.win.winfo_viewable(), k
        cv = h.cv; tit = [i for i in cv.find_all() if cv.type(i) == "text"]; assert cv.itemcget(tit[0], "text") == d.hud_mensaje(k, lv, h.state.det)[0]
        linea = [cv.coords(i)[0] for i in cv.find_all() if cv.type(i) == "line"][0]
        assert all(cv.bbox(i)[2] < linea and cv.bbox(i)[1] >= 0 and cv.bbox(i)[3] <= h.h for i in tit), ("texto dentro", k, esc)
        assert max(cv.bbox(i)[2] for i in cv.find_all() if cv.type(i) == "image") < h.w
        x, y = h.win.winfo_rootx(), h.win.winfo_rooty(); assert 0 <= x and x + h.w <= 1920 and h.win.winfo_width() == h.w, (x, h.w)
        if PRE: ImageGrab.grab(bbox=(x - 12, y - 12, x + h.w + 12, y + h.h + 12)).save("%s%s_%s.png" % (PRE, esc, k))
        niveles.clear(); h.tick(now=T + 7); root.update(); assert not h.win.winfo_viewable()
    assert len(log) == 6 and all(b == a + 7 for a, b in log), log
    h.close()
h = d.LiveHud(root, fixed=True); h.tick(now=1000.0); root.update(); assert h.win.winfo_viewable()
if PRE: x, y = h.win.winfo_rootx(), h.win.winfo_rooty(); ImageGrab.grab(bbox=(x - 12, y - 12, x + h.w + 12, y + h.h + 12)).save(PRE + "fijo.png")
h.close()
h = d.LiveHud(root, corner=d.HUD_CORNERS[-1]); h.muestra(); root.update(); assert h.win.winfo_viewable()
root.after(8200, root.quit); root.mainloop(); assert not h.win.winfo_exists(), "el ejemplo se cierra solo"
root.destroy(); assert not ERR, ERR; print("OK ui_1820")
