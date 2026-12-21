# 1.69.0: restos de pruebas viejas fuera de la carpeta del programa (solo esos nombres)
import os, tempfile, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
r = tempfile.mkdtemp(); os.makedirs(os.path.join(r, "temporales"))
for n in ("prueba_vidrio.pyw", "Probar modos.bat", "caidas_revisado.txt", "caidas_revisado2.txt", "ajustes.json",
          os.path.join("temporales", "rastro.txt"), os.path.join("temporales", "fallo_nativo.txt")):
    open(os.path.join(r, n), "w").write("x")
ido = d.restos_pruebas_limpiar(r)
assert sorted(ido) == sorted(["prueba_vidrio.pyw", "Probar modos.bat", "caidas_revisado.txt", "rastro.txt"]), ido
for n in ("caidas_revisado2.txt", "ajustes.json", os.path.join("temporales", "fallo_nativo.txt")):
    assert os.path.isfile(os.path.join(r, n)), n
assert d.restos_pruebas_limpiar(r) == []
print("OK t_1690")
