"""Publish state switches for the review pages. Local only, nothing here publishes anything.

STATE values
  "review"  /bruce/ /kuda/ /resources/ carry the preview banner and noindex, none is in the menu or sitemap
            (the state of the v3 deploy package).
  "A"       /bruce/ and /kuda/ are public: banner, is-preview and noindex removed, added to the menu,
            footer Firm list and sitemap. /resources/ is added to the sitemap only and keeps the preview
            banner and noindex.
  "B"       As A, and /resources/ is public too: banner and noindex removed, in the menu and the footer.

Set with the environment variable MA_PUBLISH_STATE (default "A", the safer reading of the 17:24 request).
"""
import os

STATE = os.environ.get("MA_PUBLISH_STATE", "A")


def personal_public() -> bool:
    return STATE in ("A", "B")


def resources_in_sitemap() -> bool:
    return STATE in ("A", "B")


def resources_public() -> bool:
    return STATE == "B"


def menu_extra(base: str):
    """Extra main menu items (href, label) placed between Events and Contact."""
    items = []
    if personal_public():
        items += [(base + "bruce/", "Bruce"), (base + "kuda/", "Kuda")]
    if resources_public():
        items += [(base + "resources/", "Resources")]
    return items


def footer_firm_extra(base: str):
    return menu_extra(base)


def sitemap_extra():
    urls = []
    if personal_public():
        urls += ["bruce/", "kuda/"]
    if resources_in_sitemap():
        urls += ["resources/"]
    if resources_public():
        urls += ["resources/decision-clarity/"]
    return urls
