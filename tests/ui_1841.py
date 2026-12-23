# 1.84.1: "Volver a analizar la última partida" recupera una medición que quedó a medias (UTF-16, carpeta "captura")
import os as _os; _os.environ["DIAGPC_QT_INPROC"] = "1"
import importlib.machinery, importlib.util, tempfile, os, sys, time, json, traceback
loader = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
d = importlib.util.module_from_spec(importlib.util.spec_from_loader("diag", loader)); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = d.DATA_ROOT = t; d.steam_recent = lambda n=5: []
cap = t + "/sesiones/20261222_233532_captura"; os.makedirs(cap); w0 = time.time() - 400
R = ["Application,ProcessID,CPUStartQPCTimeInMs,MsBetweenPresents,MsCPUBusy,MsGPUBusy"]; q = 1000.0
while q < 201000: q += 6.25; R.append("bf6.exe,10,%.3f,6.250,4,5" % q)
open(cap + "/cuadros_20261222_233532.csv", "wb").write(b"\xff\xfe" + "\r\n".join(R + [""]).encode("utf-16-le"))
json.dump({"qpc0_ms": 0.0, "wall0": w0, "wall1": w0 + 201}, open(cap + "/cuadros_20261222_233532.json", "w"))
root = d.build_ui(); ERR = []; root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def fin(n=0):
    ses = os.listdir(t + "/sesiones")
    p = t + "/sesiones/20261222_233532_bf6.exe"
    if ses == ["20261222_233532_bf6.exe"] and os.path.exists(p + "/resumen.json") and [x for x in os.listdir(p) if x.endswith(".html")]:
        r = json.load(open(p + "/resumen.json")); assert r["game"] == "bf6.exe" and abs(r["avg_fps"] - 160) < 1 and not ERR, r
        print("OK ui_1841", sorted(os.listdir(p))); os._exit(0)
    if n > 60: print("no se recuperó", ses, [os.listdir(t + "/sesiones/" + x) for x in ses]); os._exit(1)
    root.after(500, fin, n + 1)
root.after(2500, lambda: (root._reanalizar(), fin())); root.mainloop()
