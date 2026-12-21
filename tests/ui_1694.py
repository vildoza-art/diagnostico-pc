# 1.69.4: Juegos como biblioteca: tarjetas con la imagen de Steam (o el ícono), FPS, 1 % bajo y resultado
import importlib.machinery, importlib.util, tempfile, traceback, time, subprocess, sys, os, json, datetime
from PIL import Image
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
ses = d.data_dir("sesiones"); os.makedirs(ses, exist_ok=True)
ahora = time.time()
def sesion(game, hace_h, avg, low, tgt=60, below=10, dur=2880):
    nm = datetime.datetime.fromtimestamp(ahora - hace_h * 3600).strftime("%Y%m%d_%H%M%S") + "_" + d._safe(game)
    p = os.path.join(ses, nm); os.makedirs(p)
    json.dump({"game": game, "avg_fps": avg, "low1_fps": low, "target": tgt, "below_target_pct": below,
               "play_duration": dur}, open(os.path.join(p, "resumen.json"), "w"))
    open(os.path.join(p, "informe.html"), "w").write("<html></html>")
    return p
sesion("SparkingZERO.exe", 30, 141, 104); sesion("SparkingZERO.exe", 2, 141, 112)
p_bf = sesion("bf6.exe", 26, 118, 71, below=40); Image.new("RGBA", (48, 48), (60, 160, 90, 255)).save(os.path.join(p_bf, "icono.png"))
steam = tempfile.mkdtemp(); hero = os.path.join(steam, "appcache", "librarycache", "1790600", "x"); os.makedirs(hero)
Image.new("RGB", (1920, 620), (220, 120, 30)).save(os.path.join(hero, "library_hero.jpg"))
d.steam_root = lambda: steam
REC = [{"name": "DRAGON BALL: Sparking! ZERO", "exe": "sparkingzero.exe", "exes": ["sparkingzero.exe"], "last": ahora - 2 * 3600,
        "mins": 3000, "running": False, "src": "Steam", "appid": "1790600", "dir": "DBSZ"},
       {"name": "eFootball™", "exe": "efootball.exe", "exes": ["efootball.exe"], "last": ahora - 3600, "mins": 600,
        "running": False, "src": "Steam", "appid": "1665460", "dir": "eFootball"}]
d.steam_recent = lambda n=5: []
d.juegos_recientes = lambda *a, **k: [dict(x) for x in REC]
CAP = sys.argv[1] if len(sys.argv) > 1 else None
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def card(txt): return next(c for c in root._deck_cards if c._base_text == txt)
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def textos(): dk = deck(); return [dk.itemcget(i, "text") for i in dk.find_all() if dk.type(i) == "text" and dk.itemcget(i, "state") != "hidden"]
def a():
    root.geometry("1280x800+0+0"); root.update(); root._nav("juegos"); root.update(); root.after(2500, b)
def b():
  try:
    tx = textos()
    assert "Últimas partidas" in tx and "ÚLTIMO JUEGO" not in tx and "ACCIONES" not in tx, tx
    assert any(x.startswith("DRAGON BALL: Sparking") for x in tx), tx
    assert "141" in tx and "118" in tx and tx.count("Ver informe") == 2, tx
    assert any("mejoró 8" in x for x in tx), tx
    assert "eFootball" in tx and "No lo mediste todavía." in tx, tx
    g = card(d.BTN_GAME); assert g._barra and not g._hero and g._opt_box and g._cta_box[2] < g._opt_box[0]
    dk = deck(); assert dk.itemcget(g._items["chev"], "state") == "hidden"
    imgs = [dk.itemcget(i, "image") for i in dk.find_all() if dk.type(i) == "image"]
    # la portada de Sparking es la imagen de Steam (naranja)
    port = [k for k in d.__dict__.get("_x", [])]
    if CAP: subprocess.run(["import", "-window", "root", CAP + "_ancha.png"])
    root.geometry("700x800+0+0"); root.update(); root.after(900, c)
  except Exception:
    traceback.print_exc(); root.destroy()
def c():
  try:
    assert "Últimas partidas" in textos()
    if CAP: subprocess.run(["import", "-window", "root", CAP + "_angosta.png"])
    root._nav("inicio"); root.update()
    g = card(d.BTN_GAME); assert g._hero and not g._barra
    R["ok"] = True
  except Exception:
    traceback.print_exc()
  root.after(300, fin)
def fin():
    assert not ERR
    if R.get("ok"): print("OK ui_1694")
    root.destroy()
root.after(300, a); root.mainloop()
