import runpy, os
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
fr = []
for s in range(300):                      # partida a 165 (tope), GPU ~85 %
    for i in range(165):
        fr.append((s + i / 165.0, 1000 / 165.0, None, 5.2, "Hardware: Independent Flip"))
for s in range(300, 1200):                # AFK en el menú a 60, GPU casi quieta
    for i in range(60):
        fr.append((s + i / 60.0, 1000 / 60.0, None, 5.2, "Hardware: Independent Flip"))
lab = m["classify_seconds"](fr)
play = sum(1 for k, v in lab.items() if v in ("juego", "tope") and k < 300)
menu = sum(1 for k, v in lab.items() if v == "carga" and k >= 300)
assert play >= 290 and menu >= 880, (play, menu)
# caso de siempre: menú sin tope a 1200 FPS pocos segundos -> sigue excluido
fr2 = [(s + i / 150.0, 1000 / 150.0, None, 6.4, "Hardware: Independent Flip") for s in range(300) for i in range(150)]
fr2 += [(s + i / 1200.0, 1000 / 1200.0, None, 0.5, "Hardware: Independent Flip") for s in range(300, 320) for i in range(1200)]
lab2 = m["classify_seconds"](fr2)
assert all(lab2[k] == "carga" for k in range(301, 319)), [lab2[k] for k in range(300, 320)]
print("ok")
