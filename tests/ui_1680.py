# 1.68.0: el panel Qt corre en un proceso aparte (sin mezclar Qt y Tk): abre, recibe datos, botones, cierra, termina
import importlib.machinery, importlib.util, tempfile, os, sys, time, traceback
os.environ["QT_QPA_PLATFORM"] = "offscreen"
t = tempfile.mkdtemp(); os.environ["DIAGPC_DATA_ROOT"] = t
os.environ.pop("DIAGPC_QT_INPROC", None)
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
import PySide6, shiboken6
os.makedirs(os.path.join(d.DATA_ROOT, "qt"), exist_ok=True)
for m in (PySide6, shiboken6):
    dst = os.path.join(d.DATA_ROOT, "qt", os.path.basename(os.path.dirname(m.__file__)))
    if not os.path.exists(dst):
        os.symlink(os.path.dirname(m.__file__), dst)
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
QF = root._qf
def a():
    import pickle
    pickle.dumps(root._qf_model())                       # los datos tienen que poder viajar al otro proceso
    root._fly_open(); root.update(); R["t0"] = time.time(); root.after(200, b)
def b():
    if QF.get("pid") is None and time.time() - R["t0"] < 8:
        root.after(200, b); return
    R["abrio_s"] = round(time.time() - R["t0"], 2)
    assert QF.get("pid") and QF["w"] is not None and QF["proc"].poll() is None, QF
    assert QF.get("push")                                  # le está mandando los datos
    assert "PySide6.QtWidgets" not in sys.modules          # Qt no se carga en el programa principal
    # un botón del panel llega al programa y se hace acá (en el bucle de Tk)
    llam = []; d_ = dict(QF_ACTS=None)
    root._qf_mensaje(("act", "ram", ()))
    R["ram_busy"] = True
    # cerrar desde el ícono: el panel avisa que se cerró
    root._fly_open(); root.update()
    root.after(1500, c)
def c():
    assert QF["w"] is None, "no se cerró"
    assert QF["proc"].poll() is None                       # el proceso queda (reabre al instante), escondido
    root.after(500, e)
def e():
    root._fly_open(); root.update(); R["t1"] = time.time(); root.after(300, f)
def f():
    assert QF["w"] is not None
    R["reabre_s"] = round(time.time() - R["t1"], 2)
    p = QF["proc"]
    # si el programa desaparece sin avisar, el panel lo anota (con lo último que pasó)
    d.caja("prueba: antes de cortar")
    import socket
    def cortar():
        sk = socket.socket(fileno=os.dup(QF["conn"].fileno())); sk.shutdown(socket.SHUT_RDWR); sk.close()
        root.after(3000, lambda: g(p))
    root.after(300, cortar)
def g(p):
    assert p.poll() is not None, "el proceso del panel no terminó"
    log = open(d.LOG_PATH, encoding="utf-8").read()
    i = log.rfind("se cerró sin avisar")
    assert i > 0 and "prueba: antes de cortar" in log[i:] and "panel: botón ram" in log[i:], log[-1500:]
    assert not ERR
    print("OK ui_1680", R); root.destroy()
root.after(300, a); root.mainloop()
