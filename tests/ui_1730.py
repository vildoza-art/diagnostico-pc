# 1.73.0: la pantalla Informes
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
REC = [{"src": "Steam", "appid": g, "name": n[0], "exe": g.lower(), "exes": [g.lower()], "last": 1796000000 - i, "mins": 60, "running": False, "dir": n[0]} for i, (g, n) in enumerate(NOM.items())]
d.steam_recent = lambda n=5: []; d.juegos_recientes = lambda *a, **k: [dict(x) for x in REC]; d.steam_art = lambda a, root=None: ART.get(a)
CAP = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "-" else None
GEO = sys.argv[2] if len(sys.argv) > 2 else "1280x800"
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
def paso(f, g, ms):
    def w():
        try: f()
        except Exception: traceback.print_exc(); root.destroy(); return
        root.after(ms, g)
    return w
def dentro():
    dk = deck(); W = root.winfo_width(); x0 = root._deck_dict["x0"]
    for i in dk.find_withtag("dyn"):
        if dk.type(i) == "text" and dk.itemcget(i, "text"):
            b = dk.bbox(i); assert b[0] >= x0 - 4 and b[2] <= W + 2, ("fuera de la ventana", dk.itemcget(i, "text"), b, W)
def a(): root.geometry(GEO + "+0+0"); root.update()
def a2(): root._nav("informes"); root.update()
def b():
    tx = textos(); assert not root._inf["busy"]
    if VACIO:
        assert "Todavía no mediste ningún juego" in tx and "Todavía no hiciste ninguno." in tx, tx; cap("_vacio.png"); tocar("pcb", "Medir un juego"); assert root._nav_page() == "juegos"
        print("OK vacio" if not ERR else "MAL"); root.destroy(); return
    assert root._inf["game"] == "bf6.exe" and "Cómo te anduvo Battlefield 6" in tx and "16 partidas" in tx, tx
    for x in ("153", "101", "+4", "9 de diciembre, 23:28", "13 minutos, modo juego activado", "Desde acá, con tope de FPS", "Todo bien", "1 aviso", "1 problema", "Red de una partida", "Prueba de estabilidad"): assert x in tx, (x, tx)
    assert any("no pasa de 160" in x and "antes 110, ahora 101" in x for x in tx) and not any("winbox" in x.lower() for x in tx), tx
    assert any(x.startswith("21 partidas, 5 chequeos y 4 pruebas de red") for x in tx), tx
    assert "ÚLTIMAS PARTIDAS" not in tx and "ACCIONES" not in tx; dentro(); cap("_a.png")
    P = [h[2][0] for h in root._deck_dict["hits"] if h[1] == "inf" and h[2][0][0] == "p"]; assert len(P) == 16
    tocar("inf", P[4], click=False); cap("_encima.png")
    tocar("pcb", "Comparar con otra"); assert "Tocá otra partida del gráfico" in textos(); tocar("inf", P[1])
    tx = textos(); assert "Del 24/11 al 9/12" in tx and "210 → 153" in tx and "151 → 101" in tx and any(x.startswith("Ojo: entre las dos") and "tope de FPS" in x for x in tx), tx
    dentro(); cap("_comparar.png"); tocar("pcb", "Dejar de comparar"); assert "Ver informe" in textos()
    tocar("inf", P[1]); assert "24 de noviembre, 20:44" in textos() and "+36" in textos(), textos()
    ab = []; d.os.startfile = lambda p: ab.append(p); w0 = d.IS_WINDOWS; d.IS_WINDOWS = True
    try: tocar("pcb", "Ver informe"); tocar("inf", ("f", os.path.join(I, "informe_red_prueba_20261220_183000.txt")))
    finally: d.IS_WINDOWS = w0; del d.os.startfile
    assert len(ab) == 2 and "20261124_204456" in ab[0] and ab[1].endswith("183000.txt"), ab
    tocar("inf", ("g", "RDR2.exe")); tx = textos(); assert "Cómo te anduvo Red Dead Redemption 2" in tx and "3 h 54 min" in tx and "Comparar con otra" not in tx and any("Es la primera medida" in x for x in tx), tx; cap("_una.png")
    ses("20261221_200000", "RDR2.exe", 150, 96); root._inf["game"] = "bf6.exe"; root._nav("informes")      # llega una partida nueva
def c():
    assert "22 partidas" in " ".join(textos()), textos()
    root.geometry("700x800+0+0"); root.update()
def e():
    dentro(); cap("_angosta.png"); assert "Más juegos" in textos()
    g0 = [h[2][0] for h in root._deck_dict["hits"] if h[1] == "inf" and h[2][0][0] == "g"]; tocar("inf", ("mas", 0)); assert g0 != [h[2][0] for h in root._deck_dict["hits"] if h[1] == "inf" and h[2][0][0] == "g"]
    for p in ("inicio", "red", "informes", "juegos", "informes"): root._nav(p); root.update()
    if not ERR: print("OK ui_1730")
    root.destroy()
root.after(300, paso(a, paso(a2, paso(b, paso(c, paso(e, lambda: None, 1), 700), 700), 900), 2500)); root.mainloop()
