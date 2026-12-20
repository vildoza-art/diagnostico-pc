# 1.66.9: barras del panel Qt en vivo y con deslizamiento; franja mientras libera; menos cuadros quieto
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
USO = {"mb": 12700}
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 32000, "used_mb": USO["mb"]}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
d.ram_trim = lambda *a, **k: (time.sleep(1.5), {"before": 9000, "after": 7000})[1]
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def a(): root._fly_open(); root.update(); root.after(900, b)
def b():
    w = root._qf["w"]; bar = w.tiles["ram"]["bar"]
    R["f0"] = bar.meta
    USO["mb"] = 24000                     # la RAM sube: en ≤ 2.5 s la barra va hacia 75 %
    R["quieto"] = w.ocupado() is False or w.underMouse()
    root.after(2700, c)
def c():
    w = root._qf["w"]; bar = w.tiles["ram"]["bar"]
    R["meta"] = bar.meta; R["val"] = w.tiles["ram"]["val"].text()
    w.act("ram"); root.after(400, e)
def e():
    bar = root._qf["w"].tiles["ram"]["bar"]
    R["franja"] = bar.an.state().name if hasattr(bar.an.state(), "name") else str(bar.an.state())
    root.after(2200, f)
def f():
    bar = root._qf["w"].tiles["ram"]["bar"]
    R["fin_franja"] = bar.animando() is False or bar.mv.state() == bar.mv.State.Running
    assert abs(R["f0"] - 12700 / 32000) < 0.01, R
    assert abs(R["meta"] - 0.75) < 0.01 and R["val"] == "75 %", R
    assert "Running" in R["franja"], R
    try:
        assert R["quieto"] and not ERR, R
    finally:
        root.after(10, root.destroy)
    print("OK ui_1669"); root.destroy()
root.after(300, a); root.mainloop()
