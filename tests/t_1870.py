# 1.87.0: preparación de sombreadores, menús con tope, avisos menos seguidos, consejo en el tope
import sys, importlib.util, importlib.machinery
ld = importlib.machinery.SourceFileLoader("d", "diagnostico_bios.pyw")
d = importlib.util.module_from_spec(importlib.util.spec_from_loader("d", ld))
ld.exec_module(d)
# preparación: procesador a pleno y placa parada 15 s o más
W = 1000.0
ser = [(i, {"_wall": W + i, "cpu_total": 93, "gpu_load": 8}) for i in range(100)] + \
      [(i, {"_wall": W + i, "cpu_total": 35, "gpu_load": 95}) for i in range(100, 400)]
assert d.prep_secs(ser) == set(range(1000, 1100))
assert d.prep_secs([(i, {"_wall": W + i, "cpu_total": 93, "gpu_load": 8}) for i in range(10)]) == set()
fr, t = [], W
while t < W + 400:
    fr.append((t, 1000.0 / 144, 3.0, 6.0))
    t += 1.0 / 144
fp = d.analyze_fps(fr, ser, 165, "x.exe")
assert fp["prep_secs"] >= 99 and "preparando los gráficos" in d.out_summary(fp), (fp["out_secs"], fp["prep_secs"])
# en vivo: preparando no avisa ni con un tirón
st = d.HudState(95)
for i in range(30):
    L = st.levels({"cpu_total": 93, "cpu_max": 99, "gpu_load": 8}, now=W + i, spike_ms=300.0 if i == 20 else 0.0,
                  cuadros=(143, 0.1))
assert st.quieto > W + 29 and not L["Tirones"]
# menú clavado en 60: sin aviso de tirón ni de procesador; al volver a la partida, avisa
st = d.HudState(95)
for i in range(20):
    L = st.levels({"cpu_total": 10, "gpu_load": 20}, now=W + i, spike_ms=233.0 if i == 10 else 0.0,
                  cuadros=(46 if i == 10 else 60, 0.2))
    assert st.menu == (i >= 2) and (i < 3 or not (L["Tirones"] or L["CPU"])), (i, L)
L = st.levels({"cpu_total": 30, "gpu_load": 80}, now=W + 21, spike_ms=60.0, cuadros=(160, 0.8))
assert not st.menu and L["Tirones"] == 1
# un juego a 60 con la placa trabajando no es menú
st = d.HudState(95)
for i in range(10):
    L = st.levels({"cpu_total": 30, "gpu_load": 90}, now=W + i, spike_ms=80.0 if i == 8 else 0.0, cuadros=(60, 0.9))
assert not st.menu
# el mismo aviso leve: recién a los 3 minutos
po = d.HudPolicy()
veces = [i for i in range(400) if po.visible({"Tirones": 1 if i % 20 == 0 else 0}, W + i, 60.0) and po.ult == W + i]
assert veces == [0, 180, 360], veces
print("OK")
