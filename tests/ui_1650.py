# 1.65.0: panel de la bandeja con Qt (offscreen): abre, muestra los datos, acciones, cierra; sin Qt cae al de Tk
import os as _os; _os.environ["DIAGPC_QT_INPROC"] = "1"
import importlib.machinery, importlib.util, tempfile, os, sys, time, traceback
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
import PySide6, shiboken6
os.makedirs(os.path.join(t, "qt"))
for m in (PySide6, shiboken6):
    os.symlink(os.path.dirname(m.__file__), os.path.join(t, "qt", os.path.basename(os.path.dirname(m.__file__))))
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
R = {}
CAP = sys.argv[1] if len(sys.argv) > 1 else None
def a():
    assert d.qt_instalado()
    root._fly_open(); root.update()
    R["abierto"] = root._qf["w"] is not None
    root.after(900, b)
def b():
    w = root._qf["w"]
    m = root._qf_model()
    R["ram"] = m["ram"]["value"]; R["disk"] = m["disk"]["value"]; R["game"] = m["game"]["text"]
    R["ver"] = m["ver"][0]; R["net"] = m["net"]["sub"][:20]
    assert w.tiles["ram"]["val"].text() == m["ram"]["value"] and w.btn["game"]["t"].text() == "Medir un juego"
    assert w.btn["game"]["zone"].isVisible() is not None
    if CAP:
        w.grab().save(CAP)
    # la versión de abajo es un botón: busca o instala
    llam = []
    root._qf_acts_ver = None
    w.api["acts"]["ver"] = lambda: llam.append(1)
    w.act("ver")
    R["ver_boton"] = llam == [1]
    # tocar adentro (un texto, no un botón) no lo cierra
    w.ver_foco()
    R["sigue_tras_ver_foco_rapido"] = root._qf["w"] is not None
    # resultado de liberar RAM se ve en el cuadro
    root._qf["ram_res"] = ("RAM liberada: 2.0 GB", True, 30.0)
    w.refrescar()
    R["ram_tras"] = w.tiles["ram"]["val"].text(); R["ram_sub"] = w.tiles["ram"]["sub"].text()
    w.cerrar()
    root.after(700, c)
def c():
    R["cerrado"] = root._qf["w"] is None
    R["pump_para"] = True
    root.after(800, e)
def e():
    R["pump_detenido"] = root._qf["pump"] is None
    # cierre por clic en el ícono: no se vuelve a abrir enseguida
    root._fly_open(); root.update()
    R["reabre0"] = root._qf["w"] is not None
    root._fly_open(); root.update()
    root.after(600, f)
def f():
    root._fly_open(); root.update()
    R["reabre"] = root._qf["w"] is not None
    root._fly_open(); root.update()
    # sin Qt: panel de Tk
    root._qf["fallo"] = True
    root.after(800, g)
def g():
    root._fly_open(); root.update()
    import tkinter as tk
    R["tk"] = any(isinstance(x, tk.Toplevel) and x.overrideredirect() for x in root.winfo_children())
    print(R, "errores", len(ERR))
    assert R["ver_boton"] and R["abierto"] and R["sigue_tras_ver_foco_rapido"] and R["ram_tras"] == "30 %" and "liberada" in R["ram_sub"]
    assert R["cerrado"] and R["pump_detenido"] and R["reabre"] and R["tk"] and not ERR
    print("OK ui_1650"); os._exit(0)
root.after(20000, lambda: (print("timeout", R), os._exit(1)))
root.after(800, a); root.mainloop()
