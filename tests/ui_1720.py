# 1.72.0: la pantalla Chequeo
import importlib.machinery, importlib.util, tempfile, traceback, subprocess, sys, time, glob, os
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
G = 10 ** 9
INFO = {"cpu": [{"Name": "AMD Ryzen 5 9600X 6-Core Processor", "NumberOfCores": 6}], "board": [{"Manufacturer": "Gigabyte", "Product": "B850 AORUS ELITE WIFI7"}],
        "ram": [{"PartNumber": "F5-6400J3039G16G", "Capacity": 16 * 2 ** 30, "Speed": 6400, "ConfiguredClockSpeed": 6400, "ConfiguredVoltage": 1100, "SMBIOSMemoryType": 34}] * 2,
        "chassis": [3], "battery": [], "power": "GUID: 381b4222 (Equilibrado)", "bios": [], "gpu": [{"Name": "AMD Radeon RX 9070 XT"}],
        "disks": [{"Id": "0", "Name": "SK hynix P41", "Media": "SSD", "Bus": "NVMe", "Size": 1000 * G, "Health": "Healthy", "Rel": True, "Wear": 4, "Temp": 41},
                  {"Id": "1", "Name": "Kingston", "Media": "SSD", "Bus": "SATA", "Size": 480 * G, "Health": "Healthy", "Rel": True, "Wear": 9, "Temp": 33}],
        "vols": [{"L": "C", "Disk": "0", "Size": 998 * G, "Free": 210 * G}, {"L": "E", "Disk": "1", "Size": 480 * G, "Free": 11 * G}]}
EV = {"whea": [], "kp41": [{"t": "2026-12-18T22:14:03", "bug": "0", "btn": "0"}], "bsod": []}
def si(): time.sleep(1.0); return dict(INFO), None
def ce(since): time.sleep(1.4); return dict(EV, since=since), ""
d.collect_sysinfo, d.collect_events = si, ce
CAP = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "-" else None
GEO = sys.argv[2] if len(sys.argv) > 2 else "1280x800"
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def deck(): return [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def textos(): dk = deck(); return [dk.itemcget(i, "text") for i in dk.find_all() if dk.type(i) == "text" and dk.itemcget(i, "state") != "hidden"]
def cap(n):
    if CAP: root.update(); subprocess.run(["import", "-window", "root", CAP + n])
def tocar(kind, k, ult=False):
    hs = [h for h in root._deck_dict["hits"] if h[1] == kind and h[2][0] == k]; assert hs, (kind, k)
    x0, y0, x1, y1 = hs[-1 if ult else 0][0]; dk = deck(); x, y, top = int(x0 + x1) // 2, int(y0 + y1) // 2, int(dk.canvasy(0))
    dk.event_generate("<Motion>", x=x, y=y - top); root.update(); assert dk.find_withtag("hov"), k
    bb = dk.bbox("hov"); assert ult or (bb[0] > hs[0][0][0] - 14 and bb[2] < hs[0][0][2] + 14), ("resaltado corrido", k, bb, hs[0][0])
    dk.event_generate("<ButtonPress-1>", x=x, y=y - top); dk.event_generate("<ButtonRelease-1>", x=x, y=y - top); root.update()
def paso(f, g, ms):
    def w():
        try: f()
        except Exception: traceback.print_exc(); root.destroy(); return
        root.after(ms, g)
    return w
def a(): root.geometry(GEO + "+0+0"); root.update(); root._nav("chequeo"); root.update()
def b():
    tx = textos(); assert "Todavía no revisaste tu PC" in tx and "8 pruebas" in tx and tx.count("Sin revisar") == 8, tx
    assert not [h for h in root._deck_dict["hits"] if h[1] == "chq"]
    cap("_nada.png"); tocar("pcb", "Revisar mi PC")
def c():
    tx = textos(); assert "Revisando tu PC…" in tx and "5 de 8" in tx and tx.count("Revisando…") == 3, tx      # el sistema ya se leyó
    dk = deck(); R["p"] = [dk.coords(i) for i in root._chq["dot"]]; cap("_revisando.png")
def c2():
    dk = deck(); assert R["p"] != [dk.coords(i) for i in root._chq["dot"]], "la luz no gira"
def e():
    tx = textos()
    for x in ("6 de 8", "El disco E: está casi lleno", "E: casi lleno, 10 GB", "1 vez", "Los 2 están sanos", "Ver qué hay en el disco", "Ver el informe completo", "Equilibrado"):
        assert x in tx, (x, tx)
    assert root._chq["anim"] is None, "la animación siguió"
    assert not any(x.startswith("Resultado del chequeo") for x in tx) and root.tk.call(str(deck()), "itemcget", root._deck_dict["resw"], "-state") == "hidden"
    cap("_listo.png")
    tocar("chq", 6); tx = textos(); assert "La PC se apagó o reinició de golpe" in tx and any("Cuándo: 18/12 a las 22:14." in x for x in tx), tx; cap("_reinicio.png")
    tocar("chq", 1, ult=True); assert "Tus discos están sanos" in textos()
    aj = [open(p, encoding="utf-8").read() for p in glob.glob(t + "/**/*.json", recursive=True)]; assert any("chq_ult" in x for x in aj)
    root.geometry("700x800+0+0"); root.update()
def f():
    tx = textos(); assert "Espacio en los discos" in tx and "6 de 8" in tx, tx
    tocar("chq", 2); assert "El disco E: está casi lleno" in textos(); cap("_angosta.png")
    for p in ("inicio", "red", "chequeo", "informes"): root._nav(p); root.update()
    if not ERR: print("OK ui_1720")
    root.destroy()
root.after(300, paso(a, paso(b, paso(c, paso(c2, paso(e, paso(f, lambda: None, 1), 900), 4200), 250), 1500), 1200)); root.mainloop()
