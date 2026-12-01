import importlib.machinery, importlib.util, os, sys, subprocess, tempfile, shutil, json
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
out = sys.argv[1]; tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
sd = os.path.join(tmp, "sesiones", "20261126_193202_bf6.exe"); os.makedirs(sd)
shutil.copy("/mnt/user-data/uploads/c5aed524-resumen.json", os.path.join(sd, "resumen.json"))

shutil.copy("/tmp/icon32.png", os.path.join(sd, "icono.png"))
open(os.path.join(sd, "informe.html"), "w").write("<html></html>")
class FakeHw:
    name = "HWiNFO"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","CPU [#0]","Temperature","CPU (Tctl/Tdie)"): 66.0}
    def close(self): pass
d.SensorReader = FakeHw; d.HwinfoReader = FakeHw
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.hw_badges = lambda: [("Ryzen 5 9600X", "#c62828"), ("RX 9070 XT", "#c62828"), ("32 GB RAM", "#2d3e55")]
d.is_admin = lambda: True
if os.environ.get("THEME"):
    json.dump({"theme": os.environ["THEME"]}, open(os.path.join(tmp, "ajustes.json"), "w"))
root = d.build_ui()
def shot(name):
    root.update(); subprocess.run(["import", "-window", "root", os.path.join(out, name + ".png")])
ok = {}
def check():
    lbls = []
    def walk(w):
        for c in w.winfo_children():
            try: lbls.append(str(c.cget("text")))
            except Exception: pass
            walk(c)
    walk(root)
    ok["badge"] = any("RX 9070 XT" == t for t in lbls)
    ok["card"] = any(t.startswith("Última partida: BF6") for t in lbls)
pre = os.environ.get("THEME", "def")
def adv_open():
    for c in root.winfo_children():
        pass
    btn = [w for w in root.winfo_children() if str(w.cget("text") if hasattr(w, "cget") and "text" in w.keys() else "").endswith("Opciones avanzadas")]
    btn[0].invoke()
steps = [(1500, check), (1600, lambda: shot(pre + "_ancho")), (1800, adv_open), (2800, lambda: subprocess.run(["import", "-window", "root", os.path.join(out, pre + "_pantalla.png")])),
         (3000, root.destroy)]
for ms, fn in steps: root.after(ms, fn)
root.geometry("1100x720+0+0")
root.mainloop()
print(ok); assert ok == {"badge": True, "card": True}
