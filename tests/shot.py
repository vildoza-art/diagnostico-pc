import sys, glob
from playwright.sync_api import sync_playwright
hp = glob.glob("/home/claude/work/demo/sesiones/*bf6*/informe.html")[-1]
out = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for name, scheme, w in (("claro", "light", 1200), ("oscuro", "dark", 1200), ("celular", "light", 390)):
        pg = b.new_page(viewport={"width": w, "height": 900}, color_scheme=scheme)
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + hp); pg.wait_for_timeout(500)
        if name == "claro":
            box = pg.locator("#c1 svg").bounding_box()
            pg.mouse.move(box["x"] + box["width"] * 0.226, box["y"] + box["height"] * 0.5); pg.wait_for_timeout(200)
        pg.screenshot(path="%s/%s.png" % (out, name), full_page=(name != "claro"))
        sw = pg.evaluate("document.documentElement.scrollWidth"); print(name, "errores JS:", errs, "| ancho de página:", sw, "/", w)
    b.close()
