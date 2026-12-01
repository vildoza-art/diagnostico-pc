import importlib.machinery, importlib.util
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
import sys; sys.excepthook = sys.__excepthook__
ok = [12.0] * 40
one = d.net_stats([12.0] * 39 + [-1])          # 1 de 40: el caso de la captura (3 %)
two = d.net_stats([12.0] * 38 + [-1, -1])
base = d.net_stats(ok)
g = d.net_grade(one, base, base); r = d.net_reason(one, base, base)
assert g[0].startswith("Excelente") and "suelto" in r, (g, r)
g2 = d.net_grade(two, base, base)
assert g2[0] == "Regular" and "sin carga" in d.net_reason(two, base, base), g2
assert d.net_grade(base, base, base)[0].startswith("Excelente") and "estable" in d.net_reason(base, base, base)
print("OK t_1441")
