"""Build site favicon files from the KEEP Small Mark Option B assets.

Source (used exactly as supplied, no redraw or recolour):
  /workspace/Magaya Advisory/1 Brand/Design Assets/Small Mark/

Writes into _build/static/ so the next build.py run ships them:
  favicon.ico            copied from the supplied ICO (16, 32 and 48 px)
  assets/img/favicon-32.png
  assets/img/apple-touch-icon.png   (180 px)
  assets/img/icon-512.png
  assets/img/icon-192.png           resized from the 512 px PNG only
  site.webmanifest

Run: /workspace/pwenv/bin/python make_favicons.py
"""
from __future__ import annotations
import os, shutil, json
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(HERE))),
    "1 Brand", "Design Assets", "Small Mark",
)
# HERE is .../2 Website/Code/_build; three dirnames is Magaya Advisory
DEST = os.path.join(HERE, "static")
IMG = os.path.join(DEST, "assets", "img")

FILES = {
    "ico": "Magaya Advisory | Small Mark Letters Only Favicon KEEP | v1.ico",
    "32": "Magaya Advisory | Small Mark Letters Only 32px KEEP | v1.png",
    "180": "Magaya Advisory | Small Mark Letters Only 180px KEEP | v1.png",
    "512": "Magaya Advisory | Small Mark Letters Only 512px KEEP | v1.png",
}

def must(name):
    path = os.path.join(SRC, FILES[name])
    if not os.path.isfile(path):
        raise SystemExit(f"Missing Small Mark file: {path}")
    return path

def main():
    os.makedirs(IMG, exist_ok=True)
    ico_src = must("ico")
    p32 = must("32")
    p180 = must("180")
    p512 = must("512")

    shutil.copy2(ico_src, os.path.join(DEST, "favicon.ico"))
    shutil.copy2(p32, os.path.join(IMG, "favicon-32.png"))
    shutil.copy2(p180, os.path.join(IMG, "apple-touch-icon.png"))
    shutil.copy2(p512, os.path.join(IMG, "icon-512.png"))

    # 192 px is not supplied; scale the 512 px KEEP file with no colour change.
    im = Image.open(p512)
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGBA") if "A" in im.mode else im.convert("RGB")
    icon192 = im.resize((192, 192), Image.Resampling.LANCZOS)
    icon192.save(os.path.join(IMG, "icon-192.png"), format="PNG")

    manifest = {
        "name": "Magaya Advisory",
        "short_name": "Magaya Advisory",
        "start_url": "/",
        "display": "browser",
        "background_color": "#093029",
        "theme_color": "#093029",
        "icons": [
            {"src": "assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    with open(os.path.join(DEST, "site.webmanifest"), "w") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")

    # Confirm the copied ICO still has 16, 32 and 48 px entries.
    ico = Image.open(os.path.join(DEST, "favicon.ico"))
    sizes = sorted(ico.ico.sizes()) if hasattr(ico, "ico") else [ico.size]
    print("wrote favicon.ico with sizes", sizes)
    for rel in (
        "favicon.ico",
        "site.webmanifest",
        "assets/img/favicon-32.png",
        "assets/img/apple-touch-icon.png",
        "assets/img/icon-192.png",
        "assets/img/icon-512.png",
    ):
        path = os.path.join(DEST, rel)
        print(f"  {rel}  {os.path.getsize(path)} bytes")

if __name__ == "__main__":
    main()
