# 1.67.1: barra de arriba propia (sin la de Windows): botones minimizar / maximizar / cerrar y arrastre
import importlib.machinery, importlib.util, tempfile, os, traceback
os.environ["DIAGPC_BARRA_PRUEBA"] = "1"
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
d.pcm_collect_quick = lambda solo_uso=False: {"ram": {"total_mb": 31892, "used_mb": 12700}, "c": {"letter": "C:", "total_gb": 929, "free_gb": 131}, "up": 3600 * 30, "fast": True}
MOV = []; d.marco_mover = lambda w, borde=None: MOV.append(borde)
root = d.build_ui(); ERR = []; R = {}
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
def a(): root.geometry("1200x780+0+0"); root.after(900, b)
def b():
  try:
      br = root._barra; W = br.winfo_width()
      assert br.winfo_ismapped() and br.winfo_height() > 20
      def clic(x, y):
          br.event_generate("<ButtonPress-1>", x=x, y=y); br.event_generate("<ButtonRelease-1>", x=x, y=y); root.update()
      llam = []; root._cerrar_x = lambda: llam.append("x")
      ic = []; root.iconify = lambda: ic.append(1)
      clic(W - 10, 16); assert llam == ["x"]
      clic(W - root._barra_bw * 3 + 5, 16); assert ic == [1], ic
      clic(300, 16); assert MOV == [None]                       # arrastrar desde la barra
      clic(300, 1); assert MOV[-1] == "n"                       # borde de arriba: agrandar
      # el botón de cerrar se ilumina al pasar el mouse
      br.event_generate("<Motion>", x=W - 10, y=16); root.update()
      assert any(br.itemcget(i, "fill") == "#c42b1c" for i in br.find_all() if br.type(i) == "rectangle")
      assert not ERR
      print("OK ui_1671"); root.destroy()
  except Exception:
    traceback.print_exc(); root.destroy()
root.after(300, a); root.mainloop()
