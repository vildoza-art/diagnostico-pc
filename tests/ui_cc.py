# Chequeo de la PC con la lectura de CoreCycler activada + botón "Ver resultado de CoreCycler"
import importlib.machinery, importlib.util, os, tempfile, json, sys
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
cc = os.path.join(tmp, "CoreCycler"); os.makedirs(os.path.join(cc, "logs"))
open(os.path.join(cc, "logs", "CoreCycler_2026-11-25_23-50-00_PRIME95_SSE.log"), "w", encoding="utf-8").write(
    "Stress test program: ...... PRIME95\nSelected test mode: ....... SSE\n23:50:06 - Set to Core 2 (CPU 4, 5)\n"
    "ERROR: 23:58:31\nERROR: At Core 2 (CPU 4)\nERROR MESSAGE: FATAL ERROR: Rounding was 0.5\nRun time: 0h 9m\n"
    "The following core has thrown an error:\n - 2\n")
json.dump({"cc_on": True, "cc_dir": cc, "co_values": "-10 -5 -15 -5 -15 -10"}, open(os.path.join(tmp, "ajustes.json"), "w"))
class FakeLhm:
    name = "LibreHardwareMonitor"; error = ""
    def open(self): return True
    def snapshot(self): return {("Cpu","R","Temperature","T"): 60.0}
    def close(self): pass
d.SensorReader = FakeLhm; d.HwinfoReader = FakeLhm
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.collect_sysinfo = lambda: ({"cpu":[{"Name":"X"}],"ram":[],"bios":[],"board":[],"gpu":[]}, "")
d.collect_events = lambda since: ({"whea":[],"kp41":[],"bsod":[],"since":since}, "")
root = d.build_ui(); errs = []; R = {}
root.report_callback_exception = lambda e, v, t: errs.append(v)
def find(w, text):
    for c in w.winfo_children():
        try:
            if c.cget("text") == text: return c
        except Exception: pass
        r = find(c, text)
        if r: return r
def textw(w):
    for c in w.winfo_children():
        if c.winfo_class() == "Text": return c
        r = textw(c)
        if r: return r
def fin():
    R["log"] = textw(root).get("1.0", "end"); root.destroy()
root.after(1200, lambda: find(root, "Chequeo de la PC").invoke())
root.after(4500, lambda: find(root, "Opciones avanzadas").invoke())
root.after(5000, lambda: find(root, "Ver resultado de CoreCycler").invoke())
root.after(6000, fin)
root.mainloop()
L = R["log"]
print([l for l in L.splitlines() if "CoreCycler" in l or "→" in l][:8])
assert "CoreCycler: error en Core 2" in L and "de -15 a -12" in L and "NO ESTABLE" in L and not errs, errs
print("TODO OK")
