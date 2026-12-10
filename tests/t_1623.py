# 1.62.3: tráfico de la partida a nombre de steam.exe cuenta como del juego
import os, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
t0 = 1000.0
flows = {(59743, "186.22.74.206", 58388): {"in": [t0 + i / 53.0 for i in range(53 * 300)], "out": 15000},
         (61172, "104.29.133.87", 19332): {"in": [t0 + i / 12.0 for i in range(12 * 300)], "out": 900}}
owners = {59743: "steam.exe", 61172: "discord.exe"}
r = d.match_net_analyze(flows, owners, game="sparkingzero-win64-shipping.exe")
assert [p["ip"] for p in r["peers"]] == ["186.22.74.206"], r
print("OK t_1623")
