"""Imprime las notas de una versión, sacadas del registro de cambios del propio programa."""
import re
import sys

ver = sys.argv[1]
txt = open("diagnostico_bios.pyw", encoding="utf-8").read()
m = re.search(r"^  %s\s+(.*?)(?=^  \d+\.\d+\.\d+\s|^\"\"\")" % re.escape(ver), txt, re.S | re.M)
body = " ".join(line.strip() for line in m.group(1).splitlines()) if m else "Versión %s." % ver
sys.stdout.reconfigure(encoding="utf-8")
print(body)
