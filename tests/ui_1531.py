import importlib.machinery, importlib.util, os, sys, tempfile, json, traceback, subprocess
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.steam_recent = lambda n=5: []
d.hvci_state = lambda: True
d.game_settings_check = lambda: [("gamemode", "Modo Juego de Windows", True, "x"), ("bgrec", "Grabación", False, "y")]
root = d.build_ui()
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), sys.exit(1))
def texts(w, acc):
    for c in w.winfo_children():
        try: acc.append(c.cget("text"))
        except Exception: pass
        texts(c, acc)
    return acc
def go():
    b = [w for w in texts(root, []) if isinstance(w, str)]
    # abrir opciones avanzadas
    def findb(w):
        for c in w.winfo_children():
            try:
                if c.cget("text") == "Opciones avanzadas": return c
            except Exception: pass
            r = findb(c)
            if r: return r
    ob = findb(root); ob.event_generate("<Button-1>"); ob.event_generate("<ButtonRelease-1>")
    try: ob.invoke()
    except Exception: pass
    def chk():
        allt = []
        for t in root.winfo_children():
            texts(t, allt)
        allt = [x for x in allt if isinstance(x, str)]
        hv = [x for x in allt if "Integridad de memoria" in x]
        print(hv, any(x == "Abrir Aislamiento del núcleo" for x in allt))
        assert hv and "prendida" in hv[0]
        root.destroy()
    root.after(800, chk)
root.after(2500, go)
root.mainloop()
print("OK ui_1531")
