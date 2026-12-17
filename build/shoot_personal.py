"""Full-page screenshots of the personal landing pages."""
from __future__ import annotations

import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
ROOT = os.path.dirname(CODE)
MOCKUPS = os.path.join(ROOT, "Mockups")
OPTION2 = os.path.join(CODE, "Option 2")

SHOTS = [
    ("kuda/index.html", 390, 844, True, "Magaya Advisory | Kuda Landing v3 Mobile | v1.png"),
    ("kuda/index.html", 1440, 900, False, "Magaya Advisory | Kuda Landing v3 Desktop | v1.png"),
    ("bruce/index.html", 390, 844, True, "Magaya Advisory | Bruce Landing Mobile | v5.png"),
    ("bruce/index.html", 1440, 900, False, "Magaya Advisory | Bruce Landing Desktop | v5.png"),
]


def main(only=None):
    os.makedirs(MOCKUPS, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        for rel, w, h, mobile, name in SHOTS:
            if only and only not in rel:
                continue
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
            # Motion C reveals content on scroll: walk the page so every block is shown, then return to top.
            height = page.evaluate("document.documentElement.scrollHeight")
            y = 0
            while y < height:
                page.evaluate(f"window.scrollTo(0, {y})")
                page.wait_for_timeout(180)
                y += h // 2
            page.wait_for_timeout(1200)
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(600)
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
    import sys
    main(only=sys.argv[1] if len(sys.argv) > 1 else None)
