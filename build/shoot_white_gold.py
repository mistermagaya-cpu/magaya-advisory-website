"""Full-page screenshots for the classic white and gold restyle."""
from __future__ import annotations

import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
ROOT = os.path.dirname(CODE)
MOCKUPS = os.path.join(ROOT, "Mockups")
OPTION2 = os.path.join(CODE, "Option 2")

SHOTS = [
    ("index.html", 1440, 900, False, "Magaya Advisory | White Gold Home Desktop | v1.png"),
    ("index.html", 390, 844, True, "Magaya Advisory | White Gold Home Mobile | v1.png"),
    ("events.html", 1440, 900, False, "Magaya Advisory | White Gold Events Desktop | v1.png"),
    ("events.html", 390, 844, True, "Magaya Advisory | White Gold Events Mobile | v1.png"),
    ("bruce/index.html", 1440, 900, False, "Magaya Advisory | Bruce Landing Desktop | v6.png"),
    ("bruce/index.html", 390, 844, True, "Magaya Advisory | Bruce Landing Mobile | v6.png"),
    ("kuda/index.html", 1440, 900, False, "Magaya Advisory | Kuda Landing v3 Desktop | v2.png"),
    ("kuda/index.html", 390, 844, True, "Magaya Advisory | Kuda Landing v3 Mobile | v2.png"),
    ("resources/index.html", 1440, 900, False, "Magaya Advisory | Resources Page Desktop | v3.png"),
    ("resources/index.html", 390, 844, True, "Magaya Advisory | Resources Page Mobile | v3.png"),
]


def reveal(page, height_step):
    height = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < height:
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(180)
        y += max(height_step // 2, 200)
    page.wait_for_timeout(800)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(400)


def main():
    os.makedirs(MOCKUPS, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        for rel, w, h, mobile, name in SHOTS:
            path = os.path.join(OPTION2, rel)
            ctx = browser.new_context(
                viewport={"width": w, "height": h},
                device_scale_factor=2 if mobile else 1,
                is_mobile=mobile,
                has_touch=mobile,
            )
            page = ctx.new_page()
            page.goto("file://" + path, wait_until="networkidle")
            page.wait_for_timeout(700)
            reveal(page, h)
            overflow = page.evaluate(
                "document.documentElement.scrollWidth - window.innerWidth"
            )
            if overflow > 2:
                print("OVERFLOW", rel, w, overflow)
            dest = os.path.join(MOCKUPS, name)
            page.screenshot(path=dest, full_page=True, type="png")
            print("wrote", dest, os.path.getsize(dest))
            ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
