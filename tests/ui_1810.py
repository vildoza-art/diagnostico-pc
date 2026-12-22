# 1.81.0: las tres ventanas chicas: celular, Refrescar PC y Reportar un problema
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
GM_ = []; d.game_mode_on = lambda trim=True: (GM_.append(1), {"on": True, "services": []})[1]; d.game_mode_off = lambda st=None: GM_.append(0)
d.hags_state = lambda: True; d.gaming_services_version = lambda: "37.114.1.0"; d.panel_ips_locales = lambda: IPS
d.gpu_drivers = lambda: [{"name": "SudoMaker Virtual Display Adapter", "version": "1.10", "sw": "", "date": None}, {"name": "AMD Radeon RX 9070 XT", "version": "32.0.32031.5009", "sw": "26.12.1", "date": None}]
ADM = [True]; d.is_admin = lambda: ADM[0]; CORR = []
import time, webbrowser; ABR = []; webbrowser.open = lambda x: ABR.append(x)
d.refresh_find_hung = lambda: [{"I": 5, "N": "trabado", "T": "Programa trabado"}]
def rr(keys, pids, adm, game, ev, prog):
    out = {}
    for i, k in enumerate(keys):
        prog(i, len(keys), k, "run", ""); time.sleep(.3); CORR.append(k); out[k] = ("error", "x") if k == "dns" else ("ok", "2.1 GB")
        prog(i + 1, len(keys), k, *out[k])
    return out
d.refresh_run = rr
IPS = ["192.168.5.20"]; root = d.build_ui(); ERR = []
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
def tx(k): cv = k.adv_canvas; return [cv.itemcget(i, "text") for i in cv.find_withtag("op") if cv.type(i) == "text"]
def boton(k, t):
    b = [w for f in k.OP["filas"][k.OP["sel"]] if f.get("w") and f["w"].winfo_ismapped() for w in [f["w"]] + f["w"].winfo_children() if w.winfo_class() == "TButton" and w.cget("text").startswith(t)]; assert b, t; b[0].invoke(); root.update()
def revisar(k, n):
    cv = k.adv_canvas; W = cv.winfo_width(); vs = [cv.bbox(i) for i in cv.find_all() if cv.type(i) == "window"]
    for i in cv.find_withtag("op"):
        b = cv.bbox(i)
        if not b or (cv.type(i) == "text" and not cv.itemcget(i, "text")): continue
        assert b[0] >= 0 and b[2] <= W, (n, W, b, cv.type(i))
        if cv.type(i) == "text":
            for v in vs: assert b[2] <= v[0] or b[0] >= v[2] or b[3] <= v[1] + 1 or b[1] >= v[3] - 1, (n, "tapado", cv.itemcget(i, "text"), b, v)
def x(k):
    cv = k.adv_canvas; W = cv.winfo_width(); cv.event_generate("<ButtonPress-1>", x=W - 8, y=8); cv.event_generate("<ButtonRelease-1>", x=W - 8, y=8); corre(.2)
    assert cv.winfo_toplevel().state() == "withdrawn" and not k.OP["imgs"] and not cv.find_all()
def justa(k): cv = k.adv_canvas; assert abs(cv.winfo_height() - k.OP["alto"]) < 40 and not k.adv_vsb.winfo_ismapped(), (cv.winfo_height(), k.OP["alto"])
root.geometry("1280x800+300+100"); corre(3)
# celular
root._panel_guia(); corre(.5); g = root._guia; assert "Ver la PC en otro aparato" in tx(g) and "Apagado." in tx(g) and "Probarla" not in tx(g), tx(g); revisar(g, "apagado"); justa(g); h0 = g.adv_canvas.winfo_height(); cap("cel0.png")
f = next(q for q in g.OP["filas"]["guia"] if q.get("sw")); f["sw"](); corre(.6)
assert "http://192.168.5.20:8765" in tx(g) and "Probarla" in tx(g), tx(g); revisar(g, "prendido"); justa(g); assert g.adv_canvas.winfo_height() > h0 + 100; cap("cel1.png")
IPS[:] = ["10.0.0.7"]; corre(2.6); assert "http://10.0.0.7:8765" in tx(g), tx(g)
boton(g, "Abrir en"); assert ABR[-1].startswith("http://127.0.0.1:")
f["sw"](); corre(.5); assert "Probarla" not in tx(g); justa(g); x(g); root._panel_guia(); corre(.4); assert "Apagado." in tx(g); x(g)
# refrescar
next(c for c in root._deck_cards if c._base_text == d.BTN_REFRESH)
r_ = [h for h in root._side_hits()]; root._rf_open(); corre(.7); r = root._rf; t0 = tx(r)
assert "Listo para empezar" in t0 and "1 colgado" in t0 and any("Programa trabado" in q for q in t0), t0; revisar(r, "rf"); cap("rf0.png")
next(q for q in r.OP["filas"]["rf"] if q.get("sw") and q["t"].startswith("Cerrar programas"))["sw"](); corre(.2)
boton(r, "Refrescar"); corre(.35); assert "Refrescando la PC…" in tx(r) and "haciendo…" in tx(r) and "en espera" in tx(r), tx(r); revisar(r, "trabajando"); cap("rf1.png")
corre(2.5); t1 = tx(r); assert "hung" not in CORR and "ram" in CORR and "Listo" in t1 and "falló" in t1 and "listo" in t1 and any("2.1 GB" in q for q in t1), (CORR, t1); revisar(r, "fin"); cap("rf2.png"); x(r)
root._rf_open(); corre(.5); assert "falló" not in tx(r) and "Listo para empezar" in tx(r); x(r)
# reportar
root._report_open(); corre(.6); p = root._rep; revisar(p, "rep"); justa(p); cap("rep.png")
T = [w for q in p.OP["filas"]["reporte"] if q["tipo"] == "avance" for w in q["w"].winfo_children() if w.winfo_class() == "Text"]; assert len(T) == 2
T[0].insert("1.0", "Se cerró al medir"); T[0].event_generate("<KeyRelease>", keysym="r"); corre(.6); assert "Se cerró al medir" in T[1].get("1.0", "end") and "17 / 50.000" in [w.cget("text") for w in p.OP["filas"]["reporte"][1]["w"].winfo_children() if w.winfo_class() == "Label"]
boton(p, "Copiar"); assert any(q.startswith("Copiado.") for q in tx(p)) and "Se cerró al medir" in root.clipboard_get()
boton(p, "Abrir en GitHub"); corre(.2); assert "github.com" in ABR[-1] and any("Se abrió GitHub" in q for q in tx(p)); revisar(p, "enviado")
x(p); root._report_open(); corre(.4); assert T[0].get("1.0", "end").strip() == "" and not any("GitHub en tu" in q for q in tx(p)); x(p)
n = len(root.winfo_children()); [(root._report_open(), corre(.15), x(p), root._panel_guia(), corre(.15), x(g)) for _ in range(3)]; assert len(root.winfo_children()) == n
assert not ERR; print("OK ui 1.81.0"); root.destroy()
