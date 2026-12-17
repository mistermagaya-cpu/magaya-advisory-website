"""v7 renders of /bruce/ after the navy 4x5 portrait swap. Does not overwrite v6."""
from __future__ import annotations
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
MOCKUPS = os.path.join(os.path.dirname(CODE), "Mockups")
OPTION2 = os.path.join(CODE, "Option 2")
VIEWS = [("Desktop", 1440, 900, False), ("Mobile", 390, 844, True)]


def reveal(page, h):
    height = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < height:
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(180)
        y += max(h // 2, 200)
    page.wait_for_timeout(800)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(400)


def main():
    os.makedirs(MOCKUPS, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        for kind, w, h, mobile in VIEWS:
            ctx = browser.new_context(
                viewport={"width": w, "height": h},
                device_scale_factor=2 if mobile else 1,
                is_mobile=mobile,
                has_touch=mobile,
            )
            page = ctx.new_page()
            page.goto("file://" + os.path.join(OPTION2, "bruce/index.html"), wait_until="networkidle")
            page.wait_for_timeout(700)
            reveal(page, h)
            overflow = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            print("OVERFLOW" if overflow > 2 else "NO_OVERFLOW", kind, overflow)
            # card fill check
            info = page.evaluate("""() => {
              const card = document.querySelector('.lp-portrait');
              const img = card.querySelector('img');
              const cr = card.getBoundingClientRect();
              const ir = img.getBoundingClientRect();
              const cs = getComputedStyle(img);
              return {
                card: [Math.round(cr.width), Math.round(cr.height), (cr.width/cr.height).toFixed(4)],
                img: [Math.round(ir.width), Math.round(ir.height)],
                nat: [img.naturalWidth, img.naturalHeight],
                fit: cs.objectFit, pos: cs.objectPosition,
                dx: Math.round(ir.left-cr.left), dy: Math.round(ir.top-cr.top),
                dw: Math.round(cr.width-ir.width), dh: Math.round(cr.height-ir.height)
              };
            }""")
            print("FILL", kind, info)
            full = os.path.join(MOCKUPS, f"Magaya Advisory | Bruce Landing {kind} | v7.png")
            page.screenshot(path=full, full_page=True, type="png")
            print("wrote", full, os.path.getsize(full))
            crop = os.path.join(MOCKUPS, f"Magaya Advisory | Bruce Landing Portrait {kind} | v7.png")
            page.locator(".lp-visual").screenshot(path=crop, type="png")
            print("wrote", crop, os.path.getsize(crop))
            ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
