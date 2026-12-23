# 1.74.0: panel de la bandeja nuevo (imagen del juego, relojes, botones rápidos) y resultados en el costado
import os as _os; _os.environ["DIAGPC_QT_INPROC"] = "1"
import importlib.machinery, importlib.util, tempfile, os, sys, time, traceback, json, pickle
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
import PySide6, shiboken6
from PIL import Image, ImageDraw
os.makedirs(os.path.join(t, "qt"))
for m in (PySide6, shiboken6): os.symlink(os.path.dirname(m.__file__), os.path.join(t, "qt", os.path.basename(os.path.dirname(m.__file__))))
UP = {"h": 30}
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * UP["h"], "fast": True}
im = Image.new("RGB", (960, 310), "#c98a4b"); dr = ImageDraw.Draw(im); dr.polygon([(0, 310), (0, 180), (300, 90), (520, 200), (760, 60), (960, 190), (960, 310)], fill="#3b3a38"); im.save(t + "/arte.png")
p = os.path.join(t, "sesiones", "20261209_232855_bf6.exe")
def sesion():
    os.makedirs(p); open(p + "/informe.html", "w").write("x")
    json.dump({"game": "bf6.exe", "avg_fps": 153, "low1_fps": 101, "target": 160, "share": {"gpu": 60, "tope": 25}, "below_target_pct": 35, "notable_episodes": 5, "play_duration": 801, "metodo": 3, "game_mode": True}, open(p + "/resumen.json", "w"))
d.steam_recent = lambda n=5: []; d.steam_art = lambda a, root=None: t + "/arte.png"
d.juegos_recientes = lambda *a, **k: [{"src": "Steam", "appid": "1", "name": "Battlefield™ 6", "exe": "bf6.exe", "exes": ["bf6.exe"], "last": time.time() - 86400 * 12, "mins": 60, "running": False, "dir": "bf6"}]
root = d.build_ui(); ERR = []; QF = root._qf
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
CAP = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "-" else None
def cap(n): 
    if CAP: QF["w"].grab().save(CAP + n)
def rec(w): QF["app"].processEvents()
def corto(w):
    from PySide6.QtWidgets import QLabel
    from PySide6.QtCore import Qt
    for l in w.findChildren(QLabel):                          # ningún texto cortado ni ícono recortado
        if l.isVisible() and not l.wordWrap() and l.text() and l.textFormat() == Qt.PlainText:
            assert l.fontMetrics().horizontalAdvance(l.text()) <= l.width() + 1 and l.height() >= l.fontMetrics().height() - 1, ("cortado", l.text(), l.width())
        pm = l.pixmap()
        if l.isVisible() and pm is not None and not pm.isNull(): assert pm.deviceIndependentSize().height() <= l.height() + 1, "ícono recortado"
def paso(f, g, ms):
    def w():
        try: f()
        except Exception: traceback.print_exc(); os._exit(1)
        root.after(ms, g)
    return w
def a(): root._fly_open(); root.update()
def b():
    w = QF["w"]; m = root._qf_model(); pickle.dumps(m)
    assert w.last_t.text() == "Medí tu primer juego" and not w.last_v.isVisible() and w.btn["game"]["t"].text() == "Medir un juego" and w.btn["game"]["zt"].text() == "Opciones", w.last_t.text()
    assert m["net"]["value"] == "—" and m["rapidos"]["check"]["sub"] == "Sin revisar"; corto(w); cap("_nuevo.png")
    sesion(); N = {"med": 13.2, "min": 9, "max": 22, "p95": 18, "jitter": 2, "sent": 30, "lost": 0, "loss": 0.0}
    root._red_test({"phases": {"idle": N, "down": dict(N, med=20), "up": dict(N, med=22)}, "grade": ("BUENA", "ok", ""), "t": time.time() - 86400})
    root._chq_test({"t": time.time(), "desc": "", "pr": [{"niv": "ok"}] * 7 + [{"niv": "warn"}]}); root._last_refresh(); w.refrescar()
def c():
    w = QF["w"]; w.refrescar(); rec(w); m = root._qf_model()
    assert w.last_t.text() == "Battlefield 6" and "9/12, 153 FPS, 1 % bajo 101" in w.last_s.text() and "Bien, con caídas" in w.last_s.text() and w.last_v.isVisible() and m["last"]["art"], (w.last_t.text(), w.last_s.text())
    assert [w.tiles[k]["val"].text() for k in ("ram", "disk", "net")] == ["40 %", "131", "13"] and m["net"]["col"] == "#8fe05a"
    assert w.btn["check"]["sub"].text() == "7 de 8 bien" and w.btn["gm"]["sub"].text() == "Apagado" and not w.msg.isVisible() and not w.st.isVisible(); corto(w); cap("_listo.png")
    print("tamaño", w.width(), w.height()); assert w.height() < 560
    dk = [x for x in root.winfo_children() if x.winfo_class() == "Canvas"][0]; tx = [dk.itemcget(i, "text") for i in dk.find_withtag("side") if dk.type(i) == "text"]
    assert "13 ms" in tx and "1 aviso" in tx, tx
    # cada botón llama a lo suyo, y el clic derecho en Refrescar abre la lista
    from PySide6.QtTest import QTest
    from PySide6.QtCore import Qt
    L = []; viejo = w.api["acts"]; w.api = dict(w.api, acts={k: (lambda *x, k=k: L.append(k)) for k in viejo})
    for z in (w.last, w.btn["game"]["card"], w.btn["game"]["zone"], *(w.tiles[k]["card"] for k in w.tiles), *(w.btn[k]["card"] for k in ("gm", "hero", "check", "pcm")), w.ver.parentWidget()): QTest.mouseClick(z, Qt.LeftButton)
    QTest.mouseClick(w.btn["hero"]["card"], Qt.RightButton)
    assert L == ["last", "game", "game_zone", "ram", "disk", "net", "gm", "hero", "check", "pcm", "ver", "hero_more"], L
    w.api = dict(w.api, acts=viejo)
    # midiendo (1.84.0): paso a paso
    import types
    root._S["pm"] = types.SimpleNamespace(_net=None); root._S["game_t0"] = time.time() - 5; root._prog[0]("Midiendo el juego — 00:05", det=False, cancel=lambda: 0); QF["ram_res"] = None; w.refrescar(); w.refrescar(); rec(w); corto(w); cap("_midiendo0.png")
    est = lambda: [x[0] for x in w.last.vivo["pasos"]]; g = w.btn["game"]
    assert est() == ["ok", "ya", "no", "no"] and g["card"].isHidden() and g["zone"].isVisible() and g["zt"].text() == "Cancelar" and w.height() < 430, (est(), w.height())
    assert w.last_t.isHidden() and all(w.tiles[k]["card"].isHidden() for k in w.tiles) and all(w.btn[k]["card"].isHidden() for k in ("gm", "hero", "check", "pcm"))
    root._S["game_t0"] = time.time() - 130; w.refrescar(); assert not g["card"].isHidden(); root._S["game_t0"] = time.time() - 60    # sin juego reconocido igual se puede terminar
    V = d.Vivo(); root._S["vivo"] = V; [V.anotar(True, "bf6.exe") for _ in range(200)]; w.refrescar(); rec(w); corto(w); cap("_midiendo.png")
    assert est() == ["ok", "ok", "ya", "no"] and w.last.vivo["pasos"][1][1] == "Battlefield 6 abierto" and w.last.vivo["pasos"][2][1] == "Jugaste 3:20" and g["t"].text() == "Ver resultado", w.last.vivo
    assert w.last.pm is not None and w.last.height() == 322 and w.last.reloj.isActive(); n = w.last.veces; [(w.refrescar(), rec(w)) for _ in range(10)]; assert w.last.veces - n <= 1, "sin cambios no se redibuja"
    t1 = time.process_time(); N = 200
    for k in range(N): V.anotar(True, "bf6.exe"); w.refrescar(); rec(w)
    print("cada actualización: %.2f ms de CPU" % ((time.process_time() - t1) * 1000 / N))
    t1 = time.process_time(); r1 = time.time()
    while time.time() - r1 < 3: rec(w); time.sleep(0.01)
    print("latido: %.1f %% de un núcleo" % (100 * (time.process_time() - t1) / 3)); V.anotar(False, None)
    [V.anotar(True, "bf6.exe") for _ in range(300)]; V.anotar(False, "bf6.exe"); w.refrescar(); rec(w); corto(w); cap("_midiendo2.png"); assert est() == ["ok", "ok", "ok", "ya"]
    root._S.pop("vivo"); root._S["pm"] = None; root._prog[2]("ok", "Medición lista", "");  QF["ram_res"] = ("RAM liberada: 2.0 GB", True, 30.0); w.refrescar(); assert not w.last_t.isHidden() and w.last.height() == 176 and not w.last.reloj.isActive() and not g["card"].isHidden() and not w.tiles["ram"]["card"].isHidden() and w.tiles["ram"]["val"].text() == "30 %" and "liberada" in w.msg.text() and not w.btn["pcm"]["card"].isHidden()
    w.cerrar()
def e(): UP["h"] = 24 * 20; root._fly_open(); root.update()
def f():
    w = QF["w"]; assert "reiniciar" in w.msg.text(), w.msg.text(); rec(w); cap("_reiniciar.png")
    assert not ERR; print("OK ui_1740"); os._exit(0)
root.after(25000, lambda: (print("timeout"), os._exit(1)))
root.after(2500, paso(a, paso(b, paso(c, paso(e, paso(f, lambda: None, 1), 900), 900), 700), 1000)); root.mainloop()
