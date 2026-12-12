# 1.62.5: campo inválido marcado y sección "Acerca de". Uso: xvfb-run -s "-screen 0 1600x1000x24" python3.12 ui_1625.py SALIDA
import importlib.machinery, importlib.util, tempfile, sys, os, subprocess
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
OUT = sys.argv[1]
root = d.build_ui()
R = {}
def walk(w):
    yield w
    for c in w.winfo_children():
        yield from walk(c)
def p1():
  try:
    _p1()
  except Exception:
    import traceback; traceback.print_exc(); sys.stdout.flush(); os._exit(3)
def _p1():
    root._open_adv(); root.update()
    adv = [w for w in root.winfo_children() if w.winfo_class() == "Toplevel" and w.state() != "withdrawn"][0]
    adv.geometry("900x980+0+0"); root.update()
    R["adv"] = adv
    R["title"] = root.title()
    ents = [w for w in walk(adv) if w.winfo_class() == "TEntry"]
    e = ents[0]
    e.focus_set(); e.delete(0, "end"); e.insert(0, "C:\\juegos\\bf6.exe"); root.update()
    e.event_generate("<FocusOut>"); root.update()
    R["msgs"] = [w.cget("text") for w in walk(adv) if w.winfo_class() == "TLabel" and w.cget("text") in (
        "Sin carpeta: solo bf6.exe",)]
    R["about"] = [w.cget("text") for w in walk(adv) if w.winfo_class() == "TLabel" and "By: Vildoza-art" in str(w.cget("text"))]
    root.after(400, p2)
def p2():
    root.update()
    subprocess.run(["import", "-window", "root", os.path.join(OUT, "campo.png")])
    cv = [w for w in walk(R["adv"]) if w.winfo_class() == "Canvas"]
    for c in cv:
        try: c.yview_moveto(1.0)
        except Exception: pass
    root.update(); root.after(400, p3)
def p3():
  try:
    _p3()
  except BaseException:
    import traceback; traceback.print_exc(); sys.stdout.flush(); os._exit(3)
def _p3():
    root.update()
    subprocess.run(["import", "-window", "root", os.path.join(OUT, "acerca.png")])
    print(R["title"], R["msgs"], R["about"])
    assert R["msgs"] and R["about"] and "By: Vildoza-art" in R["title"]
    print("OK ui_1625"); os._exit(0)
root.after(800, p1)
root.mainloop()
