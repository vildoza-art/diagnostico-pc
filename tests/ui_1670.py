# 1.67.0: al terminar de cambiar el tamaño se tiran las imágenes viejas y no queda nada en blanco
import importlib.machinery, importlib.util, tempfile, traceback
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def a():
    for w_ in range(900, 1400, 25):
        root.geometry("%dx760" % w_); root.update()
    R["antes"] = len(root._deck_dict["imgs"])
    root.after(3000, b)
def b():
    R["despues"] = len(root._deck_dict["imgs"])
    dk = deck(); vivas = set(root.tk.call("image", "names"))
    blancas = [i for i in dk.find_all() if dk.type(i) == "image" and dk.itemcget(i, "state") != "hidden"
               and dk.itemcget(i, "image") and dk.itemcget(i, "image") not in vivas]
    assert R["despues"] < R["antes"], R
    assert not blancas and not ERR, (blancas[:5], ERR)
    print("OK ui_1670", R); root.destroy()
root.after(400, a); root.mainloop()
