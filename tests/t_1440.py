import importlib.machinery, importlib.util
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
es = """
Hay 1 interfaz en el sistema:

    Nombre                 : Wi-Fi
    Descripción            : Intel(R) Wi-Fi 6E AX211 160MHz
    Estado                 : conectado
    SSID                   : MiCasa
    Tipo de radio          : 802.11ax
    Banda                  : 2,4 GHz
    Canal                  : 6
    Velocidad de recepción (Mbps)  : 286.8
    Señal                  : 42%
"""
en = """    Name                   : Wi-Fi
    State                  : connected
    Radio type             : 802.11ax
    Band                   : 5 GHz
    Channel                : 36
    Signal                 : 92%
"""
w10 = """    Nombre                 : Wi-Fi
    Estado                 : conectado
    Canal                  : 149
    Se¤al                  : 80%
"""
six = "    Band                   : 6 GHz\n    Channel                : 37\n    Signal                 : 70%\n"
assert d.parse_wlan(es) == (2.4, 42), d.parse_wlan(es)
assert d.parse_wlan(en) == (5.0, 92)
assert d.parse_wlan(w10) == (5.0, 80), d.parse_wlan(w10)
assert d.parse_wlan(six) == (6.0, 70)
assert d.parse_wlan("") == (None, None)
assert d.net_link()["kind"] is None          # fuera de Windows: no inventa nada
print("OK t_1440")
