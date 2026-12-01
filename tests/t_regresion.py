import importlib.machinery, importlib.util, re, json, subprocess, sys, time, queue, struct
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
ok = []
ram = lambda v, volt=1100: {"cpu": [{"Name": "AMD Ryzen 5 9600X 6-Core Processor"}],
                            "ram": [{"ConfiguredClockSpeed": v, "Capacity": 17179869184, "ConfiguredVoltage": volt}] * 2}
noev = {"whea": [], "bsod": [], "kp41": []}
ctx = {"admin": True, "sensors_ok": True, "window_desc": "x", "ram_test_marked": True}

# RAM objetivo
t, _ = d.build_report(ram(6000), noev, None, dict(ctx, expected_mts=6000)); assert "Configurada a 6000 MT/s (objetivo 6000, elegida a mano)" in t
t, _ = d.build_report(ram(6000), noev, None, dict(ctx, expected_mts=6400)); assert "RAM por debajo de lo esperado (6400 MT/s, elegida a mano)" in t
t, _ = d.build_report(ram(3000), noev, None, ctx); assert "Configurada a 6000 MT/s" in t   # AM5 = DDR5: 3000 es el reloj real
t, _ = d.build_report(ram(6000), noev, None, ctx); assert "No pude saber la velocidad de tu kit" in t; ok.append("RAM objetivo")

# BugCheck (evento 41 decimal + 1001 texto en español)
ev = {"whea": [], "bsod": [{"t": "t", "msg": "La comprobación de errores fue: 0x0000003b (0x00000000c0000005, 0x1, 0x2, 0x0)."}],
      "kp41": [{"t": "a", "bug": "59", "btn": "0"}, {"t": "b", "bug": "0", "btn": "0"}, {"t": "c", "bug": "0", "btn": "5"}]}
codes, nc, btn = d.bugcheck_codes(ev); assert codes == {0x3B: 1} and nc == 2 and btn == 1
t, v = d.build_report(ram(6000), ev, None, ctx); assert "BugCheck 0x0000003B (SYSTEM_SERVICE_EXCEPTION)" in t and "arranque siguiente" in t; ok.append("BugCheck")

# HWiNFO: parser + acentos + GPU dGPU
def b(s_, n): return s_.encode("cp1252")[:n-1].ljust(n, b"\0")
sens = ["CPU [#0]: AMD Ryzen 5 9600X", "dGPU [#0]: AMD Radeon RX 9070 XT"]
ents = [(1, 0, "CPU (Tctl/Tdie)", "°C", 66.0), (7, 0, "Utilización total de la CPU", "%", 10.0), (7, 1, "GPU Utilization", "%", 95.0), (2, 1, "GPU +12V SOC Voltage", "V", 12.1)]
hdr = d._HW_HDR.pack(b"HWiS", 1, 1, 0, 44, 264, len(sens), 44 + 264 * len(sens), 316, len(ents))
buf = hdr + b"".join(d._HW_SENSOR.pack(i, 0, b(n, 128), b(n, 128)) for i, n in enumerate(sens)) + \
      b"".join(d._HW_ENTRY.pack(t_, si, 0, b(n, 128), b(n, 128), b(u, 16), v_, v_, v_, v_) for t_, si, n, u, v_ in ents)
sn, en, _ = d.parse_hwinfo(buf); snap = d.entries_to_snapshot(sn, en)
assert ("Cpu", sens[0], "Load", "Utilización total de la CPU") in snap and ("Gpu", sens[1], "Load", "GPU Utilization") in snap; ok.append("HWiNFO")

# VSOC: sin falsa alarma por +12V de la GPU
stats = {("Cpu", "C", "Temperature", "CPU (Tctl/Tdie)"): dict(min=40, max=70, avg=60, n=9, last=60),
         ("Cpu", "C", "Voltage", "CPU VDDCR_SOC Voltaje (SVI3 TFN)"): dict(min=1.26, max=1.27, avg=1.27, n=9, last=1.27),
         ("Otro", "B", "Voltage", "CPU VCORE SoC"): dict(min=1.31, max=1.32, avg=1.32, n=9, last=1.32),
         ("Gpu", "G", "Voltage", "GPU +12V SOC Voltage"): dict(min=12.0, max=12.13, avg=12.1, n=9, last=12.1)}
t, _ = d.build_report(ram(6000), noev, {"duration": 600, "stress": False, "stats": stats}, ctx)
assert "VSOC por encima" not in t and "Telemetría del CPU: 1.260–1.270 V" in t; ok.append("VSOC")

# Informe real del usuario (LibreHardwareMonitor): hallazgo de carga CPU/GPU
txt = open("/mnt/user-data/uploads/informe_diagnostico_20261123_190548.txt", encoding="utf-8").read()
sec = txt.split("SENSORES (", 1)[1].split("PENDIENTE", 1)[0].splitlines()[1:]
HT = {"AMD Ryzen 5 9600X": "Cpu", "AMD Radeon RX 9070 XT": "GpuAmd", "AMD Radeon(TM) Graphics": "GpuAmd", "ITE IT8696E": "SuperIO"}
rx = re.compile(r"^(.*?) \| (\w+) \| (.*): mín ([\d.]+)\s+prom ([\d.]+)\s+máx ([\d.]+)")
st2 = {}
for line in sec:
    m = rx.match(line.strip())
    if m: st2[(HT[m.group(1)], m.group(1), m.group(2), m.group(3))] = dict(min=float(m.group(4)), avg=float(m.group(5)), max=float(m.group(6)), n=9, last=0)
t, _ = d.build_report(ram(6000), noev, {"duration": 538, "stress": False, "stats": st2}, dict(ctx, source="LibreHardwareMonitor"))
assert "CPU total: prom 77 %, máx 96 %. GPU (mayor lectura de uso): prom 88 %, máx 100 %" in t; ok.append("informe real LHM")

# Monitor: serie con hora real y CSV
class R:
    def snapshot(self): return {("Cpu", "C", "Load", "CPU Total"): 70.0, ("GpuAmd", "G", "Load", "GPU Core"): 90.0}
q = queue.Queue(); mon = d.Monitor(R(), q, 0, interval=0.02); mon.start(); time.sleep(0.4); mon.stop_event.set(); mon.join(3)
sm = mon.summary(); assert sm["series"] and "_wall" in sm["series"][0][1] and sm["series"][0][1]["gpu_load"] == 90.0
pth = d.write_series_csv(sm["series"]); assert "_wall" not in open(pth).readline(); import os; os.remove(pth); ok.append("serie")

# Test de RAM: limpio y con bit inyectado
r = subprocess.run([sys.executable, "-u", "-c", d.RAM_WORKER_CODE, "64", repr(time.time() + 3), "0", "0.0"], capture_output=True, text=True, timeout=60)
last = json.loads(r.stdout.strip().splitlines()[-1]); assert last["errors"] == 0 and last["passes"] >= 1
r = subprocess.run([sys.executable, "-u", "-c", d.RAM_WORKER_CODE, "64", repr(time.time() + 4), "0", "0.5"], capture_output=True, text=True, timeout=60)
assert json.loads(r.stdout.strip().splitlines()[-1])["errors"] == 1; ok.append("test de RAM")
print("OK:", ", ".join(ok)); print("TODO OK")
