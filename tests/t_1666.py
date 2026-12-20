# 1.66.6: lee del registro de eventos de Windows las caídas del programa
import os, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
OUT = """Event[0]:
  Log Name: Application
  Source: Application Error
  Date: 2026-12-20T13:19:50.1230000Z
  Event ID: 1000
  Level: Error
  Description:
Nombre de la aplicación con errores: pythonw.exe, versión: 3.13.17150.1013
Nombre del módulo con errores: Qt6Widgets.dll, versión: 6.12.1.0
Código de excepción: 0xc0000005
Desplazamiento de errores: 0x00000000001a2b3c
Ruta de acceso de la aplicación con errores: C:\\Program Files\\DiagnosticoPC\\runtime\\pythonw.exe

Event[1]:
  Log Name: Application
  Source: Application Error
  Date: 2026-12-20T10:00:00.0000000Z
  Description:
Faulting application name: chrome.exe
Faulting module name: chrome.dll
"""
q = []
r = d.caidas_windows_leer(0, correr=lambda a: (q.append(a), OUT)[1])
assert len(r) == 1, r
assert "Qt6Widgets.dll" in r[0] and "0xc0000005" in r[0] and r[0].startswith("2026-12-20T13:19"), r
assert q[0][0] == "wevtutil" and "Application Error" in q[0][3]
assert d.caidas_windows_leer(0, correr=lambda a: "") == []
def boom(a): raise OSError("x")
assert d.caidas_windows_leer(0, correr=boom) == []
print("OK t_1666")
