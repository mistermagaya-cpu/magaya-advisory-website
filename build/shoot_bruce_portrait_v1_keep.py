"""Local staging + mockups for KEEP'd Bruce Portrait v1. Does not rebuild Option 2 or overwrite older mockups."""
from __future__ import annotations
import os, sys
from playwright.sync_api import sync_playwright
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CODE = os.path.dirname(HERE)
MOCK = os.path.join(os.path.dirname(CODE), "Mockups")
OUT = os.path.join(CODE, "_staging", "Option 2 bruce portrait v1 KEEP")

import shoot_lockup as sl


def reveal(page, h):
    height = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < height:
        page.evaluate(f"window.scrollTo(0,{y})"); page.wait_for_timeout(150); y += max(h // 2, 200)
    page.wait_for_timeout(700); page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(400)


def main():
    assert not os.path.exists(os.path.join(MOCK, "Magaya Advisory | Bruce Landing Portrait v1 KEEP Desktop | v1.png"))
    site = sl.make("bruce-portrait-v1-keep", portrait="cutout", out=OUT)
    html = open(os.path.join(site, "bruce/index.html"), encoding="utf-8").read()
    assert 'class="lp-portrait cutout"' in html
    assert "bruce-nigel-magaya-portrait-navy-cutout.webp" in html
    assert "bruce-nigel-magaya-portrait-cutout.png" not in html  # old brick-wall
    assert "navy-cutout" in html
    print("staging html ok")

    os.makedirs(MOCK, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(channel="chrome")
        shots = {}
        for kind, w, h, mob in (("Desktop", 1440, 900, False), ("Mobile", 390, 844, True)):
            ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
            pg = ctx.new_page()
            pg.goto("file://" + os.path.join(site, "bruce/index.html"), wait_until="networkidle")
            pg.wait_for_timeout(600)
            reveal(pg, h)
            ov = pg.evaluate("document.documentElement.scrollWidth-window.innerWidth")
            print("OVERFLOW" if ov > 2 else "NO_OVERFLOW", "bruce", kind, ov)
            info = pg.evaluate("""() => {
              const card=document.querySelector('.lp-portrait');
              const img=card.querySelector('img');
              const cr=card.getBoundingClientRect(); const ir=img.getBoundingClientRect();
              const cs=getComputedStyle(img); const cc=getComputedStyle(card);
              return {
                cardClass: card.className,
                fit: cs.objectFit, pos: cs.objectPosition,
                padT: cc.paddingTop, padB: cc.paddingBottom,
                card: [Math.round(cr.width), Math.round(cr.height)],
                img: [Math.round(ir.width), Math.round(ir.height), Math.round(ir.left-cr.left), Math.round(ir.top-cr.top)],
                nat: [img.naturalWidth, img.naturalHeight],
                src: img.currentSrc || img.src
              };
            }""")
            print("FILL", kind, info)
            dest = os.path.join(MOCK, f"Magaya Advisory | Bruce Landing Portrait v1 KEEP {kind} | v1.png")
            pg.screenshot(path=dest, full_page=True, type="png")
            print("wrote", dest, os.path.getsize(dest))
            shots[kind] = dest
            ctx.close()
        br.close()

    # pairing composites: Kuda from same staging (same CSS), Bruce KEEP portrait
    for kind, h in (("Desktop", 1000), ("Mobile", 2100)):
        # shoot kuda hero top from staging too, into temp, then composite
        pass
    with sync_playwright() as p:
        br = p.chromium.launch(channel="chrome")
        kuda = {}
        for kind, w, h, mob in (("Desktop", 1440, 900, False), ("Mobile", 390, 844, True)):
            ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
            pg = ctx.new_page()
            pg.goto("file://" + os.path.join(site, "kuda/index.html"), wait_until="networkidle")
            pg.wait_for_timeout(600)
            reveal(pg, h)
            tmp = f"/tmp/kuda-staging-hero-{kind}.png"
            pg.screenshot(path=tmp, full_page=True, type="png")
            kuda[kind] = tmp
            ctx.close()
        br.close()

    for kind, crop_h in (("Desktop", 1000), ("Mobile", 2100)):
        k = Image.open(kuda[kind]).convert("RGB")
        b_ = Image.open(shots[kind]).convert("RGB")
        k, b_ = k.crop((0, 0, k.width, min(crop_h, k.height))), b_.crop((0, 0, b_.width, min(crop_h, b_.height)))
        if kind == "Desktop":
            out = Image.new("RGB", (k.width, crop_h * 2 + 8), (188, 167, 87))
            out.paste(k, (0, 0)); out.paste(b_, (0, crop_h + 8))
        else:
            # side by side, match heights
            out = Image.new("RGB", (k.width * 2 + 16, crop_h), (188, 167, 87))
            out.paste(k, (0, 0)); out.paste(b_, (k.width + 16, 0))
        dest = os.path.join(MOCK, f"Magaya Advisory | Kuda and Bruce Hero Pairing Portrait v1 KEEP {kind} | v1.png")
        assert not os.path.exists(dest)
        out.save(dest)
        print("wrote", dest, os.path.getsize(dest))


if __name__ == "__main__":
    main()
