# 1.70.0: Mi PC, la PC por dentro
import importlib.machinery, importlib.util, tempfile, traceback, subprocess, sys
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
DISCOS = [{"letter": "C:", "total_gb": 929, "free_gb": 131}, {"letter": "E:", "total_gb": 931, "free_gb": 412}]
d.discos_fijos = lambda: [dict(x) for x in DISCOS]
d.hw_details = lambda si=None: {"cpu": ("AMD Ryzen 5 9600X 6-Core Processor", [("Núcleos", "6 núcleos / 12 hilos"), ("Frecuencia base", "3.9 GHz")]),
    "gpu": ("AMD Radeon RX 9070 XT", [("Memoria de video", "16 GB"), ("Driver", "Adrenalin 26.11.1")]),
    "ram": ("Memoria RAM", [("Módulos", "2 × 16 GB"), ("Velocidad", "6400 MT/s")])}
G = 2 ** 30
d.procesos_ram = lambda: [{"N": "chrome", "I": 9, "W": 2.9 * G}, {"N": "steam", "I": 8, "W": .8 * G}, {"N": "Discord", "I": 7, "W": .5 * G}] + [
    {"N": n, "I": 20 + i, "W": (.4 - i * .04) * G} for i, n in enumerate(("svchost", "explorer", "claude", "dwm", "MsMpEng", "OneDrive", "spotify"))]
TRIM = []
import time                                          # 1.70.1: tarda como en la realidad (antes nadie leía la respuesta)
d.ram_trim = lambda *a, **k: (time.sleep(1.6), TRIM.append(1), {"before": 12700, "after": 10200, "n": 5, "skipped": 0})[2]
CAP = sys.argv[1] if len(sys.argv) > 1 else None
GEO = sys.argv[2] if len(sys.argv) > 2 else "1280x800"
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def card(x): return next(c for c in root._deck_cards if c._base_text == x)
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def textos(): dk = deck(); return [dk.itemcget(i, "text") for i in dk.find_all() if dk.type(i) == "text" and dk.itemcget(i, "state") != "hidden"]
def cap(n):
    if CAP: root.update(); subprocess.run(["import", "-window", "root", CAP + n])
def tocar(kind, k, ult=False):
    hs = [h for h in root._deck_dict["hits"] if h[1] == kind and h[2][0] == k]; assert hs, (kind, k)
    x0, y0, x1, y1 = hs[-1 if ult else 0][0]; dk = deck(); x, y = (x0 + x1) // 2, y1 - 6
    top, izq = int(dk.canvasy(0)), int(dk.canvasx(0))
    dk.event_generate("<Motion>", x=x - izq, y=y - top); root.update(); assert dk.find_withtag("hov"), k
    bb = dk.bbox("hov"); assert bb[0] > hs[0][0][0] - 14 and bb[2] < hs[0][0][2] + 14, ("resaltado corrido", k, bb, hs[0][0])
    dk.event_generate("<ButtonPress-1>", x=x - izq, y=y - top); dk.event_generate("<ButtonRelease-1>", x=x - izq, y=y - top); root.update()
def paso(f, g, ms=700):
    def w():
        try: f()
        except Exception: traceback.print_exc(); root.destroy(); return
        root.after(ms, g) if g else fin()
    return w
def a(): root.geometry(GEO + "+0+0"); root.update(); root._nav("pc"); root.update()
def b():
    tx = textos()
    for x in ("Memoria RAM", "40 %", "RAM 40 %", "RX 9070 XT", "131 GB libres", "412 GB libres", "Liberar memoria", "Google Chrome", "2.9 GB", "PC Manager", "Elegir", "Ver la PC en el celular", "Encendida hace 1 d 6 h"):
        assert x in tx, (x, tx)
    assert any("9600X" in x for x in tx) and "ACCIONES" not in tx
    assert card(d.BTN_PCM)._box == (0, 0, 0, 0)
    cap("_ram.png"); 
    hh = [h for h in root._deck_dict["hits"] if h[1] == "pct"]; assert [h[2][0] for h in hh] == ["Refrescar PC", "PC Manager", "Ver la PC en el celular"]
    dk = deck(); dk.event_generate("<Motion>", x=hh[1][0][0] + 40, y=hh[1][0][1] + 20); root.update(); cap("_sobre.png")
    antes = [w for w in root.winfo_children() if w.winfo_class() == "Toplevel" and w.winfo_ismapped()]
    tocar("pct", "Ver la PC en el celular"); w = [w for w in root.winfo_children() if w.winfo_class() == "Toplevel" and w.winfo_ismapped() and w not in antes]; assert w; root._guia_cerrar(); root.update()
    tocar("pcp", "gpu", ult=True)
    tx = textos(); assert "Medir un juego" in tx and "16 GB" in tx and "Se ve al medir un juego" in tx, tx
    cap("_gpu.png"); tocar("pcp", "d0"); tx = textos(); assert "Disco C:" in tx and "Limpiar archivos basura" in tx and "Disco E:" in tx, tx
    tocar("pcp", "d1"); tx = textos(); assert "Ver qué hay en el disco" in tx and "412 GB" in tx, tx
    cap("_d1.png"); tocar("pcp", "cpu"); assert "Revisar errores de hardware" in textos()
    # la tarea en curso muestra su tarjeta con progreso; al terminar, se va
    root._prog[0]("Test de memoria RAM", det=True, cancel=lambda: None); root.update()
    assert card(d.BTN_RAM)._box[2] > 0 and card(d.BTN_RAM)._cancel_shown()
    cap("_prog.png"); card(d.BTN_RAM).configure(state="disabled"); root.update()
    tocar("pcp", "ram"); assert not [h for h in root._deck_dict["hits"] if h[1] == "pcb" and "30 min" in h[2][0]]
    card(d.BTN_RAM).configure(state="normal"); root.update(); assert [h for h in root._deck_dict["hits"] if h[1] == "pcb" and "30 min" in h[2][0]] == []
    tocar("pcb", "Liberar memoria")
def c():
    assert TRIM == [1] and any(x.startswith("Liberados 2.4 GB") for x in textos()), (TRIM, textos())
    root.geometry("700x800+0+0"); root.update()
def e():
    root._mipc["sel"] = "ram"; root._nav("pc"); root.update(); assert "Liberar memoria" in textos(); cap("_angosta.png")
    for p in ("inicio", "juegos", "pc", "red"): root._nav(p); root.update()
    R["ok"] = 1
def fin():
    if R.get("ok") and not ERR: print("OK ui_1700")
    root.destroy()
root.after(300, paso(a, paso(b, paso(c, paso(e, None), 900), 3200), 1500)); root.mainloop()
