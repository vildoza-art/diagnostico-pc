import importlib.machinery, importlib.util, os, sys, tempfile, json, traceback, subprocess
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
if os.environ.get("THEME"): json.dump({"theme": os.environ["THEME"]}, open(os.path.join(tmp, "ajustes.json"), "w"))
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.notify_error = lambda *a, **k: print("NOTIFY", a)
d.steam_recent = lambda n=5: []
mode = sys.argv[1]
d.net_link = lambda: {"cable": {"kind": "cable", "band": None, "signal": None},
                      "w5": {"kind": "wifi", "band": 5.0, "signal": 92},
                      "w24": {"kind": "wifi", "band": 2.4, "signal": 40},
                      "none": {"kind": None, "band": None, "signal": None}}[mode]
def fake_net(cancel=None, on_progress=None, phase_s=10):
    import time as tt
    for x in range(10):
        on_progress and on_progress(x + 1, 10, "ping"); tt.sleep(0.05)
    ph = {"idle": {"med": 12.0, "jit": 3.0, "loss": 0.0, "n": 40}, "down": {"med": 16.0, "jit": 3, "loss": 0, "n": 40},
          "up": {"med": 18.0, "jit": 4, "loss": 0, "n": 40}}
    return {"gw": "192.168.5.1", "phases": ph, "mbps": {"down": 287.0, "up": 48.0}, "err": None,
            "grade": d.net_grade(ph["idle"], ph["down"], ph["up"])}
d.net_quick_test = fake_net
root = d.build_ui()
root.report_callback_exception = lambda *a: traceback.print_exception(*a)
def chk():
    root.update(); subprocess.run(["import", "-window", "root", sys.argv[2]])
import tkinter as tk
def click_red():
    def find(w):
        for c in w.winfo_children():
            try:
                if c.cget("text") == "Red": return c
            except Exception: pass
            r = find(c)
            if r: return r
    w = find(root)
    if w and len(sys.argv) > 3: w.event_generate("<Button-1>")
for ms, fn in [(1500, root._fly_open), (2200, click_red), (4500, chk), (4800, root.destroy)]: root.after(ms, fn)
root.mainloop()
print("done", mode)
