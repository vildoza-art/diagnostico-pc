# 1.77.1: borde al pasar el mouse en Juegos; al esconder la ventana se sueltan las imágenes que no se ven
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
sys.excepthook = lambda *a: (traceback.print_exception(*a), os._exit(1))
D = root._deck_dict
def corre(seg):
    import time
    e = time.time() + seg
    while time.time() < e: root.update(); time.sleep(.01)
root.geometry(GEO + "+0+0"); corre(4)
for p in ("juegos", "pc", "red", "chequeo", "informes", "juegos"): root._nav(p); corre(.4)
f0 = [h for h in D["hits"] if h[1] == "row"]; assert len(f0) >= 3, len(f0)
k = f0[1][2][0]; tocar("row", k, click=False); corre(.2)
b = deck().bbox("hov"); x0, y0, x1, y1 = f0[1][0]
assert abs(b[0] - x0) <= 1 and abs(b[1] - y0) <= 1 and abs(b[2] - x1) <= 1 and abs(b[3] - y1) <= 1, (b, f0[1][0])
cap("borde.png")
deck().event_generate("<Leave>"); corre(.2); assert not deck().find_withtag("hov")
n0 = len(D["imgs"]); root._soltar(); assert len(D["imgs"]) == n0, "a la vista no se toca nada"
root._nav("inicio"); corre(.5); n0 = len(D["imgs"]); root.withdraw(); root.update(); root._soltar(); n1 = len(D["imgs"])
assert n1 < n0 / 2, (n0, n1)
root.deiconify(); corre(.5); dk = deck(); vivas = set(root.tk.splitlist(root.tk.call("image", "names")))
for i in dk.find_all():
    if dk.type(i) == "image" and dk.itemcget(i, "state") != "hidden" and dk.itemcget(i, "image"): assert dk.itemcget(i, "image") in vivas, "imagen perdida"
for p in ("juegos", "pc", "red", "chequeo", "informes"): root._nav(p); corre(.3)
assert not ERR; print("OK ui 1.77.1", n0, "->", n1); root.destroy()
