# Simula el escalado de Windows: 'tk scaling' = ppp/72 y fuentes en puntos (como Segoe UI 9 en Windows).
import importlib.machinery, importlib.util, os, sys, tempfile, time, subprocess, tkinter
from tkinter import font as tkfont
DPI = float(sys.argv[1]); OUT = sys.argv[2]; NAME = sys.argv[3]
os.environ["DIAGPC_DATA_ROOT"] = tempfile.mkdtemp()
_orig = tkinter.Tk.__init__
def init(self, *a, **k):
    _orig(self, *a, **k)
    self.tk.call("tk", "scaling", DPI / 72.0)
    for n in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont", "TkCaptionFont", "TkSmallCaptionFont", "TkIconFont", "TkTooltipFont"):
        tkfont.nametofont(n, root=self).configure(size=9)
    tkfont.nametofont("TkFixedFont", root=self).configure(size=10)
tkinter.Tk.__init__ = init
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
class F:
    name = "HWiNFO"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","C","Temperature","CPU (Tctl/Tdie)"): 60.0}
    def close(self): pass
d.SensorReader = F; d.HwinfoReader = F
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.collect_sysinfo = lambda: (time.sleep(4) or {"cpu":[],"ram":[],"bios":[],"board":[],"gpu":[]}, "")
d.collect_events = lambda since: ({"whea":[],"kp41":[],"bsod":[],"since":since}, "")
d.IS_WINDOWS = True; d.is_admin = lambda: False     # mostrar el aviso amarillo
root = d.build_ui()
def find(w, text):
    for c in w.winfo_children():
        try:
            if c.cget("text") == text: return c
        except Exception: pass
        r = find(c, text)
        if r: return r
def shot(tag):
    root.update(); subprocess.run(["import", "-window", "root", os.path.join(OUT, "%s_%s.png" % (NAME, tag))])
def info():
    print("%s: escala de la interfaz %.2f | ventana %dx%d px en pantalla %dx%d" % (NAME, float(root.tk.call("tk", "scaling")) / (96 / 72.0),
          root.winfo_width(), root.winfo_height(), root.winfo_screenwidth(), root.winfo_screenheight()))
steps = [(1800, info), (1900, lambda: find(root, "Chequeo de la PC").invoke()), (2600, lambda: shot("principal")),
         (5600, lambda: find(root, "Opciones avanzadas").invoke()), (6800, lambda: shot("avanzado")), (7000, root.destroy)]
for ms, fn in steps: root.after(ms, fn)
root.mainloop()
