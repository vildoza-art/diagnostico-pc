import importlib.machinery, importlib.util, time, os, tempfile, traceback, subprocess, sys
loader = importlib.machinery.SourceFileLoader("diag", "/home/claude/work/diagnostico_bios.pyw")
spec = importlib.util.spec_from_loader("diag", loader); d = importlib.util.module_from_spec(spec); loader.exec_module(d)
t = tempfile.mkdtemp(); d.APP_DIR = t; d.DATA_ROOT = t
root = d.build_ui(); root.geometry("1400x900+0+0")
root.report_callback_exception = lambda *a: (traceback.print_exception(*a), ERR.append(1))
ERR = []
deck = [w for w in root.winfo_children() if w.winfo_class() == "Canvas"][0]
def check(tag):
    names = set(root.tk.call("image", "names"))
    bad = 0
    for it in deck.find_all():
        if deck.type(it) == "image" and deck.itemcget(it, "state") != "hidden":
            im = deck.itemcget(it, "image")
            if im and im not in names: bad += 1
    print(tag, "broken images:", bad, "imgs", len(names)); return bad
def go():
    t0 = time.time()
    for wd in range(700, 1700, 20):
        root._deck_render(wd)
    root._deck_render(1400)
    root.after(400, step2)
def step2():
    root.update()
    b = check("after resize")
    c = next(c for c in root._deck_cards if c._base_text == d.BTN_GAME)
    c.configure(text=d.BTN_GAME_STOP)
    ps, pset, pd = root._prog
    ps("Midiendo el juego — 00:00", det=False, cancel=lambda: 0, detail="Jugá normalmente.")
    ws = list(range(1700, 800, -50))
    for i, wd in enumerate(ws):
        root.after(120 * i, lambda wd=wd: root.geometry("%dx900" % wd))
    root.after(120 * len(ws) + 400, step3)
def step3():
    root.update(); b = check("after resize w/ progress")
    ps, pset, pd = root._prog
    pd("ok", "Medición lista", "")
    for wd in range(800, 1700, 15):
        root._deck_render(wd)
    root._deck_render(1400)
    root.after(9000, step4)
def step4():
    for wd in range(800, 1700, 15):
        root._deck_render(wd)
    root._deck_render(1400)
    ps, pset, pd = root._prog
    ps("Revisando la PC — 00:01", det=False, cancel=lambda: 0, detail="x")
    root.update(); check("after done+trim+new task")
    btn = next(w for w in [root] if True)
    subprocess.run(["import","-window","root","/tmp/st.png"])
    print("errors", len(ERR)); root.destroy()
root.after(2500, go); root.mainloop()
