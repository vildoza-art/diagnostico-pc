import importlib.machinery, importlib.util, os, sys, tempfile, json, traceback, subprocess, time as _t, random
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
tmp = tempfile.mkdtemp(); d.APP_DIR = tmp; d.DATA_ROOT = tmp
if os.environ.get("THEME"): json.dump({"theme": "Claro" if os.environ["THEME"] == "light" else os.environ["THEME"]}, open(os.path.join(tmp, "ajustes.json"), "w"))
d.ensure_dependencies = lambda say: {"python_ok":True,"windows":True,"hardwaremonitor":True,"hm_error":""}
d.check_pawnio = lambda: None
d.steam_recent = lambda n=5: []
mode = sys.argv[1]; out = sys.argv[2]
import shutil
if os.environ.get("SESS"):
    for nm, src in (("20261129_221536_Overwatch.exe", "/mnt/user-data/uploads/ff7427a3-resumen.json"),
                    ("20261127_213307_eFootball.exe", "/mnt/user-data/uploads/d1279ba1-resumen.json")):
        sd = os.path.join(tmp, "sesiones", nm); os.makedirs(sd)
        shutil.copy(src, os.path.join(sd, "resumen.json"))
        open(os.path.join(sd, "informe.html"), "w").write("<html></html>")
d.pcm_collect_quick = lambda: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 4000}
def fake_net(cancel=None, on_progress=None, phase_s=10):
    for x in range(30):
        if cancel is not None and cancel.is_set(): raise d.Cancelled()
        on_progress and on_progress(x + 1, 30, "ping descargando" if x > 10 else "ping sin carga"); _t.sleep(0.05)
    ph = {"idle": {"med": 12.0, "jit": 2.0, "loss": 0.0, "n": 40}, "down": {"med": 16.0, "jit": 3, "loss": 0, "n": 40},
          "up": {"med": 41.0, "jit": 4, "loss": 0, "n": 40}}
    return {"gw": "192.168.5.1", "phases": ph, "mbps": {"down": 640.0, "up": 38.0}, "err": None,
            "grade": d.net_grade(ph["idle"], ph["down"], ph["up"]), "gw_stats": {"med": 0.0, "jit": 0, "loss": 0.0, "n": 20}}
d.net_quick_test = fake_net
d.tcp_rtt = lambda host, port=443, tries=10, cancel=None, timeout=2.0: ("1.2.3.4", [27, 28, 28, 29, 27, 28, 31, 28, 27, 28])
d.dns_system_servers = lambda: ["192.168.5.1"]
L = {"192.168.5.1": (1.5, 38), "1.1.1.1": (11, 30), "8.8.8.8": (13, 45), "9.9.9.9": (28, 70), "208.67.222.222": (24, 60)}
def fq(ip, name, timeout=1.5):
    _t.sleep(0.003)
    c, u = L[ip]; unc = name.count(".") == 2 and len(name.split(".")[0]) == 12
    return ((u if unc else c) + random.random() * 2, 3 if unc else 0)
d.dns_query = fq
class FakeNS:
    def __init__(self): self.rows, self.gw, self.inet = [], "192.168.5.1", "1.1.1.1"; self.i = 0
    def start(self):
        import threading
        self._st = threading.Event()
        def run():
            while not self._st.is_set():
                t = d.time.time(); k = len(self.rows)
                self.rows.append([t, 0.0, -1 if (60 < k < 120 and k % 4 == 0) else 12.0 + random.random() * 3]); _t.sleep(1/60)
        threading.Thread(target=run, daemon=True).start()
    def stop(self): self._st.set()
    def meta(self): return {"gw": self.gw, "inet": self.inet, "rows": list(self.rows)}
d.NetSampler = FakeNS
class FT:
    def __init__(self): self.t0 = _t.time()
    def __getattr__(self, n): return getattr(_t, n)
    def time(self): r = _t.time(); return self.t0 + (r - self.t0) * (60 if mode == "long" else 1)
root = d.build_ui()
root.report_callback_exception = lambda *a: traceback.print_exception(*a)
def find(w, txt):
    for c in w.winfo_children():
        try:
            if c.cget("text") == txt: return c
        except Exception: pass
        r = find(c, txt)
        if r: return r
def findcard(w, txt):
    return next(c for c in root._deck_cards if c._base_text == txt)
def shot(name):
    root.update(); subprocess.run(["import", "-window", "root", out.replace(".png", "_%s.png" % name)])
def go():
    print("go", flush=True)
    card = findcard(root, "Probar la red")
    if mode == "indet":
        ps, pset, pd = root._prog
        stop = []
        ps("Revisando la PC — 00:12", det=False, cancel=lambda: stop.append(1), detail="Leyendo eventos de Windows")
        root.after(700, lambda: shot("a"))
        root.after(1100, lambda: shot("b"))
        def fin():
            pd("ok", "Chequeo terminado", "Todo bien")
            shot("done")
            ps("Test de memoria RAM — 0 %", det=True, cancel=lambda: 0)
            pset(pct=37, title="Test de memoria RAM — 37 %")
            shot("ram"); root.destroy()
        root.after(1600, fin)
        return
    if mode == "hover":
        deckw = [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
        root.update()
        first = min(deckw.find_withtag("dyn"))
        hits = list(root._deck_hits())
        chip = next(b for b, k, d in hits if k == "chip")
        row = next(b for b, k, d in hits if k == "row")
        tile = next(b for b, k, d in hits if k == "tile")
        for b in (chip, row, tile, chip, row, tile):
            deckw.event_generate("<Motion>", x=(b[0] + b[2]) // 2, y=(b[1] + b[3]) // 2); root.update()
            assert min(deckw.find_withtag("dyn")) == first, "se redibujó todo"
            assert deckw.find_withtag("hov"), "sin resaltado"
        shot("tilehover")
        deckw.event_generate("<Motion>", x=(row[0] + row[2]) // 2, y=(row[1] + row[3]) // 2); root.update()
        shot("rowhover")
        btn = find(root, "Detalles técnicos")
        if btn is not None:
            btn.invoke(); root.update(); shot("det"); btn2 = find(root, "Ocultar detalles") or btn; btn2.invoke(); root.update()
        deckw.event_generate("<Motion>", x=chip[0] + 3, y=chip[1] + 5); root.update(); shot("chiphover")
        deckw.event_generate("<Leave>"); root.update()
        assert not deckw.find_withtag("hov")
        print("hover ok", flush=True); root.destroy(); return
    if mode == "menu":
        c0 = findcard(root, "PC Manager"); x0, y0, x1, y1 = c0._box
        dk = c0._more  # None
        deckw = [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
        deckw.event_generate("<Motion>", x=(x0 + x1) // 2, y=(y0 + y1) // 2); root.update()
        shot("main")
        fr = findcard(root, "Probar la red")
        print("click", flush=True); fr._more_fn(fr._more); print("clicked", flush=True); root.after(500, lambda: (print("shot", flush=True), shot("menu"), print("done", flush=True), root.destroy()))
    elif mode == "full":
        findcard(root, "Probar la red")._cmd()
        root.after(1200, lambda: shot("prog"))
        root.after(9000, lambda: (shot("res"), root.destroy()))
    elif mode == "long":
        d.time = FT()
        fr = findcard(root, "Probar la red"); fr._more_fn(fr._more)
        def pick():
            r = find(root, "5 minutos"); r.event_generate("<Button-1>")
        root.after(500, pick)
        root.after(2500, lambda: shot("prog"))
        root.after(10000, lambda: (shot("res"), root.destroy()))
root.after(2500, go)
root.mainloop()
print("OK ui_1530", mode)
