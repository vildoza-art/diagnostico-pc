"""Arma un Python portátil para el instalador: copia el Python con el que se ejecuta este script (con tkinter),
sin lo que no hace falta, y le agrega pystray, Pillow y pip (pip hace falta para instalar solo, si se necesita,
el lector de sensores LibreHardwareMonitor). Uso: python tools/armar_runtime.py <carpeta_destino>"""
import os
import shutil
import subprocess
import sys

SKIP_DIRS = {p.lower() for p in (
    "Lib/test", "Lib/idlelib", "Lib/site-packages", "Lib/ensurepip", "Lib/lib2to3", "Lib/turtledemo",
    "Lib/tkinter/test", "Lib/unittest/test", "Doc", "Scripts", "include", "libs", "Tools", "tcl/tix8.4.3")}
SKIP_NAMES = {"__pycache__"}


def main():
    src = sys.base_prefix
    dst = os.path.abspath(sys.argv[1])
    if os.path.exists(dst):
        shutil.rmtree(dst)

    def ignore(d, names):
        rel = os.path.relpath(d, src).replace("\\", "/")
        out = []
        for n in names:
            r = (n if rel == "." else rel + "/" + n).lower()
            if n in SKIP_NAMES or r in SKIP_DIRS:
                out.append(n)
        return out
    shutil.copytree(src, dst, ignore=ignore)
    site = os.path.join(dst, "Lib", "site-packages")
    os.makedirs(site, exist_ok=True)
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--no-compile", "--disable-pip-version-check",
                           "--target", site, "pystray", "pillow", "pip"])
    exe = os.path.join(dst, "python.exe")
    subprocess.check_call([exe, "-c", "import tkinter, pystray, PIL, pip; tkinter.Tcl().eval('info patchlevel'); "
                                      "print('runtime ok', __import__('sys').version)"])
    total = sum(os.path.getsize(os.path.join(r, f)) for r, _d, fs in os.walk(dst) for f in fs)
    print("Python portátil listo en %s (%.0f MB)" % (dst, total / 2 ** 20))


if __name__ == "__main__":
    main()
