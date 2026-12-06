# 1.59.0: sección "Panel para tablet" en Opciones avanzadas. Prender, ver la dirección, recibir un pedido, apagar y
# cerrar el programa sin dejar el servidor abierto. Uso: xvfb-run -s "-screen 0 1600x1000x24" python3.12 ui_1590.py SALIDA
import importlib.machinery, importlib.util, tempfile, sys, os, json, socket, subprocess, urllib.request, threading
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
OUT = sys.argv[1] if len(sys.argv) > 1 else t
root = d.build_ui()
P = root._panel
R = {}

def paso1():
    root._open_adv(); root.update()
    R["apagado"] = (P["addr"].get(), P["st"].get())
    root.after(300, paso2)

def paso2():
    P["var"].set(True); P["toggle"](); root.update()
    srv = P["PANEL"]["srv"]
    R["activo"] = srv.activo
    R["puerto"] = srv.puerto
    try:
        R["datos"] = json.loads(urllib.request.urlopen("http://127.0.0.1:%d/datos" % srv.puerto, timeout=5).read())
    except Exception as e:
        R["datos"] = repr(e)
    root.after(2600, paso3)          # deja correr el refresco de la ventana (cada 2 s mientras está a la vista)

def paso3():
    root.update()
    R["addr"] = P["addr"].get(); R["st"] = P["st"].get()
    adv = [w for w in root.winfo_children() if w.winfo_class() == "Toplevel" and w.state() != "withdrawn"]
    if adv:
        a_ = adv[0]
        a_.geometry("900x980+0+0"); root.update()
    root.after(500, paso4)

def paso4():
    root.update()
    subprocess.run(["import", "-window", "root", os.path.join(OUT, "ui_1590_opciones.png")])
    srv = P["PANEL"]["srv"]
    hilo = srv.hilo
    P["var"].set(False); P["toggle"](); root.update()
    R["apagado_ok"] = (not srv.activo) and not hilo.is_alive()
    # prender de nuevo y cerrar el programa entero: no debe quedar el servidor
    P["var"].set(True); P["toggle"](); root.update()
    hilo2 = srv.hilo
    st = d.load_settings()
    R["guardado"] = (st["panel_on"], st["panel_port"])
    try:
        P["close"]()
    except Exception as e:
        R["close_err"] = repr(e)
    R["cerrado_ok"] = (not srv.activo) and not hilo2.is_alive()

root.after(1500, paso1)
try:
    root.mainloop()
except SystemExit:
    pass
print(json.dumps(R, ensure_ascii=False, default=str)[:1500])
assert R["apagado"][0] == "(apagado)", R
assert R["activo"] and isinstance(R["datos"], dict) and R["datos"]["version"] == d.VERSION, R
assert R["addr"].startswith("http://") and "Encendido" in R["st"], R
assert R["apagado_ok"] and R["cerrado_ok"] and R["guardado"][0] is True, R
print("OK ui_1590")
