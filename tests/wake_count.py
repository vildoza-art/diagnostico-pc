# Cuenta cuántas veces por segundo la ventana se despierta sola en reposo (temporizadores de Tk).
import importlib.machinery, importlib.util, os, sys, tempfile
os.environ["DIAGPC_DATA_ROOT"] = tempfile.mkdtemp()
loader = importlib.machinery.SourceFileLoader("diag", sys.argv[1])
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
class F:
    name = "HWiNFO"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","C","Temperature","CPU (Tctl/Tdie)"): 60.0}
    def close(self): pass
d.SensorReader = F; d.HwinfoReader = F
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
import tkinter
calls = {"n": 0, "on": False}
orig_after = tkinter.Misc.after
def counting_after(self, ms, func=None, *args):
    if calls["on"] and func is not None: calls["n"] += 1
    return orig_after(self, ms, func, *args)
tkinter.Misc.after = counting_after
root = d.build_ui()
def start(): calls["on"] = True
def stop():
    print("temporizadores programados en 20 s de reposo: %d (%.1f por segundo)" % (calls["n"], calls["n"] / 20.0)); root.destroy()
orig_after(root, 15000, start); orig_after(root, 35000, stop)
root.mainloop()
