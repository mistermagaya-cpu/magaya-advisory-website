"""Variants and renders for the 2 Dec 2026 17:24 request (local only, nothing published).

Builds throw away copies of Option 2 into /tmp/ma-variants, so Option 2 itself keeps the recommended state.
Mockups: Kuda name options 1 to 3, Bruce aligned, Bruce CSS only portrait crop (labelled, not Rowan),
pairing composites, and site menu states A and B.
"""
from __future__ import annotations
import os, sys, shutil
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CODE = os.path.dirname(HERE)
MOCK = os.path.join(os.path.dirname(CODE), "Mockups")
VAR = "/tmp/ma-variants"
THEME = "theme-2"

import build as b, personal as pm, publish_state as ps


def make(name, *, state="A", kname=1, portrait="studio", out=None):
    d = out or os.path.join(VAR, name)
    ps.STATE, pm.NAME_OPTION, pm.BRUCE_PORTRAIT = state, kname, portrait
    b.build_one(d, THEME)
    ps.STATE, pm.NAME_OPTION, pm.BRUCE_PORTRAIT = "A", 1, "studio"
    return d


def reveal(page, h):
    height = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < height:
        page.evaluate(f"window.scrollTo(0,{y})"); page.wait_for_timeout(150); y += max(h // 2, 200)
    page.wait_for_timeout(700); page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(400)


def shoot(browser, site, rel, kind, name_png, full=True, menu=False, clip_hero=False):
    w, h, mob = (1440, 900, False) if kind == "Desktop" else (390, 844, True)
    ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
    pg = ctx.new_page(); pg.goto("file://" + os.path.join(site, rel), wait_until="networkidle"); pg.wait_for_timeout(600)
    reveal(pg, h)
    ov = pg.evaluate("document.documentElement.scrollWidth-window.innerWidth")
    if ov > 2: print("OVERFLOW", rel, kind, ov)
    if menu and mob:
        pg.click(".nav-toggle"); pg.wait_for_timeout(500)
    dest = os.path.join(MOCK, name_png)
    if clip_hero:
        bb = pg.locator(".lp-hero").bounding_box()
        pad = 32 if not mob else 20
        pg.screenshot(path=dest, clip={"x": max(0, bb["x"] - pad), "y": bb["y"] - pad, "width": min(w, bb["width"] + 2 * pad), "height": bb["height"] + 2 * pad})
    else:
        pg.screenshot(path=dest, full_page=full)
    print("wrote", dest, os.path.getsize(dest)); ctx.close(); return dest


def label(path, text):
    im = Image.open(path).convert("RGB")
    bar = max(44, im.width // 24)
    out = Image.new("RGB", (im.width, im.height + bar), (255, 255, 255))
    out.paste(im, (0, bar))
    d = ImageDraw.Draw(out)
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(14, bar // 2 - 4))
    except Exception:
        f = ImageFont.load_default()
    d.rectangle([0, 0, im.width, bar], fill=(9, 48, 41))
    d.text((12, bar // 4), text, fill=(208, 239, 234), font=f)
    out.save(path)


def main(only="all"):
    os.makedirs(MOCK, exist_ok=True)
    main_site = os.path.join(os.path.dirname(HERE), "Option 2")
    v2 = make("kuda-name-2", kname=2)
    v3 = make("kuda-name-3", kname=3)
    vc = make("bruce-crop", portrait="crop")
    with sync_playwright() as p:
        br = p.chromium.launch(channel="chrome")
        for kind in ("Desktop", "Mobile"):
            shoot(br, main_site, "kuda/index.html", kind, f"Magaya Advisory | Kuda Landing Name Option 1 Recommended {kind} | v1.png")
            shoot(br, v2, "kuda/index.html", kind, f"Magaya Advisory | Kuda Landing Name Option 2 {kind} | v1.png")
            shoot(br, v3, "kuda/index.html", kind, f"Magaya Advisory | Kuda Landing Name Option 3 {kind} | v1.png")
            shoot(br, main_site, "bruce/index.html", kind, f"Magaya Advisory | Bruce Landing Aligned {kind} | v8.png")
            c = shoot(br, vc, "bruce/index.html", kind, f"Magaya Advisory | Bruce Landing Portrait CSS Crop {kind} | v1.png", clip_hero=True)
            label(c, "CSS only crop of the current navy v2 file. Not the Rowan image. For review only.")
        # menu states
        for kind in ("Desktop", "Mobile"):
            shoot(br, main_site, "index.html", kind, f"Magaya Advisory | Site Menu Publish State A {kind} | v1.png", full=False, menu=True)
        sb = make("state-b", state="B", out=os.path.join(CODE, "_staging", "Option 2 publish state B"))
        for kind in ("Desktop", "Mobile"):
            shoot(br, sb, "index.html", kind, f"Magaya Advisory | Site Menu Publish State B {kind} | v1.png", full=False, menu=True)
        shoot(br, sb, "resources/index.html", "Desktop", "Magaya Advisory | Resources Publish State B Desktop | v1.png", full=False)
        shoot(br, main_site, "resources/index.html", "Desktop", "Magaya Advisory | Resources Publish State A Desktop | v1.png", full=False)
        br.close()
    # pairing composites (hero screens of Kuda option 1 and Bruce aligned)
    for kind, mobile in (("Desktop", False), ("Mobile", True)):
        pair(kind)


def pair(kind):
    k = Image.open(os.path.join(MOCK, f"Magaya Advisory | Kuda Landing Name Option 1 Recommended {kind} | v1.png")).convert("RGB")
    b_ = Image.open(os.path.join(MOCK, f"Magaya Advisory | Bruce Landing Aligned {kind} | v8.png")).convert("RGB")
    h = 1000 if kind == "Desktop" else 2100
    k, b_ = k.crop((0, 0, k.width, h)), b_.crop((0, 0, b_.width, h))
    if kind == "Desktop":
        out = Image.new("RGB", (k.width, h * 2 + 8), (188, 167, 87)); out.paste(k, (0, 0)); out.paste(b_, (0, h + 8))
    else:
        out = Image.new("RGB", (k.width * 2 + 16, h), (188, 167, 87)); out.paste(k, (0, 0)); out.paste(b_, (k.width + 16, 0))
    dest = os.path.join(MOCK, f"Magaya Advisory | Kuda and Bruce Hero Pairing {kind} | v1.png")
    out.save(dest); print("wrote", dest, os.path.getsize(dest))


if __name__ == "__main__":
    main()
