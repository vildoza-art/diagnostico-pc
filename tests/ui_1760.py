# 1.76.0: medir sin barra de carga; Juegos sin vacío y con la última medición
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

def carta(t_): return [c for c in root._deck_cards if c._base_text == t_][0]
def clic(x, y): dk = deck(); y -= int(dk.canvasy(0)); [dk.event_generate(e, x=int(x), y=int(y)) for e in ("<Motion>", "<ButtonPress-1>", "<ButtonRelease-1>")]; root.update()
C = []
def a2(): root._last_refresh(); root._nav("juegos"); root.update()
def b():
    assert [d.columnas_juegos(n, 1636, 16, 5, 235, 460) for n in (3, 5, 6, 7, 8, 10)] == [5, 5, 6, 4, 4, 5], [d.columnas_juegos(n, 1636, 16, 5, 235, 460) for n in (3, 5, 6, 7, 8, 10)]
    tx = textos(); dentro(); assert "No lo mediste todavía." not in tx and tx.count("Overwatch") >= 1 and any("medido el 29/11" in x for x in tx), tx
    assert "Cómo te anduvo cada juego" in tx and "A qué jugaste más" in tx and "1.529 h" in tx and "Battlefield 6" in tx, tx
    n = [h[2][1] for h in root._deck_dict["hits"] if h[1] == "row"]; assert len(n) == len(set(n)) == 6, n; cap("_juegos.png")
    sh = root._prog[0]; g = carta(d.BTN_GAME); g.configure(text=d.BTN_GAME_STOP); g.invoke = lambda: C.append("fin")
    sh("Midiendo el juego — 12:03", det=False, cancel=lambda **k: C.append("cancelar"), detail="Jugá normalmente.")
    for pg in ("juegos", "inicio"):
        root._prog[1](detail="Jugá normalmente."); root._nav(pg); root.update(); tx = textos(); assert "Midiendo el juego, 12:03" in tx and "Terminar y ver resultado" in tx and "Cancelar" in tx and "Jugá normalmente." in tx, tx
        x0, y0, x1, y1 = g._cta_box; clic((x0 + x1) / 2, (y0 + y1) / 2); x0, y0, x1, y1 = g._opt_box; clic((x0 + x1) / 2, (y0 + y1) / 2); cap("_midiendo_%s.png" % pg)
    assert C == ["fin", "cancelar"] * 2, C
    root._prog[1](title="Midiendo el juego — 12:04"); root.update(); assert "Midiendo el juego, 12:04" in textos()
    g.configure(text="Analizando…", state="disabled"); root._prog[1](det=True, pct=45, title="Leyendo la partida — 45 %"); root.update(); assert "Leyendo la partida, 45 %" in textos()
    g.configure(text=d.BTN_GAME, state="normal"); root._prog[2]("ok", "Partida lista"); root.update(); assert "✓ Partida lista" in textos(), textos()
def c():
    root._nav("red"); root._prog[0]("Probar la red", det=True, cancel=lambda **k: C.append("red"), detail="Descargando"); root.update(); root._prog[1](pct=45); root.update()
    tx = textos(); assert "Probando la red… 45 %" in tx and tx.count("Cancelar") == 1 and "Probar de nuevo" not in tx, tx; tocar("pcb", "Cancelar"); assert C[-1] == "red"; cap("_red.png")
    root._prog[2]("cancel", "Prueba cancelada"); root.update(); assert "Prueba cancelada" in textos(), textos()
    root._nav("chequeo"); root._prog[0]("Revisando la PC", det=False, cancel=lambda **k: C.append("chq"), detail=""); root.update(); tx = textos(); assert "Revisando tu PC…" in tx and tx.count("Cancelar") >= 1, tx; tocar("pcb", "Cancelar"); assert C[-1] == "chq"
    root._prog[2]("ok", "Listo"); root.geometry("700x800+0+0"); root._nav("juegos"); root.update()
def e():
    dentro(); cap("_angosta.png")
    if not ERR: print("OK ui_1760")
    root.destroy()
root.after(300, paso(a, paso(a2, paso(b, paso(c, paso(e, lambda: None, 1), 900), 5400), 900), 2800)); root.mainloop()
