import sys, glob
from playwright.sync_api import sync_playwright
hp = glob.glob("/home/claude/work/demo/sesiones/*bf6*/informe.html")[-1]
out = sys.argv[1]
cases = [("4K_200", 1920, 1080, 2), ("4K_150", 2560, 1440, 1.5), ("4K_100", 3840, 2160, 1)]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for name, w, h, dpr in cases:
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=dpr)
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + hp); pg.wait_for_timeout(500)
        box = pg.locator("#c1 svg").bounding_box()
        pg.mouse.move(box["x"] + box["width"] * 0.3, box["y"] + box["height"] * 0.5); pg.wait_for_timeout(200)
        pg.screenshot(path="%s/html_%s.png" % (out, name))
        sw = pg.evaluate("document.documentElement.scrollWidth")
        svgw = pg.evaluate("document.querySelector('#c1 svg').getBoundingClientRect().width")
        print("%s: %dx%d CSS px x%.1f = %dx%d reales | errores JS: %s | desborde horizontal: %s | ancho del gráfico: %.0f CSS px" % (
            name, w, h, dpr, w * dpr, h * dpr, errs, "sí" if sw > w else "no", svgw))
    b.close()
