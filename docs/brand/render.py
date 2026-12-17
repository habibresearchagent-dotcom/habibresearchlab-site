"""Render the share images and logo previews with Playwright and the installed Chrome.
Run from the repository root:  python docs/brand/render.py
Needs network access for the two Google Fonts (Inter, Source Serif 4)."""
import pathlib, urllib.parse
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
TEMPLATE = (ROOT / "docs" / "brand" / "og-template.html").as_uri()
SHARE = [  # file, title, subtitle, accent, mark only (the words are the approved identity and the pages' own titles)
    ("og-image.png", "Habib Research Lab", "Software Development • Scientific Research • Digital Innovation", None, True),
    ("og-nutri-axis.png", "NutriAxis", "Neonatal Nutrition, Growth & Clinical Intelligence System", "#2EE59D", False),
    ("og-research-logger.png", "Habib Research Logger", "Multi-device NICU research data logger", "#4CD964", False),
]
FONTS_READY = "document.fonts.check(\"600 34px 'Source Serif 4'\") && document.fonts.check('500 30px Inter')"

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
    for name, title, sub, accent, mark_only in SHARE:
        qs = {"t": title, "s": sub}
        if accent:
            qs["a"] = accent
        if mark_only:
            qs["m"] = "mark"
        page.goto(TEMPLATE + "?" + urllib.parse.urlencode(qs))
        page.wait_for_function(FONTS_READY, timeout=30000)
        page.screenshot(path=str(ROOT / name))
        print("wrote", name)
    # logo previews: the SVG files drawn with the real webfont, at 2x
    for svg, bg in (("logo-lockup.svg", "#F3F6F5"), ("logo-lockup-dark.svg", "#15201D"), ("logo-mark.svg", "#F3F6F5")):
        markup = (ROOT / "brand" / svg).read_text(encoding="utf-8")
        html = ("<!doctype html><html><head><link rel='stylesheet' href='https://fonts.googleapis.com/css2?"
                "family=Source+Serif+4:opsz,wght@8..60,600&display=swap'></head>"
                f"<body style='margin:0;background:{bg};display:inline-block;padding:24px'>"
                f"<div id='l' style='height:80px;display:flex'>{markup.replace('<svg ', '<svg height=80 ', 1)}</div></body></html>")
        pg = browser.new_page(device_scale_factor=2)
        pg.set_content(html)
        if "<text" in markup:  # only a wordmark needs the webfont
            pg.wait_for_function("document.fonts.check(\"600 24px 'Source Serif 4'\")", timeout=30000)
        pg.wait_for_timeout(300)
        out = ROOT / "docs" / "brand" / svg.replace(".svg", ".png")
        pg.locator("body").screenshot(path=str(out))
        print("wrote", out.relative_to(ROOT))
        pg.close()
    # 512 px PNG of the mark, for the Organization logo in the home page's structured data
    pg = browser.new_page(viewport={"width": 512, "height": 512}, device_scale_factor=1)
    mark = (ROOT / "brand" / "logo-mark.svg").read_text(encoding="utf-8").replace("<svg ", "<svg width='512' height='512' ", 1)
    pg.set_content(f"<!doctype html><html><body style='margin:0'>{mark}</body></html>")
    pg.locator("svg").screenshot(path=str(ROOT / "brand" / "logo-mark-512.png"), omit_background=True)
    print("wrote brand/logo-mark-512.png")
    pg.close()
    browser.close()
