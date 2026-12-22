# 1.71.0: la pantalla Red
import importlib.machinery, importlib.util, tempfile, traceback, subprocess, sys, time
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
F = lambda med, jit=1, loss=0, n=40: {"med": med, "jit": jit, "loss": loss, "n": n}
MODO = sys.argv[3] if len(sys.argv) > 3 else "bien"
def quick(ev=None, prog=None, phase_s=1):
    for i in range(12):
        time.sleep(.1); prog and prog(i, 12, "ping sin carga")
    i, dn, u = (F(9), F(12, 2), F(22, 4)) if MODO == "bien" else (F(14, 3, 15), F(20), F(90, 9))
    return {"gw": "192.168.88.1", "gw_stats": F(.6, .2, n=20) if MODO == "bien" else F(18, 9, 15, 20), "phases": {"idle": i, "down": dn, "up": u},
            "mbps": {"down": 290.0, "up": 48.0}, "err": None, "grade": d.net_grade(i, dn, u)}
d.net_quick_test = quick
d.tcp_rtt = lambda *a, **k: ("1.2.3.4", [31, 30, 32, 31, 33, 31])
d.dns_system_servers = lambda: ["192.168.88.1"]
d.dns_query = lambda *a, **k: (1, None)
d.dns_bench = lambda sv, ev=None, prog=None: [{"name": n, "ip": ip, "cached": 1.0, "uncached": 20.0, "fail_pct": 0} for n, ip in sv]
d.net_link = lambda: {"kind": "cable", "band": None, "signal": None} if MODO == "bien" else {"kind": "wifi", "band": 5, "signal": 62}
CAP = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "-" else None
GEO = sys.argv[2] if len(sys.argv) > 2 else "1280x800"
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def textos(): dk = deck(); return [dk.itemcget(i, "text") for i in dk.find_all() if dk.type(i) == "text" and dk.itemcget(i, "state") != "hidden"]
def cap(n):
    if CAP: root.update(); subprocess.run(["import", "-window", "root", CAP + n])
def tocar(kind, k):
    hs = [h for h in root._deck_dict["hits"] if h[1] == kind and h[2][0] == k]; assert hs, (kind, k)
    x0, y0, x1, y1 = hs[0][0]; dk = deck(); x, y, top = (x0 + x1) // 2, (y0 + y1) // 2, int(dk.canvasy(0))
    dk.event_generate("<Motion>", x=x, y=y - top); root.update(); assert dk.find_withtag("hov"), k
    bb = dk.bbox("hov"); assert bb[0] > hs[0][0][0] - 14 and bb[2] < hs[0][0][2] + 14, ("resaltado corrido", k, bb, hs[0][0])
    dk.event_generate("<ButtonPress-1>", x=x, y=y - top); dk.event_generate("<ButtonRelease-1>", x=x, y=y - top); root.update()
def paso(f, g, ms):
    def w():
        try: f()
        except Exception: traceback.print_exc(); root.destroy(); return
        root.after(ms, g)
    return w
def a(): root.geometry(GEO + "+0+0"); root.update(); root._nav("red"); root.update()
def b():
    tx = textos(); assert "Todavía no probaste la red" in tx and "Tu PC" in tx and "ACCIONES" not in tx, tx
    cap("_nada.png"); tocar("pcb", "Probar la red")
def c():
    tx = textos(); assert any(x.startswith("Probando la red…") for x in tx), tx
    dk = deck(); R["p0"] = [dk.coords(i) for i in root._red["dots"]]; assert root._red["anim"]
    cap("_probando.png")
def c2():
    dk = deck(); assert [dk.coords(i) for i in root._red["dots"]] != R["p0"], "los puntitos no se mueven"
def e():
    tx = textos()
    if MODO == "bien":
        for x in ("Todo el camino anda bien", "9 ms", "menos de 1 ms", "31 ms", "Por cable", "Descargando a 290 Mbps", "22 ms", "Ninguno", "El tuyo está entre los más rápidos", "Probar de nuevo"):
            assert x in tx, (x, tx)
    else: assert "El problema está en tu casa" in tx and any("Wi-Fi 5 GHz" in x for x in tx), tx
    assert any(x.startswith("Última prueba: hoy") for x in tx)
    root.after(1, lambda: None); assert root._red["anim"] is None, "la animación siguió"
    cap("_listo.png")
    tocar("pcp", "red:casa"); assert "192.168.88.1" in textos(); cap("_router.png"); tocar("pcp", "red:casa"); assert "192.168.88.1" not in textos()
    antes = [w for w in root.winfo_children() if w.winfo_class() == "Toplevel" and w.winfo_ismapped()]
    tocar("pcb", "Opciones"); root.update()
    m = [w for w in root.winfo_children() if w.winfo_class() == "Toplevel" and w.winfo_ismapped() and w not in antes]; assert m, "sin menú"
    bx = [h for h in root._deck_dict["hits"] if h[1] == "pcb" and h[2][0] == "Opciones"][0][0]
    assert abs(m[0].winfo_rootx() - bx[0]) < 400 and m[0].winfo_rooty() > 200, (m[0].geometry(), bx)
    for w in m: w.destroy()
    import json, glob, os
    aj = [open(p, encoding="utf-8").read() for p in glob.glob(t + "/**/*.json", recursive=True)]; assert any("red_ult" in x for x in aj)
    root.geometry("700x800+0+0"); root.update()
def f():
    cap("_angosta.png"); dk = deck(); w0 = root._deck_dict["x0"]          # puntitos sobre el cable, no corridos
    xs = [dk.coords(i)[0] for i in root._red["dots"]]; cam = root._red["camino"]
    assert xs and min(xs) >= w0 + cam[0][0] - 2 and max(xs) <= w0 + cam[-1][0] + 2, (xs, w0, cam)
    for p in ("inicio", "pc", "red", "chequeo"): root._nav(p); root.update()
    if not ERR: print("OK ui_1710")
    root.destroy()
root.after(300, paso(a, paso(b, paso(c, paso(c2, paso(e, paso(f, lambda: None, 1), 900), 3000), 400), 900), 1200)); root.mainloop()
