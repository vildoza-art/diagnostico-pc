# 1.80.0: PC Manager nuevo: medir, limpiar, cancelar, y prender/apagar programas de inicio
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
import time, threading
from tkinter import messagebox
d.is_admin = lambda: ADM[0]; ADM = [True]; PREG = []; messagebox.askyesno = lambda *a, **k: (PREG.append(a[1]), True)[1]
TAM = {"user_temp": 3 << 30, "win_temp": 400 << 20, "wu": 5 << 30, "do": 120 << 20, "wer": 3 << 20, "recycle": 900 << 20}; CORR = []; LENTO = [0.05]
def scan(tg, adm, ev, prog, now=None):
    r = {}
    for i, t_ in enumerate(tg):
        if ev.is_set(): raise d.Cancelled()
        prog(i, len(tg), t_["name"]); time.sleep(LENTO[0]); r[t_["key"]] = {"bytes": TAM.get(t_["key"], 0), "files": 3, "blocked": None}
    return r
def run(tg, keys, sc, ev, prog, now=None):
    n = 0
    for i, k in enumerate(keys):
        if ev.is_set(): raise d.Cancelled()
        prog(i, len(keys), k); time.sleep(LENTO[0]); n += TAM[k]; TAM[k] = 0; CORR.append(k)
    return {"freed": n, "skipped": 4, "per": {}}
d.clean_scan, d.clean_run = scan, run
def E(n, on, h="HKCU", w="tu usuario", c=""): return {"name": n, "on": on, "hive": h, "sub": "Run", "val": n, "cmd": c, "where": w}
ENT = [E("Steam", True), E("Discord", True), E("RtkAudUService", True, "HKLM", "todos los usuarios", "RtkAudUService64.exe"), E("EADM", False, c=r'"C:\Program Files\EA\EADesktop.exe" -silent'), E("Spotify", True), E("GoXLR", False, "HKCU", "carpeta Inicio")]
CAMB = []; SETS = []
d.pcm_startup_entries = lambda: [dict(x) for x in ENT]; d.startup_changes_load = lambda: list(CAMB); d.startup_changes_save = lambda c: CAMB.__setitem__(slice(None), c)
def sset(e, on): SETS.append((e["name"], on)); next(x for x in ENT if x["name"] == e["name"])["on"] = on; return b"x"
d.startup_set = sset; d.startup_restore = lambda c: next(x for x in ENT if x["name"] == c["name"]).__setitem__("on", not c["enable"])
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
def corre(seg):
    e = time.time() + seg
    while time.time() < e: root.update(); time.sleep(.01)
root.geometry("1280x800+0+0"); corre(3)
card = next(c for c in root._deck_cards if c._base_text == d.BTN_PCM); LENTO[0] = .12; card.invoke(); corre(.35)
k = root._pcm; OP = k.OP; cv = k.adv_canvas; win = cv.winfo_toplevel()
def tx(): return [cv.itemcget(i, "text") for i in cv.find_withtag("op") if cv.type(i) == "text"]
def nav(sec): y = next(a for a, b, q in OP["nav"] if q == sec) + 4; k.adv_nav.event_generate("<Button-1>", x=60, y=y); root.update()
def boton(t):
    b = [w for f in OP["filas"][OP["sel"]] if f.get("w") and f["w"].winfo_ismapped() for w in [f["w"]] + f["w"].winfo_children() if w.winfo_class() == "TButton" and w.cget("text").startswith(t)]; assert b, t; b[0].invoke(); root.update()
def revisar(n):
    W = cv.winfo_width(); vs = [cv.bbox(i) for i in cv.find_all() if cv.type(i) == "window"]
    for i in cv.find_withtag("op"):
        b = cv.bbox(i)
        if not b or (cv.type(i) == "text" and not cv.itemcget(i, "text")): continue
        assert b[0] >= 0 and b[2] <= W, (n, W, b, cv.type(i))
        if cv.type(i) == "text":
            for v in vs: assert b[2] <= v[0] or b[0] >= v[2] or b[3] <= v[1] + 1 or b[1] >= v[3] - 1, (n, "tapado", cv.itemcget(i, "text"), b, v)
assert win.state() == "normal" and any(x.startswith("Midiendo") for x in tx()), tx(); revisar("midiendo"); cap("midiendo.png")
corre(1.5); t0 = tx(); assert "Se pueden liberar 8.5 GB" in t0 or any(x.startswith("Se pueden liberar 8") for x in t0), t0; revisar("medido"); cap("limpieza.png")
assert any("3.0 GB" == x for x in t0), t0
f = next(f for f in OP["filas"]["limpieza"] if f.get("sw") and f["t"].startswith("Descargas de Windows")); f["sw"](); corre(.3); assert any(x.startswith("Se pueden liberar 3") for x in tx()), tx()
LENTO[0] = .05; boton("Limpiar"); corre(1.6); assert PREG and "wu" not in CORR and "user_temp" in CORR, (PREG, CORR)
assert any(x.startswith("Listo: se liberaron 3") for x in tx()) and not any("Midiendo" in x for x in tx()), tx(); revisar("listo"); cap("listo.png")
LENTO[0] = .3; boton("Medir"); corre(.4); boton("Cancelar"); corre(.8); assert "Sin medir" in tx() and any("cancelada" in x for x in tx()), tx()
LENTO[0] = .02
nav("inicio"); corre(.3); t1 = tx(); assert "4 de 6 programas arrancan con Windows" in t1 and "Steam" in t1 and "EADesktop.exe, para tu usuario." in t1 and not SETS, t1; revisar("inicio"); cap("inicio.png")
def fi(n): return next(f for f in OP["filas"]["inicio"] if f.get("sw") and f["t"] == n)
fi("Discord")["sw"](); corre(.5); assert SETS == [("Discord", False)] and len(CAMB) == 1 and "3 de 6 programas arrancan con Windows" in tx() and any("'Discord' apagado" in x for x in tx()), tx()
ADM[0] = False; fi("RtkAudUService")["sw"](); corre(.5); assert len(SETS) == 1 and any("todos los usuarios" in x and "administrador" in x for x in tx()) and "3 de 6 programas arrancan con Windows" in tx(); ADM[0] = True
boton("Deshacer"); corre(.4); assert not CAMB and "4 de 6 programas arrancan con Windows" in tx() and "Cambios deshechos." in tx(), tx()
n0 = len(cv.winfo_children())
for _ in range(5): nav("limpieza"); corre(.2); nav("inicio"); corre(.2)
assert len(cv.winfo_children()) == n0, ("controles acumulados", n0, len(cv.winfo_children()))
for tam in ("710x440", "1500x900"):
    win.geometry(tam); corre(.3)
    for s_ in ("limpieza", "inicio"): nav(s_); corre(.2); revisar((tam, s_))
W = cv.winfo_width(); cv.event_generate("<ButtonPress-1>", x=W - 8, y=8); cv.event_generate("<ButtonRelease-1>", x=W - 8, y=8); corre(.2)
assert win.state() == "withdrawn" and not OP["imgs"] and not cv.find_all()
card.invoke(); corre(.4); assert win.state() == "normal" and OP["sel"] == "limpieza"; root._open_adv(); corre(.3); assert root._op["sel"] and root._op is not OP
assert not ERR; print("OK ui 1.80.0"); root.destroy()
