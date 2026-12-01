import importlib.machinery, importlib.util, os, tempfile, json
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
class FakeLhm:
    name = "LibreHardwareMonitor"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","R","Temperature","T"): 60.0}
    def close(self): pass
d.SensorReader = FakeLhm; d.HwinfoReader = FakeLhm
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.collect_sysinfo = lambda: ({"cpu":[{"Name":"X"}],"ram":[{"DeviceLocator":"A2","Capacity":17179869184,"ConfiguredClockSpeed":6000}]*2,"bios":[],"board":[],"gpu":[]}, "")
d.collect_events = lambda since: ({"whea":[],"kp41":[{"t":"2026-11-22T12:29:17","bug":"0","btn":"0"}],"bsod":[],"since":since}, "")
def run(actions, until):
    root = d.build_ui(); errs = []
    orig = root.report_callback_exception
    root.report_callback_exception = lambda e, v, t: (errs.append(v), orig(e, v, t))
    def find(w, text):
        for c in w.winfo_children():
            try:
                if c.cget("text") == text: return c
            except Exception: pass
            r = find(c, text)
            if r: return r
    def textw(w=None):
        w = w or root
        for c in w.winfo_children():
            if c.winfo_class() == "Text": return c
            r = textw(c)
            if r: return r
    res = {}
    for ms, fn in actions(root, find, res): root.after(ms, fn)
    def fin():
        res["log"] = textw().get("1.0", "end"); res["errs"] = errs
        root.event_generate("<<Cerrar>>")
        for c in root.protocol("WM_DELETE_WINDOW").split(): pass
        root.tk.call(root.protocol("WM_DELETE_WINDOW"))     # cierre normal (guarda ajustes)
    root.after(until, fin); root.after(until + 15000, root.destroy)
    root.mainloop(); return res
def acts1(root, find, res):
    def set_target():
        find(root, "Opciones avanzadas").invoke()
        def walk(w):
            for c in w.winfo_children():
                if c.winfo_class() == "TCombobox" and "Automático" in str(c.cget("values")): return c
                r = walk(c)
                if r: return r
        sp = walk(root); res["target_before"] = sp.get(); sp.set("144")
    return [(1200, lambda: find(root, "Chequeo de la PC").invoke()), (1500, set_target)]
r1 = run(acts1, 5000)
L = r1["log"]
print("chequeo -> sistema leído:", "Sistema leído" in L, "| informe:", "INFORME DE DIAGNÓSTICO" in L, "| reinicio sin código:", "Reinicios sin código de error" in L, "| errores Tk:", r1["errs"])
st = json.load(open(os.path.join(tmp, "ajustes.json"))); print("ajustes guardados:", st)
print("objetivo al abrir por primera vez:", r1.get("target_before"))
assert r1.get("target_before") == "Automático" and st["target"] == 144 and "INFORME DE DIAGNÓSTICO" in L and not r1["errs"]
def acts2(root, find, res):
    def check():
        find(root, "Opciones avanzadas").invoke()
        def walk(w):
            for c in w.winfo_children():
                if c.winfo_class() == "TCombobox" and "Automático" in str(c.cget("values")): return c
                r = walk(c)
                if r: return r
        res["target_shown"] = walk(root).get()
    return [(1200, check), (1500, lambda: find(root, "Ver resultados").invoke())]
r2 = run(acts2, 3500)
print("al reabrir, objetivo de FPS:", r2["target_shown"], "| ver resultados sin informes:", "Todavía no hay informes" in r2["log"])
assert r2["target_shown"] == "144"
print("TODO OK")
