# 1.67.4: tarjeta "Ver la PC en el celular" y su guía: activar, dirección y QR que se lee
import importlib.machinery, importlib.util, tempfile, os, traceback, subprocess, sys
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
d.panel_ips_locales = lambda: ["192.168.5.234"]
d.PANEL_PORT_DEFAULT = 18765
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
CAP = sys.argv[1] if len(sys.argv) > 1 else None
def card(txt): return next(c for c in root._deck_cards if c._base_text == txt)
def a():
    root.geometry("1280x800+0+0"); root.update()
    for p_ in ("inicio", "pc"):
        root._nav(p_); root.update()
        if p_ == "pc":                                    # 1.70.0: en Mi PC es un botón de la pantalla
            assert d.BTN_PANEL in {h[2][0] for h in root._deck_dict["hits"] if h[1] == "pct"}
            continue
        assert "celular" in {h[2][0] for h in root._deck_dict["hits"] if h[1] == "pcb"}, p_      # 1.75.0
    card(d.BTN_PANEL).invoke(); root.after(600, b)
def b():
  try:
    win = [w for w in root.winfo_children() if w.winfo_class() == "Toplevel" and "celular" in w.title()][0]
    btn = [w for w in win.winfo_children()[0].winfo_children()[2].winfo_children() if w.winfo_class() == "TButton"][0]
    assert btn.cget("text") == "Activar", btn.cget("text")
    btn.invoke(); root.update()
    root.after(800, lambda: c(win))
  except Exception:
    traceback.print_exc(); root.destroy()
def c(win):
  try:
    fr = win.winfo_children()[0]
    qr_l = fr.winfo_children()[3].winfo_children()[0]
    img = qr_l.cget("image"); assert img, "sin QR"
    out = os.path.join(t, "qr.png"); root.tk.call(img, "write", out, "-format", "png")
    r = subprocess.run(["python3", "-c", "import cv2,sys; im=cv2.imread(sys.argv[1]); print(cv2.QRCodeDetector().detectAndDecode(im)[0])", out], capture_output=True, text=True)
    assert r.stdout.strip().startswith("http://192.168.5.234:"), r.stdout + r.stderr
    # 1.68.8: el aviso de abajo cambia de 1 a 2 renglones y la ventana no cambia de alto
    win.update(); h0 = win.winfo_height()
    for txt in ("corto", "un aviso bastante largo " * 8, "corto"):
        notas = [w for w in fr.winfo_children() if w.winfo_class() == "Label" and str(w.cget("height")) == "2"]
        assert notas, "sin nota de alto fijo"
        notas[0].configure(text=txt); win.update()
        assert win.winfo_height() == h0, (h0, win.winfo_height(), txt[:10])
    if CAP:
        win.update(); subprocess.run(["import", "-window", "root", CAP])
    root._guia_cerrar(); root.update()
    assert not ERR
    print("OK ui_1674")
  except Exception:
    traceback.print_exc()
  root.destroy()
root.after(300, a); root.mainloop()
