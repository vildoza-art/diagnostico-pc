import importlib.machinery, importlib.util, os, tempfile
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
assert tuple(map(int, d.VERSION.split("."))) >= tuple(map(int, "1.8.0".split(".")))
def SI(cpu, parts, cfg, mtype, gpu="AMD Radeon RX 9070 XT", chassis=(3,), battery=(), power=""):
    return {"cpu": [{"Name": cpu}], "ram": [{"PartNumber": p, "ConfiguredClockSpeed": cfg, "Capacity": 16 * 2**30,
                                             "SMBIOSMemoryType": mtype, "ConfiguredVoltage": 1100} for p in parts],
            "gpu": [{"Name": gpu}], "bios": [], "board": [], "chassis": list(chassis), "battery": list(battery), "power": power}
def MON(tmax, soc=None, fclk=None):
    st = {("Cpu", "CPU", "Temperature", "CPU (Tctl/Tdie)"): {"min": 40, "max": tmax, "avg": 60, "n": 100, "last": 50}}
    if soc: st[("Cpu", "CPU", "Voltage", "CPU VDDCR_SOC Voltaje")] = {"min": soc, "max": soc, "avg": soc, "n": 100, "last": soc}
    if fclk: st[("Cpu", "CPU", "Clock", "Infinity Fabric Reloj (FCLK)")] = {"min": fclk, "max": fclk, "avg": fclk, "n": 100, "last": fclk}
    return {"stats": st, "duration": 600, "series": []}
EV = {"whea": [], "kp41": [], "bsod": []}
def run(si, mon, exp=None):
    v, F = d.analyze(si, EV, mon, {"sensors_ok": True, "expected_mts": exp, "window_desc": "x"})
    return {f[1]: f for f in F}, v
# 1) tu PC: AM5, G.Skill 6400 a 6000 elegido a mano
si = SI("AMD Ryzen 5 9600X 6-Core Processor", ["F5-6400J3039G16G"] * 2, 6000, 34)
pi = d.platform_info(si); print("tu PC:", pi)
assert pi["socket"] == "AM5" and pi["ram_type"] == "DDR5" and pi["rated_mts"] == 6400 and pi["tjmax"] == 95 and not pi["laptop"]
F, v = run(si, MON(83, 1.265, 1996), exp=6000)
assert F["Velocidad de la RAM"][0] == d.OK and "VSOC" in F and F["Infinity Fabric (FCLK)"][0] == d.OK and F["Temperatura del CPU"][0] == d.OK
assert "Ryzen 9000" in F["Frecuencias (referencia)"][2] if "Frecuencias (referencia)" in F else True
F2, _ = run(si, MON(83, 1.265, 1996))      # automático: el kit es 6400 y corre a 6000
assert "Velocidad de la RAM" in F2 and "6000 es la velocidad" in F2["Velocidad de la RAM"][2], F2.keys()      # 1.79.0: en AM5 no es un problema
# 2) Intel 14700K + Corsair 6000 corriendo a 4800 (sin XMP), NVIDIA
si = SI("Intel(R) Core(TM) i7-14700K", ["CMK32GX5M2B6000C36"] * 2, 4800, 34, gpu="NVIDIA GeForce RTX 4070")
pi = d.platform_info(si); print("intel:", pi)
assert pi["vendor"] == "intel" and pi["intel_raptor"] and pi["rated_mts"] == 6000 and pi["tjmax"] == 100
F, v = run(si, MON(96, 1.2, 2000))
k = [t for t in F if t.startswith("RAM por debajo")]; assert k and "XMP" in F[k[0]][3], F.keys()
assert "VSOC" not in F and "Infinity Fabric (FCLK)" not in F and "Intel de 13.ª/14.ª generación" in F
assert F["Temperatura del CPU"][0] == d.WARN       # 96 °C: cerca del límite de 100, no crítico
# 3) AM4 5800X3D + DDR4 3600 con FCLK 1800
si = SI("AMD Ryzen 7 5800X3D 8-Core Processor", ["F4-3600C16-8GVKC"] * 2, 3600, 26)
pi = d.platform_info(si); print("am4:", pi)
assert pi["socket"] == "AM4" and pi["x3d"] and pi["tjmax"] == 89 and pi["ram_type"] == "DDR4" and pi["rated_mts"] == 3600
F, v = run(si, MON(86, 1.1, 1800))
assert F["Infinity Fabric (FCLK)"][0] == d.OK and F["Temperatura del CPU"][0] == d.WARN and F["Velocidad de la RAM"][0] == d.OK
assert F["VSOC"][0] == d.INFO
# 4) notebook Ryzen 7840HS, 1 módulo, a batería
si = SI("AMD Ryzen 7 7840HS w/ Radeon 780M Graphics", ["M425R1GB4BB0-CWM0D"], 5600, 34, gpu="AMD Radeon 780M Graphics",
        chassis=(10,), battery=({"BatteryStatus": 1, "EstimatedChargeRemaining": 70},),
        power="GUID del plan de energía: 381b4222-f694-41f0-9685-ff5bb260df2e  (Equilibrado)")
pi = d.platform_info(si); print("notebook:", pi)
assert pi["laptop"] and pi["mobile"] and pi["socket"] is None and pi["rated_mts"] is None
F, v = run(si, MON(92))
assert "Notebook usando la batería" in F and F["Plan de energía"][2] == "Activo: Equilibrado." and "VSOC" not in F
assert "ranura libre" in F["Módulos de RAM"][3] and F["Velocidad de la RAM"][0] == d.INFO
assert F["Temperatura del CPU"][0] == d.OK       # límite de notebook AMD: 100
# 5) CPU desconocido y sin datos de sistema: no se rompe
F, v = run(SI("Qualcomm Snapdragon X Elite", [""], 0, 0), MON(70)); assert "Equipo detectado" in F
v, F_ = d.analyze(None, None, None, {"sensors_ok": False}); assert v.startswith("NO SE PUDO")
# 6) informe y recomendaciones por plataforma
L = d.build_report(si, EV, MON(92), {"sensors_ok": True, "expected_mts": None, "window_desc": "x"})[0]
assert "Velocidad de RAM esperada: desconocida" in L and "Curve Optimizer: CoreCycler" not in L and "VSOC/FCLK" not in L
fp = d.analyze_fps([(1.8e9 + i * 0.01, 10.0 if i % 600 else 10.0, 9.5, 3.0, "Hardware: Independent Flip", 0, 1, 5.0) for i in range(30000)], None, 165, "x.exe")
print("Etapa 8 OK")
