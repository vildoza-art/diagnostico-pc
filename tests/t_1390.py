import runpy, os
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
P = m["mn_parse_line"]
ts, pk = P("14:08:19.937939100 MAC Dest 0x000C2986BE53, MAC Src 0x247703FD6DE8, EtherType IPv4 , VlanId 0, IP Dest 192.168.25.181, IP Src 200.45.1.9, Protocol UDP , Port Dest 62594, Port Src 19300, TCPFlags 0")
assert abs(ts - (14 * 3600 + 8 * 60 + 19.9379391)) < 1e-6 and pk == ("200.45.1.9", 19300, "192.168.25.181", 62594), (ts, pk)
ts, pk = P("    192.168.5.20.50123 > 181.4.7.200.19300: UDP, length 120")
assert ts is None and pk == ("192.168.5.20", 50123, "181.4.7.200", 19300)
assert P("PktGroupId 1, PktNumber 1, Appearance 1, Direction Tx")[1] is None
assert m["mn_is_public"]("181.4.7.200") and not m["mn_is_public"]("192.168.5.1") and not m["mn_is_public"]("239.255.255.250")
# análisis: un rival a 60 paquetes/s con 3 cortes de 400 ms y una pausa de 20 s (entre rounds)
ts = []
t = 1000.0
for i in range(60 * 120):
    t += 1 / 60.0
    if i in (1000, 3000, 5000):
        t += 0.4
    if i == 4000:
        t += 20
    ts.append(t)
flows = {(50123, "181.4.7.200", 19300): {"in": ts, "out": 7000},
         (50124, "1.2.3.4", 443): {"in": ts[:500], "out": 10},           # QUIC del navegador: otro programa
         (60000, "5.6.7.8", 3000): {"in": ts, "out": 9}}
owners = {50123: "sparkingzero-win64-shipping.exe", 50124: "chrome.exe", 60000: "discord.exe"}
r = m["match_net_analyze"](flows, owners, None, {"181.4.7.200": [[0, 45], [1, 50], [2, -1], [3, 47]]})
assert len(r["peers"]) == 1, r
p = r["peers"][0]
assert p["gaps"] == 3 and p["pauses"] == 1 and 380 < p["gap_max"] < 430 and 55 < p["rate"] < 65, p
assert p["ping_med"] == 47 and abs(p["ping_loss"] - 25) < 1e-9
lvl, word, why = m["match_net_grade"](p)
assert word in ("Buena", "Regular"), (word, why)
F = m["match_net_lines"](r, {"loss_pct": 0, "p95": 20})
assert F[0][1].startswith("Conexión de la partida") and "181.4.7.200:19300" in F[0][2] and "ping 47 ms" in F[0][2], F
r2 = m["match_net_analyze"](flows, owners, "eFootball.exe")
assert r2["peers"] == []
assert "no se encontró" in m["match_net_lines"](r2)[0][2]
assert m["match_net_lines"]({"error": "necesita abrir el programa como administrador"})[0][2].startswith("No se midió")
s = m["match_net_summary"](r)
assert "in" not in s["peers"][0] and s["peers"][0]["ip"] == "181.4.7.200"
assert m["mn_available"]()[0] is False
print("OK t_1390")
import datetime as _d
hd = m["human_dur"]; assert hd(45) == "45 s" and hd(1940) == "32 min" and hd(3900) == "1 h 05 min" and hd(75000 * 60) == "1.250 h"
w = m["session_when_text"]; now = _d.datetime(2026, 11, 28, 23, 0)
assert w("/x/20261128_213837_eFootball.exe", now) == "hace 1 h" and w("/x/20261128_224500_a", now) == "hace 15 min"
assert w("/x/20261127_213837_a", now) == "ayer" and w("/x/20261124_213837_a", now) == "el 24/11" and w("nada", now) == ""
print("OK t_1390b")
