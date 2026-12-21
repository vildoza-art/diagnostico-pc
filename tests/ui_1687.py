# 1.68.7: Últimas partidas con juegos sin medir
import importlib.machinery, importlib.util, tempfile, os, sys, time, traceback, subprocess
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
CAP = sys.argv[1] if len(sys.argv) > 1 else None
ahora = time.time()
REC = [{"name": "eFootball™", "exe": "efootball.exe", "exes": ["efootball.exe"], "last": ahora - 3600, "mins": 600,
        "running": False, "src": "Steam", "appid": "1", "dir": "eFootball"},
       {"name": "Crash", "exe": "crash.exe", "exes": ["crash.exe"], "last": ahora - 7200, "mins": 0, "running": False,
        "src": "Windows"}]
d.steam_recent = lambda n=5: []
d.juegos_recientes = lambda *a, **k: [dict(x) for x in REC]
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def textos(): dk = deck(); return [dk.itemcget(i, "text") for i in dk.find_all() if dk.type(i) == "text"]
def a():
    root.geometry("1280x800+0+0"); root.update()
    root._nav("juegos"); root.update(); root.after(2500, b)
def b():
  try:
    tx = textos()
    assert "eFootball" in tx and "Crash" in tx and tx.count("Sin medir") >= 2, tx
    assert any("hace 1 h · 10 h en Steam" in x for x in tx), tx
    root._nav("inicio"); root.update()
    tx = textos()
    assert "eFootball" in tx and any(x.startswith("eFootball") for x in tx), tx     # cuadro Último juego y fila
    if CAP:
        root._nav("juegos"); root.update(); subprocess.run(["import", "-window", "root", CAP])
    assert not ERR
    print("OK ui_1687")
  except Exception:
    traceback.print_exc()
  root.destroy()
root.after(300, a); root.mainloop()
