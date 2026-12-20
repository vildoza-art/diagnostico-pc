# 1.66.5: maximizada o minimizada no cuenta como "en la bandeja" al reabrir después de actualizar
import importlib.machinery, importlib.util, tempfile
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
root = d.build_ui()
def a():
    root.update()
    for st, want in (("normal", False), ("zoomed", False), ("iconic", False), ("withdrawn", True)):
        root.state = (lambda v: (lambda *a_: v))(st)
        assert root._ventana_en_bandeja() is want, st
    print("OK ui_1665"); root.destroy()
root.after(300, a); root.mainloop()
