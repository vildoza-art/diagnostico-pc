import importlib.machinery, importlib.util, sys, tempfile, os
from urllib.parse import unquote
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
sys.excepthook = sys.__excepthook__
t = (r'File "C:\Users\Juan Perez\AppData\Local\x.py", C:/Users/juanp/Desktop, C:\Usuarios\Pepe\a.txt' +
     " equipo DESKTOP-ABC123 de juanp, ip 192.168.5.1 y 35.198.41.240, ping 1.1.1.1, driver 32.0.21045.16010, mail a.b@gmail.com")
r = d.sanitize_report(t, user="juanp", host="DESKTOP-ABC123")
for bad in ("Juan Perez", "juanp", "Pepe", "DESKTOP-ABC123", "192.168.5.1", "35.198.41.240", "gmail"):
    assert bad not in r, (bad, r)
for good in ("1.1.1.1", "32.0.21045.16010", r"C:\Users\<usuario>\AppData", "<equipo>", "<ip>", "<mail>"):
    assert good in r, (good, r)
# cola del registro
p = os.path.join(tempfile.mkdtemp(), "error_log.txt")
with open(p, "w", encoding="utf-8") as f:
    for i in range(50):
        f.write("[2026-11-29 01:%02d:00] [ERROR] fallo %d\nTraceback (most recent call last):\n  File x\nValueError: %d\n" % (i % 60, i, i))
tail = d.error_log_tail(p, 300)
assert "fallo 49" in tail and "fallo 10" not in tail and len(tail) <= 300 and tail.startswith("[2026"), tail
assert d.error_log_tail(p + "no") == ""
b = d.build_problem_report("Se cerró al medir", ["Programa: v1"], tail)
assert "### Qué pasó" in b and "Se cerró al medir" in b and "fallo 49" in b
u, cut = d.report_issue_url("[v1] x", b)
assert not cut and u.startswith(d.REPORT_ISSUES_URL) and "Se cerró al medir" in unquote(u)
u2, cut2 = d.report_issue_url("[v1] x", b * 40)
assert cut2 and len(u2) <= d.REPORT_URL_MAX and "recortado" in unquote(u2)
print("OK t_1460")
m, c = d.report_mailto_url("[v1] Se cerró", b)
assert m.startswith("mailto:diagnosticopc.soporte@gmail.com?subject=") and not c and "Se cerr" in unquote(m)
m2, c2 = d.report_mailto_url("[v1] x", b * 40)
assert c2 and len(m2) <= d.REPORT_MAILTO_MAX and "recortado" in unquote(m2)
print("OK mailto")
g, cg = d.report_webmail_url("gmail", "[v1] Se cerró", b)
assert g.startswith("https://mail.google.com/mail/?view=cm&fs=1&to=diagnosticopc.soporte@gmail.com&su=") and "body=" in g and not cg
o, co = d.report_webmail_url("outlook", "[v1] x", b * 60)
assert o.startswith("https://outlook.live.com/mail/0/deeplink/compose?to=diagnosticopc.soporte@gmail.com") and co and len(o) <= d.REPORT_URL_MAX
print("OK webmail")
p3 = os.path.join(tempfile.mkdtemp(), "error_log.txt")
open(p3, "w", encoding="utf-8").write("[2026-11-29 14:27:21] [INFO] Inicio del programa\n  contexto: x\n[2026-11-29 14:37:48] [WARN] No se pudo X\nTraceback\n[2026-11-29 15:48:57] [INFO] Programa actualizado\n")
tl = d.error_log_tail(p3)
assert "No se pudo X" in tl and "Inicio del programa" not in tl and "actualizado" not in tl, tl
print("OK solo avisos")
