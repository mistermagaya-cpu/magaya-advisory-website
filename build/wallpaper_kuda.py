"""Render Kuda Magaya lock-screen QR wallpapers at 1179x2556 (iPhone 14/15 Pro)."""
from __future__ import annotations

import os
import shutil
from playwright.sync_api import sync_playwright
import segno

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
ROOT = os.path.dirname(CODE)
MOCKUPS = os.path.join(ROOT, "Mockups")
LOGO = os.path.join(
    os.path.dirname(ROOT),
    "1 Brand",
    "Design Assets",
    "Logos",
    "Magaya Advisory | Logo Full Lockup Transparent KEEP | v2.png",
)
PATTERN = os.path.join(HERE, "static", "assets", "img", "pattern-bold.svg")
FONT = os.path.join(HERE, "static", "assets", "fonts", "montserrat-latin.woff2")
OUT_TMP = os.path.join(HERE, "_kuda_wallpaper")
QR_URL = "https://magayaadvisory.co.zw/kuda/?utm_source=qr"

# iPhone 14/15 Pro logical 393x852 @3x
W, H = 1179, 2556
# Keep the clock (top) and flashlight/camera (bottom) clear.
TOP_CLEAR = 1000
BOTTOM_CLEAR = 420


def file_url(path):
    return "file://" + os.path.abspath(path)


def write_qr():
    os.makedirs(OUT_TMP, exist_ok=True)
    qr = segno.make(QR_URL, error="h")
    svg_path = os.path.join(OUT_TMP, "qr.svg")
    # Standard dark-on-light polarity inside a mint card, for reliable scanning.
    qr.save(
        svg_path,
        xmldecl=True,
        svgclass=None,
        lineclass=None,
        dark="#062E27",
        light="#D0EFEA",
        border=4,
    )
    return svg_path


def wallpaper_html(variant, qr_svg):
    name_block = ""
    if variant == "name":
        name_block = '<p class="person">Kuda Magaya</p>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Kuda lock screen wallpaper</title>
<style>
@font-face{{
  font-family:"Montserrat";
  font-style:normal;
  font-weight:400 700;
  src:url("{file_url(FONT)}") format("woff2");
}}
html,body{{margin:0;padding:0;background:#093029;}}
.sheet{{
  width:{W}px;height:{H}px;position:relative;overflow:hidden;
  background-color:#093029;
  background-image:url("{file_url(PATTERN)}");
  background-repeat:repeat;
  background-size:96px 96px;
  font-family:"Montserrat",sans-serif;
  color:#D0EFEA;
}}
/* Reserved zones: no logo, name, QR or caption in these areas. */
.content{{
  position:absolute;
  left:0;right:0;
  top:{TOP_CLEAR}px;
  bottom:{BOTTOM_CLEAR}px;
  display:flex;
  flex-direction:column;
  align-items:center;
  justify-content:flex-start;
  padding:0 80px;
}}
.logo{{
  width:820px;height:auto;display:block;margin:0 auto 36px;
}}
.rule{{
  width:120px;height:4px;background:#BCA757;margin:0 auto 36px;border:0;
}}
.person{{
  margin:0 0 40px;
  font-weight:700;font-size:54px;line-height:1.1;letter-spacing:-0.02em;
  color:#D0EFEA;text-align:center;
}}
.qr-card{{
  width:620px;height:620px;background:#D0EFEA;
  display:flex;align-items:center;justify-content:center;
  padding:0;
}}
.qr-card img{{width:620px;height:620px;display:block;}}
.caption{{
  margin:28px 0 0;
  font-weight:600;font-size:28px;line-height:1.3;
  letter-spacing:0.18em;text-transform:uppercase;
  color:#BCA757;text-align:center;
}}
</style>
</head>
<body>
  <div class="sheet">
    <div class="content">
      <img class="logo" src="{file_url(LOGO)}" width="1084" height="411" alt="">
      <div class="rule"></div>
      {name_block}
      <div class="qr-card"><img src="{file_url(qr_svg)}" width="620" height="620" alt=""></div>
      <p class="caption">Scan to connect</p>
    </div>
  </div>
</body>
</html>
"""


def render():
    if not os.path.isfile(LOGO):
        raise SystemExit("Locked mint lockup not found: " + LOGO)
    qr_svg = write_qr()
    os.makedirs(MOCKUPS, exist_ok=True)
    files = {
        "plain": os.path.join(MOCKUPS, "Magaya Advisory | Kuda Lock Screen Wallpaper | v1.png"),
        "name": os.path.join(MOCKUPS, "Magaya Advisory | Kuda Lock Screen Wallpaper Name | v1.png"),
    }
    html_paths = {}
    for variant in ("plain", "name"):
        html_paths[variant] = os.path.join(OUT_TMP, f"wallpaper-{variant}.html")
        with open(html_paths[variant], "w", encoding="utf-8") as f:
            f.write(wallpaper_html(variant, qr_svg))

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        ctx = browser.new_context(
            viewport={"width": W, "height": H},
            device_scale_factor=1,
        )
        page = ctx.new_page()
        for variant, dest in files.items():
            page.goto(file_url(html_paths[variant]), wait_until="networkidle")
            page.wait_for_timeout(400)
            page.locator(".sheet").screenshot(path=dest, type="png")
            print("wrote", dest, os.path.getsize(dest))
        ctx.close()
        browser.close()
    # Keep the QR SVG beside the wallpapers for phone test scans if needed.
    qr_keep = os.path.join(MOCKUPS, "Magaya Advisory | Kuda QR Code | v1.svg")
    shutil.copy(qr_svg, qr_keep)
    print("wrote", qr_keep)


if __name__ == "__main__":
    render()
