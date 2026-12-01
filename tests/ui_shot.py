import importlib.machinery, importlib.util, os, sys, subprocess, tempfile
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
out = sys.argv[1]; tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
class FakeLhm:
    name = "LibreHardwareMonitor"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","R","Temperature","T"): 0.0}
    def close(self): pass
class FakeHw:
    name = "HWiNFO"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","CPU [#0]","Temperature","CPU (Tctl/Tdie)"): 66.0}
    def close(self): pass
d.SensorReader = FakeLhm; d.HwinfoReader = FakeHw
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.IS_WINDOWS = True; d.is_admin = lambda: False      # para ver el aviso de administrador
root = d.build_ui()
def find(w, text):
    for c in w.winfo_children():
        try:
            if c.cget("text") == text: return c
        except Exception: pass
        r = find(c, text)
        if r: return r
def shot(name):
    root.update(); subprocess.run(["import", "-window", "root", os.path.join(out, name + ".png")])
steps = [(1500, lambda: shot("ancho")),
         (1700, lambda: find(root, "Opciones avanzadas").invoke()),
         (2600, lambda: shot("ancho_avanzado")),
         (2800, lambda: root.geometry("480x760")),
         (3800, lambda: shot("angosto_avanzado")),
         (4000, lambda: find(root, "▾ Ocultar opciones avanzadas").invoke()),
         (4800, lambda: shot("angosto")),
         (5000, root.destroy)]
for ms, fn in steps: root.after(ms, fn)
root.geometry("1100x720+0+0")
root.mainloop()
print("ajustes guardados:", open(os.path.join(tmp, "ajustes.json")).read().replace("\n", " "))
