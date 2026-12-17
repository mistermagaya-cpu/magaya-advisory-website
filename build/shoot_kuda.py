"""Full-page mobile screenshots of the Kuda landing page options, 390px wide."""
from __future__ import annotations

import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
ROOT = os.path.dirname(CODE)
MOCKUPS = os.path.join(ROOT, "Mockups")
OPTION2 = os.path.join(CODE, "Option 2")

SHOTS = [
    ("kuda/index.html", "Magaya Advisory | Kuda Landing Option A Mobile | v2.png"),
    ("kuda-b/index.html", "Magaya Advisory | Kuda Landing Option B Mobile | v2.png"),
]


def main():
    os.makedirs(MOCKUPS, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        for rel, name in SHOTS:
            path = os.path.join(OPTION2, rel)
            ctx = browser.new_context(
                viewport={"width": 390, "height": 844},
                device_scale_factor=2,
                is_mobile=True,
                has_touch=True,
            )
            page = ctx.new_page()
            page.goto("file://" + path, wait_until="networkidle")
            page.wait_for_timeout(600)
            overflow = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            if overflow > 0:
                print("OVERFLOW", rel, overflow)
            dest = os.path.join(MOCKUPS, name)
            page.screenshot(path=dest, full_page=True, type="png")
            print("wrote", dest, os.path.getsize(dest))
            ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
