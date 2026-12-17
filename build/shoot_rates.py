"""Renders for the IT rate card block: /bruce/ and it.html, full page plus rates crop."""
from __future__ import annotations
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
MOCKUPS = os.path.join(os.path.dirname(CODE), "Mockups")
OPTION2 = os.path.join(CODE, "Option 2")
PAGES = [("bruce/index.html", "Bruce Landing Rates"), ("it.html", "IT Advisory Rates")]
VIEWS = [("Desktop", 1440, 900, False), ("Mobile", 390, 844, True)]


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        for rel, label in PAGES:
            for kind, w, h, mobile in VIEWS:
                ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if mobile else 1,
                                    is_mobile=mobile, has_touch=mobile)
                pg = ctx.new_page()
                pg.goto("file://" + os.path.join(OPTION2, rel), wait_until="networkidle")
                pg.wait_for_timeout(600)
                height = pg.evaluate("document.documentElement.scrollHeight")
                y = 0
                while y < height:
                    pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(150); y += h // 2
                pg.wait_for_timeout(900); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(400)
                ov = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                if ov > 2: print("OVERFLOW", rel, kind, ov)
                # any rates cell clipped horizontally?
                clip = pg.evaluate("""() => [...document.querySelectorAll('#rates td, #rates th')].filter(e => {const r=e.getBoundingClientRect(); return r.right>window.innerWidth+1 || e.scrollWidth>e.clientWidth+1}).length""")
                if clip: print("CLIPPED CELLS", rel, kind, clip)
                full = os.path.join(MOCKUPS, f"Magaya Advisory | {label} {kind} | v1.png")
                pg.screenshot(path=full, full_page=True, type="png")
                pg.evaluate("""document.querySelectorAll('*').forEach(e=>{const p=getComputedStyle(e).position; if(p==='sticky'||p==='fixed') e.style.position='static'})""")
                crop = os.path.join(MOCKUPS, f"Magaya Advisory | {label} {kind} Crop | v1.png")
                pg.locator("#rates").screenshot(path=crop, type="png")
                print("wrote", full, os.path.getsize(full)); print("wrote", crop, os.path.getsize(crop))
                ctx.close()
        b.close()

if __name__ == "__main__":
    main()
