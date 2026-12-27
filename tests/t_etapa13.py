import importlib.machinery, importlib.util, os, tempfile, sys, time
os.environ.setdefault("DIAGPC_DATA_ROOT", tempfile.mkdtemp())
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
ok = True
def chk(c, m):
    global ok; print(("OK  " if c else "FALLA ") + m); ok &= bool(c)
st = d.HudState(95); t = 1000.0
row = [t, 17000, 31892, 0, 0, 0, 9000, {}]
L = st.levels({"cpu_max": 70, "gpu_load": 99, "cpu_temp": 66, "gpu_temp": 55}, row, 16304, [t, 0, 12.0], 0.0, t)
chk(all(v == 0 for v in L.values()), "todo verde con tus valores normales de BF6")
for i in range(3):
    L = st.levels({"cpu_max": 93, "gpu_load": 80, "cpu_temp": 70, "gpu_temp": 55}, row, 16304, [t, 0, 12.0], 0.0, t + i)
chk(L["CPU"] == 1, "CPU amarillo tras 3 s frenando a la GPU")
L = st.levels({"cpu_max": 50, "gpu_load": 99, "cpu_temp": 93, "gpu_temp": 91}, [t, 30500, 31892, 0, 0, 0, 16000, {}], 16304, [t, 0, -1], 0.0, t + 5)
chk(L["Temp"] == 2 and L["GPU"] == 0 and L["RAM"] == 2 and L["Red"] == 0 and L["CPU"] == 0, "temp/RAM rojo, un ping suelto no avisa")
L = st.levels({}, None, None, [t, 0, -1], 120.0, t + 6)
chk(L["Red"] == 2 and L["Tirones"] == 1 and L["CPU"] is None, "2 pérdidas = rojo; tirón avisada; sin sensores = gris")
chk(st.levels({}, None, None, None, 0.0, t + 20)["Tirones"] == 0, "el tirón se borra a los 5 s")
# política de aparición
p = d.HudPolicy(now=0)
g = dict.fromkeys(d.HUD_ITEMS, 0)
chk(not p.visible(g, 1) and not p.visible(g, 7), "si está todo bien no aparece, tampoco al empezar")
y = dict(g, Red=1)
chk(p.visible(y, 10) and p.visible(y, 14) and not p.visible(y, 16), "aparece 5 s cuando algo empeora")
chk(not p.visible(y, 71) and p.visible(y, 191), "si sigue mal, vuelve a avisar recién a los 3 minutos")
# lectura incremental del CSV
f = tempfile.mktemp(suffix=".csv")
hdr = "Application,ProcessID,MsBetweenPresents,MsCPUBusy\n"
open(f, "w").write(hdr + "".join("bf6.exe,1,6.0,3\n" for _ in range(40)) + "Discord.exe,2,500,1\n")
ft = d.FrameTail(f)
chk(ft.poll() == 0.0, "sin tirones: 0 (Discord no cuenta)")
open(f, "a").write("bf6.exe,1,135.0,3\nbf6.exe,1,6")
chk(ft.poll() == 135.0, "tirón de 135 ms detectada leyendo solo lo nuevo")
open(f, "a").write(".0,3\n")
chk(ft.poll() == 0.0 and ft.recent["bf6.exe"][-1] == 6.0, "línea a medio escribir se completa en la siguiente lectura")
# costo: 300 cuadros nuevos por segundo
open(f, "a").write("".join("bf6.exe,1,5.5,3\n" for _ in range(300)))
t0 = time.perf_counter(); ft.poll(); ms = (time.perf_counter() - t0) * 1000
chk(ms < 20, "leer 300 cuadros nuevos tarda %.2f ms" % ms)
# pantalla para el indicador
mon = (0, 0, 1920, 1080); tv = (1920, 0, 5760, 2160)
chk(d.pick_hud_monitor([mon, tv], tv, mon) == mon, "juego en la TV: indicador en el monitor")
chk(d.pick_hud_monitor([mon, tv], mon, mon) == tv, "juego en el monitor: indicador en la TV")
chk(d.pick_hud_monitor([mon], mon, mon) == mon and d.pick_hud_monitor([], None) is None, "una sola pantalla: encima del juego")
# segundos 'Composed' con la píldora visible no son segundo plano
fr = []
for k in range(40):
    mode = "Composed: Flip" if 10 <= k < 15 else "Hardware: Independent Flip"
    for i in range(165):
        fr.append((1000 + k + i / 165.0, 6.06, 4.0, 5.5, mode))
lab = d.classify_seconds(fr)
chk(sum(1 for v in lab.values() if v == "segundo_plano") >= 5, "sin datos de la píldora: se descartan como segundo plano")
lab = d.classify_seconds(fr, [[1009.5, 1015.2]])
chk(not any(v == "segundo_plano" for v in lab.values()), "con la píldora visible: cuentan como partida")
# 1.81.2: quién frena, con los tiempos de los cuadros; y solo el juego
h = d.HudState(95); sn = {"cpu_max": 75, "gpu_load": 75, "cpu_temp": 60, "gpu_temp": 60}
niv = lambda c, sn_=sn: h.levels(sn_, None, None, None, 0.0, 5000, c)
for _ in range(20): L = niv((160, 0.9))
chk(L["CPU"] == 0 and L["GPU"] == 0, "160 FPS parejos: verde")
niv((130, 0.6)); L = niv((128, 0.6)); chk(L["CPU"] == 1 and L["GPU"] == 0, "cae con la placa esperando: frena el procesador")
for _ in range(4): L = niv((160, 0.9))
chk(L["CPU"] == 0, "se recupera: verde")
niv((130, 0.97)); L = niv((128, 0.97)); chk(L["GPU"] == 1 and L["CPU"] == 0, "cae con la placa ocupada: frena la placa")
h = d.HudState(95)
for _ in range(70): L = niv((60, 0.3))
chk(L["CPU"] == 0 and L["GPU"] == 0, "juego con tope de 60 parejo: verde")
chk(niv(None, dict(sn, gpu_temp=91))["Temp"] == 2, "Temp también mira la placa de video")
f = tempfile.mktemp(suffix=".csv")
open(f, "w").write("Application,MsBetweenPresents,MsGPUBusy\n" + "bf6.exe,6.25,5.0\n" * 160 + "EACefSubProcess.exe,16,1\n" * 40 + "EACefSubProcess.exe,400,1\n")
ft = d.FrameTail(f); w = ft.poll()
chk(w == 0.0 and ft.game == "bf6.exe" and abs(ft.cuadros[0] - 160) < 1 and abs(ft.cuadros[1] - 0.8) < 0.01, "el tirón de otro programa no cuenta: %s %s %s" % (w, ft.game, ft.cuadros))
os.unlink(f)
# registro de visibilidad
print("TODO OK" if ok else "HAY FALLAS"); sys.exit(0 if ok else 1)
