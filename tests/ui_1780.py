# 1.78.0: Opciones avanzadas nueva: todas las secciones, llaves, campos con error, angosta y sin dejar imágenes al cerrar
import os; os.environ['DIAGPC_BARRA_PRUEBA'] = '1'
import importlib.machinery, importlib.util, tempfile, traceback, subprocess, sys, os, json, shutil, glob
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
S = os.path.join(t, "sesiones"); I = os.path.join(t, "informes"); os.makedirs(S); os.makedirs(I)
from PIL import Image, ImageDraw
ART = {}
NOM = {"bf6.exe": ("Battlefield 6", "#59705a", "#12180f"), "Overwatch.exe": ("Overwatch", "#f59a23", "#7a2a12"), "eFootball.exe": ("eFootball™", "#1d4fa8", "#0c2350"),
       "FortniteClient-Win64-Shipping.exe": ("Fortnite", "#7b3fe4", "#2b6cd6"), "SparkingZERO-Win64-Shipping.exe": ("DRAGON BALL: Sparking! ZERO", "#f2b01d", "#c2400c"), "RDR2.exe": ("Red Dead Redemption 2", "#b3201f", "#3b0808")}
for g, (n, a, b) in NOM.items():
    im = Image.new("RGB", (960, 310), a); dr = ImageDraw.Draw(im)
    for x in range(-300, 960, 90): dr.polygon([(x, 310), (x + 300, 0), (x + 345, 0), (x + 45, 310)], fill=b)
    ART[g] = os.path.join(t, g + ".png"); im.save(ART[g])
BF = [("20261124_193311", 194, 115, 165, 0, 10, 946, 2), ("20261124_204456", 210, 151, 165, 0, 6, 989, 2), ("20261124_225947", 190, 110, 165, 0, 5, 603, 2), ("20261124_233641", 172, 103, 165, 0, 3, 462, 2),
      ("20261125_000827", 191, 115, 165, 0, 2, 180, 3), ("20261125_002801", 181, 113, 165, 0, 0, 208, 3), ("20261125_225316", 182, 101, 165, 0, 1, 565, 3), ("20261125_231007", 162, 106, 165, 0, 2, 741, 3),
      ("20261126_184102", 168, 99, 165, 0, 4, 553, 3), ("20261126_191117", 149, 90, 165, 20, 3, 580, 3), ("20261126_193202", 151, 100, 165, 15, 2, 494, 3), ("20261127_000228", 157, 109, 160, 15, 4, 372, 3),
      ("20261129_014551", 154, 105, 160, 19, 1, 213, 3), ("20261207_132009", 155, 104, 160, 5, 3, 444, 3), ("20261207_134050", 153, 97, 160, 11, 6, 576, 3), ("20261209_232855", 153, 101, 160, 25, 5, 801, 3)]
def ses(st, g, avg, low, tgt=165, tope=0, ep=2, dur=600, met=3, gm=None, rep=True):
    p = os.path.join(S, st + "_" + g); os.makedirs(p)
    json.dump({"game": g, "avg_fps": avg, "low1_fps": low, "target": tgt, "share": {"gpu": 60, "tope": tope}, "notable_episodes": ep, "play_duration": dur, "metodo": met,
               "display": {"w": 1920, "h": 1080, "hz": 165}, "game_mode": gm}, open(os.path.join(p, "resumen.json"), "w"))
    if rep: open(os.path.join(p, "informe.html"), "w").write("x")
VACIO = len(sys.argv) > 3 and sys.argv[3] == "vacio"
if not VACIO:
    for x in BF: ses(x[0], "bf6.exe", *x[1:4], x[4], x[5], x[6], x[7], gm=True if x[0] > "20261128" else None)
    ses("20261125_212955", "FortniteClient-Win64-Shipping.exe", 183, 106); ses("20261128_213837", "eFootball.exe", 60, 53); ses("20261129_160528", "RDR2.exe", 147, 91, dur=14040)
    ses("20261129_221536", "Overwatch.exe", 164, 121); ses("20261202_231814", "SparkingZERO-Win64-Shipping.exe", 60, 47); ses("20261203_101010", "WinBox.exe", 60, 47)
    inf = lambda sev: "INFORME\nVEREDICTO: X\n\nHALLAZGOS\n" + "".join("[%s] A — b\n" % s for s in sev)
    for n, sv in (("diagnostico_20261219_175700", "OK"), ("diagnostico_20261130_201500", "AVISO"), ("diagnostico_20261130_194000", "OK"), ("diagnostico_20261128_223000", "CRÍTICO"), ("diagnostico_20261127_223000", "OK"),
                  ("red_prueba_20261220_183000", "OK"), ("red_prueba_20261212_213000", "AVISO"), ("red_20261211_220000", "AVISO"), ("red_estabilidad_20261209_220000", "OK")):
        open(os.path.join(I, "informe_%s.txt" % n), "w", encoding="utf-8").write(inf(["OK", sv]))
REC = [{"src": "Steam", "appid": g, "name": n[0], "exe": g.lower(), "exes": [g.lower()], "last": 1796000000 - i, "mins": [9000, 6300, 10740, 91740, 600, 1500][i], "running": i == 1, "dir": n[0]} for i, (g, n) in enumerate(NOM.items())]
d.steam_recent = lambda n=5: []; d.juegos_recientes = lambda *a, **k: [dict(x) for x in REC]; d.steam_art = lambda a, root=None: ART.get(a)
CAP = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "-" else None
GEO = sys.argv[2] if len(sys.argv) > 2 else "1280x800"
d.game_settings_check = lambda: [("a", "Modo Juego de Windows", True, "Le da prioridad al juego."), ("b", "Grabación en segundo plano", False, "Graba siempre la partida.")]
d.hvci_state = lambda: True
if len(sys.argv) > 3 and sys.argv[3] == "claro": json.dump({"theme": "Claro"}, open(os.path.join(t, "ajustes.json"), "w"))
root = d.build_ui(); ERR = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def textos(): dk = deck(); return [dk.itemcget(i, "text") for i in dk.find_all() if dk.type(i) == "text" and dk.itemcget(i, "state") != "hidden"]
def cap(n):
    if CAP: root.update(); subprocess.run(["import", "-window", "root", CAP + n])
def tocar(kind, k, click=True):
    hs = [h for h in root._deck_dict["hits"] if h[1] == kind and h[2][0] == k]; assert hs, (kind, k, [h[2][0] for h in root._deck_dict["hits"]])
    x0, y0, x1, y1 = hs[0][0]; dk = deck(); x, y, top = int(x0 + x1) // 2, int(y0 + y1) // 2, int(dk.canvasy(0))
    dk.event_generate("<Motion>", x=x, y=y - top); root.update(); assert dk.find_withtag("hov"), k
    if click: dk.event_generate("<ButtonPress-1>", x=x, y=y - top); dk.event_generate("<ButtonRelease-1>", x=x, y=y - top); root.update()
sys.excepthook = lambda *a: (traceback.print_exception(*a), os._exit(1))
OP = root._op
def corre(seg):
    import time
    e = time.time() + seg
    while time.time() < e: root.update(); time.sleep(.01)
root.geometry("1280x800+0+0"); corre(3)
assert not OP["imgs"]
root._open_adv(); corre(.6)
adv = [x for x in root.winfo_children() if x.winfo_class() == "Toplevel" and "Opciones" in x.title()][0]
nav, cv = [c for c in adv.winfo_children() if c.winfo_class() == "Canvas"]
SECS = [x[0] for x in d.ADV_NAV if x]
def tx(): return [cv.itemcget(i, "text") for i in cv.find_withtag("op") if cv.type(i) == "text"]
def revisar(n):
    """Nada afuera de la ventana y ningún texto debajo de un control."""
    W = cv.winfo_width(); vs = [cv.bbox(i) for i in cv.find_all() if cv.type(i) == "window"]
    for i in cv.find_withtag("op"):
        b = cv.bbox(i)
        if not b or (cv.type(i) == "text" and not cv.itemcget(i, "text")): continue
        assert b[0] >= 0 and b[2] <= W, (n, W, b, cv.type(i), cv.itemcget(i, "text") if cv.type(i) == "text" else "")
        if cv.type(i) == "text":
            for v in vs: assert b[2] <= v[0] or b[0] >= v[2] or b[3] <= v[1] + 1 or b[1] >= v[3] - 1, (n, "texto tapado", cv.itemcget(i, "text"), b, v)
for tam in ("1083x687", "755x440", "1500x900"):
    adv.geometry(tam); corre(.4)
    for k in SECS:
        y = next(a for a, b, q in OP["nav"] if q == k) + 4; assert y < nav.winfo_height(), (tam, k)
        nav.event_generate("<Button-1>", x=60, y=y); corre(.06); assert OP["sel"] == k
        assert next(x[1] for x in d.ADV_NAV if x and x[0] == k) in tx(); revisar((tam, k))
        if CAP: cap("%s_%s.png" % (tam, k))
adv.geometry("1083x687"); corre(.3)
def fila(k, t): return next(f for f in OP["filas"][k] if f["tipo"] == "fila" and f["t"] == t)
def st(): return json.load(open(os.path.join(t, "ajustes.json")))
# una llave: clic en cualquier parte de la fila; también con la barra espaciadora
root._adv_show("juego"); root.update(); f = fila("juego", "Modo juego al medir")
(x0, y0, x1, y1), fn = next(h for h in OP["hits"] if h[1] is f["sw"])
cv.event_generate("<Button-1>", x=x0 + 40, y=int((y0 + y1) / 2)); corre(.3)
g = fila("gm", "Prenderlo al medir un juego")
f["w"].focus_force(); root.update()
# campo con un valor que no sirve: avisa en la fila y no rompe nada
fp = fila("juego", "Objetivo de FPS"); fp["w"].delete(0, "end"); fp["w"].insert(0, "7"); fp["w"].event_generate("<FocusOut>"); corre(.2)
assert "De 20 a 1000" in tx() and fp["err"], tx()
fp["w"].delete(0, "end"); fp["w"].insert(0, "144"); corre(.2); assert not fp["err"] and "De 20 a 1000" not in tx()
fj = fila("juego", "Juego"); fj["w"].tk.call(str(fj["w"].cget("postcommand"))); vs = fj["w"].cget("values"); assert vs[0] == "Automático" and "bf6.exe" in vs, vs
fj["w"].set("bf6.exe"); root.update()
root._adv_show("gm"); root.update(); assert "Conviene corregirlo" in tx() and "Bien" in tx() and "Integridad de memoria: prendida" in tx()
root._adv_show("upd"); root.update(); assert not any(x.startswith("Versión nueva:") for x in tx())
W = cv.winfo_width(); cv.event_generate("<ButtonPress-1>", x=W - 8, y=8); cv.event_generate("<ButtonRelease-1>", x=W - 8, y=8); corre(.2)
assert adv.state() == "withdrawn" and not OP["imgs"] and not cv.find_all()
s1 = st(); assert s1["gm_auto"] is False and s1["game"] == "bf6.exe" and str(s1["target"]) == "144", s1
root._open_adv(); corre(.4); assert OP["sel"] == "upd" and "Actualizaciones" in tx(); revisar("de nuevo")
fj["w"].set("Automático"); adv.protocol("WM_DELETE_WINDOW"); root.tk.call(adv.protocol("WM_DELETE_WINDOW")); assert st()["game"] == ""
assert not ERR; print("OK ui 1.78.0"); root.destroy()
