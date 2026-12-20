# 1.66.8: acciones del panel Qt diferidas al bucle de Tk; doble clic en la versión = uno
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
d.UPDATE_REPO = "x/y"
d.update_check_online = lambda *a, **k: None
d.update_find_local = lambda *a, **k: (None, None)
L = []; _le = d.log_event; d.log_event = lambda *a, **k: (L.append(a[1]), _le(*a, **k))
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def a():
    root._fly_open(); root.update(); root.after(800, b)
def b():
    w = root._qf["w"]
    from PySide6.QtTest import QTest
    from PySide6.QtCore import Qt, QPoint
    c = w.ver.parentWidget(); p = QPoint(c.width() // 2, c.height() // 2)
    QTest.mouseClick(c, Qt.LeftButton, pos=p)
    R["inmediato"] = L.count("Clic en la versión")           # todavía no corrió: espera al bucle de Tk
    QTest.mouseDClick(c, Qt.LeftButton, pos=p)
    root.after(600, c_)
def c_():
    R["despues"] = L.count("Clic en la versión")
    root.after(1500, e)
def e():
    assert R["inmediato"] == 0 and R["despues"] == 1, R
    assert not ERR and root.winfo_exists()
    print("OK ui_1668"); root.destroy()
root.after(300, a); root.mainloop()
