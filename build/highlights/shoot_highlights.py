"""Render Kuda speaking highlight graphics at exact social sizes."""
from __future__ import annotations
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
MOCKUPS = "/workspace/Magaya Advisory/2 Website/Mockups"
EVENTS_IMG = "/workspace/Magaya Advisory/2 Website/Code/_build/static/assets/img/events"
HTML = os.path.join(HERE, "highlights.html")

SHOTS = [
    ("#opt-a", 1080, 1350, 1, os.path.join(MOCKUPS, "Magaya Advisory | Kuda Speaking Highlight Option A | v1.png")),
    ("#opt-b", 1080, 1080, 1, os.path.join(MOCKUPS, "Magaya Advisory | Kuda Speaking Highlight Option B | v1.png")),
    ("#opt-c", 1920, 1080, 1, os.path.join(MOCKUPS, "Magaya Advisory | Kuda Speaking Highlight Option C | v1.png")),
    # 2x events card (1600x900 artboard). Old typography card is kept beside this file.
    ("#opt-card", 1600, 900, 2, os.path.join(EVENTS_IMG, "kuda-eclipse-connections-2026-11-25-portrait.png")),
]


def main():
    os.makedirs(MOCKUPS, exist_ok=True)
    os.makedirs(EVENTS_IMG, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        for sel, w, h, dsf, dest in SHOTS:
            ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=dsf)
            page = ctx.new_page()
            page.goto("file://" + HTML, wait_until="networkidle")
            page.wait_for_timeout(300)
            page.locator(sel).scroll_into_view_if_needed()
            page.wait_for_timeout(200)
            page.locator(sel).screenshot(path=dest, type="png")
            print("wrote", dest, os.path.getsize(dest))
            ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
