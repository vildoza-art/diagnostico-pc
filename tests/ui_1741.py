# 1.74.1: el panel de la bandeja no se corre ni queda estirado cuando aparece o se va un renglón (cancelar la prueba de red)
import os as _os; _os.environ["DIAGPC_QT_INPROC"] = "1"
import importlib.machinery, importlib.util, tempfile, os, sys, time, traceback
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
import PySide6, shiboken6
os.makedirs(os.path.join(t, "qt"))
for m in (PySide6, shiboken6): os.symlink(os.path.dirname(m.__file__), os.path.join(t, "qt", os.path.basename(os.path.dirname(m.__file__))))
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
root = d.build_ui(); QF = root._qf; ERR = []; H = []
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
M = {"status": None, "msg": None, "upd": None}
LARGO = "La prueba se cortó. " * 8
PASOS = [("nada", {}), ("probando", {"status": ("Probando la red: descargando con cuatro conexiones a la vez para cargar la línea", 40)}),
         ("cancelando", {"status": ("Cancelando…", None), "msg": ("Cortando las descargas de prueba…", "#ffb000")}), ("cancelado", {}),
         ("mensaje largo", {"msg": (LARGO, "#ffb000")}), ("version", {"upd": {"title": "Versión nueva 9.9", "sub": "Tocá para instalarla (el programa se reinicia solo)."}}), ("fin", {})]
def a():
    root._fly_open(); root.update(); w = QF["w"]; mod = w.api["model"]
    w.api = dict(w.api, model=lambda: dict(mod(), **dict(M)))
    root.after(900, lambda: b(0))
def b(i):
    M.update(status=None, msg=None, upd=None); M.update(PASOS[i][1]); QF["w"].refrescar(); root.after(500, lambda: c(i))
def c(i):
    w = QF["w"]; g = w.geometry(); ag = w.screen().availableGeometry(); H.append((PASOS[i][0], g.y(), g.height(), ag.bottom() + 1 - g.bottom() - 1))
    if i + 1 < len(PASOS): b(i + 1); return
    print(H)
    h = {n: x[0] for n, *x in [(n, (y, al, ab)) for n, y, al, ab in H]}
    ok = all(ab == 12 for _n, _y, _a, ab in H) and h["nada"] == h["cancelado"] == h["fin"] and h["probando"][1] > h["nada"][1] and h["mensaje largo"][1] > h["nada"][1] + 40 and not ERR
    for l in (w.msg, w.st_t): assert l.height() >= 0
    print("OK ui_1741" if ok else "MAL"); os._exit(0 if ok else 1)
root.after(25000, lambda: os._exit(1)); root.after(1500, a); root.mainloop()
