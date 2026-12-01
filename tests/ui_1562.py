import importlib.machinery, importlib.util, tempfile, tkinter as tk
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
root = d.build_ui(); root.geometry("1400x900+0+0")
deck = [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
BAD = []
orig = tk.Misc.update_idletasks
def ui(self):
    try:
        BAD.append(len(deck.find_withtag("dyn")))
    except Exception: pass
    return orig(self)
tk.Misc.update_idletasks = ui
def go():
    BAD.clear(); root._deck_render(); n = len(deck.find_withtag("dyn")); print("calls during render with partial canvas:", [b for b in BAD if b < n], "final", n)
    ps, pset, pd = root._prog
    ps("Probando la red — 10 %", det=True, cancel=lambda: 0); pset(pct=30); pd("ok", "listo", "")
    print("mid-render redraws:", len(BAD)); root.destroy()
root.after(2500, go); root.mainloop()
