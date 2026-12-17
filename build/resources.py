"""Resources page for Magaya Advisory.

Add a new entry to resources.json, then run build.py. Required fields:
id, type, title, date (YYYY-MM-DD). Optional: host, series, venue, member,
summary, cover, cover_alt, event_id. downloads is a list of objects with
label, format and file. The file path is from the site root, for example
assets/resources/name.pdf. File sizes are read from those files at build time.

The page is written to resources/index.html so
https://magayaadvisory.co.zw/resources/ works. It is not in the main menu or sitemap, and it is noindex while under review. Paths in the HTML use the ../ prefix because the page
lives one folder below the site root.
"""
from __future__ import annotations

import json
import os
from datetime import datetime
from html import escape as E

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, "resources.json")
STATIC = os.path.join(HERE, "static")
BASE = "../"
TYPES_HINT = ("Presentation", "Guide", "Pack", "Notes")


def load_resources():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    items = []
    for item in data.get("resources", []):
        if not item.get("id") or not item.get("title") or not item.get("date"):
            print("skipping resource missing id, title or date:", item.get("id") or item.get("title"))
            continue
        ev = dict(item)
        ev["date_dt"] = datetime.strptime(ev["date"], "%Y-%m-%d")
        ev["downloads"] = list(ev.get("downloads") or [])
        items.append(ev)
    items.sort(key=lambda e: e["date_dt"], reverse=True)
    return items


def format_date(item):
    d = item["date_dt"]
    return f"{d.strftime('%A')} {d.day} {d.strftime('%B %Y')}"


def format_size(path):
    full = path if os.path.isabs(path) else os.path.join(STATIC, path)
    if not os.path.isfile(full):
        print("missing resource file:", path)
        return ""
    n = os.path.getsize(full)
    if n < 1024:
        return f"{n} B"
    if n < 1024 * 1024:
        kb = n / 1024
        return f"{kb:.0f} KB" if kb >= 10 else f"{kb:.1f} KB"
    return f"{n / (1024 * 1024):.1f} MB"


def href(path):
    path = path or ""
    if path.startswith(("http://", "https://", "mailto:", "tel:")):
        return path
    return BASE + path.lstrip("/")


def render_downloads(item):
    links = []
    for dl in item.get("downloads") or []:
        file_path = dl.get("file") or ""
        if not file_path:
            continue
        label = dl.get("label") or f"Download {dl.get('format') or 'file'}"
        size = format_size(file_path)
        size_html = f'<span class="resource-size">{E(size)}</span>' if size else ""
        filename = os.path.basename(file_path)
        links.append(
            f'<a class="btn {"btn-primary" if not links else "btn-outline"}" '
            f'href="{E(href(file_path))}" download="{E(filename)}">'
            f"{E(label)}{size_html}</a>"
        )
    if not links:
        return ""
    return '<div class="resource-downloads">' + "".join(links) + "</div>"


def render_resource(item):
    typ = E(item.get("type") or "Resource")
    title = E(item["title"])
    host = E(item.get("host") or "")
    series = E(item.get("series") or "")
    venue = E(item.get("venue") or "")
    member = E(item.get("member") or "")
    summary = E(item.get("summary") or "")
    cover = item.get("cover") or ""
    alt = E(item.get("cover_alt") or item["title"])
    date_label = E(format_date(item))

    if cover:
        media = (
            f'<figure class="resource-media">'
            f'<img src="{E(href(cover))}" alt="{alt}" width="1920" height="1080" loading="lazy">'
            f"</figure>"
        )
    else:
        media = (
            f'<figure class="resource-media pattern" aria-hidden="true">'
            f'<span class="resource-type">{typ}</span>'
            f"</figure>"
        )

    series_html = f'<p class="resource-series">{series}</p>' if series else ""
    host_html = f'<p class="resource-host">{host}</p>' if host else ""
    venue_html = f'<p class="resource-venue">{venue}</p>' if venue else ""
    member_html = f'<p class="resource-member">{member}</p>' if member else ""
    summary_html = f'<p class="resource-summary">{summary}</p>' if summary else ""

    return f"""<article class="resource-item" data-resource data-type="{typ}" data-date="{E(item['date'])}">
  {media}
  <div class="resource-body">
    <p class="resource-type">{typ}</p>
    <h3 class="resource-title">{title}</h3>
    <p class="resource-date">{date_label}</p>
    {host_html}{series_html}{venue_html}{member_html}{summary_html}
    {render_downloads(item)}
  </div>
</article>
"""


def hero(b):
    rows = [("01", "Presentations", None), ("02", "Offline and online copies", None)]
    return f"""<section class="hero-split page" aria-labelledby="page-title">
  <div class="hero-copy">
    <p class="breadcrumb"><a href="{BASE}index.html">Home</a> &rsaquo; Resources</p>
    <p class="eyebrow">Resources</p>
    <h1 class="display" id="page-title">Resources.</h1>
    <p class="lead">Presentations and materials from Magaya Advisory speaking engagements, available to read online or to download for use offline.</p>
    <div class="btn-row"><a class="btn btn-primary" href="#downloads">View downloads</a><a class="btn btn-outline" href="{BASE}contact.html#book">Book a consultation</a></div>
  </div>
  <div class="hero-panel pattern on-dark">
    <p class="eyebrow">What you will find</p>
    {b.index_list(rows, compact=True, links=False)}
    <p class="tagline">{b.POSITIONING_LINE}</p>
  </div>
</section>
"""


def listing():
    items = load_resources()
    cards = "".join(render_resource(item) for item in items)
    empty_hidden = " hidden" if items else ""
    return f"""<section class="section resources-page" aria-labelledby="resources-title">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="eyebrow">Library</p>
        <h2 class="h2" id="resources-title">Downloads</h2>
      </div>
      <p class="intro">Each item is listed under the title of the speaking engagement it accompanied. New materials will be added here as they are published.</p>
    </div>
    <div class="resources-items" id="downloads" data-count="{len(items)}">{cards}</div>
    <p class="resources-empty"{empty_hidden}>No resources are listed yet.</p>
  </div>
</section>
"""


def page_resources(theme):
    """Return the full HTML for the Resources page."""
    import build as b

    path = "resources/"
    title = "Resources | Magaya Advisory"
    desc = (
        "Presentations and materials from Magaya Advisory speaking engagements, "
        "available to read online or to download for use offline."
    )
    # Motion C (Pattern led) KEEP tags are injected by build.head / build.footer.
    head = b.head(title, desc, path, theme, base=BASE)
    extra_css = f'<link rel="stylesheet" href="{BASE}assets/css/resources.css">\n'
    head = head.replace(
        f'<link rel="stylesheet" href="{BASE}assets/css/styles.css">\n',
        f'<link rel="stylesheet" href="{BASE}assets/css/styles.css">\n' + extra_css,
        1,
    )
    import publish_state as ps
    if not ps.resources_public():
        # State "review" and "A": Resources stays under review (preview banner, noindex).
        head = head.replace(
            "<meta name=\"description\"",
            '<meta name="robots" content="noindex, nofollow">\n<meta name="description"',
            1,
        )
        head = head.replace('<body class="', '<body class="is-preview ', 1)
        head = head.replace(
            '<a class="skip-link" href="#main">Skip to content</a>\n',
            '<a class="skip-link" href="#main">Skip to content</a>\n'
            '<p class="preview-banner" role="status">Preview. This page is under review.</p>\n',
            1,
        )
    nav = b.nav("resources/" if ps.resources_public() else "", base=BASE)
    body = listing()
    cta = b.cta_band(
        "Looking for a speaker or want to discuss a matter? Speak to an adviser in confidence.",
        base=BASE,
    )
    return head + nav + hero(b) + b.BAND + body + b.BAND_GOLD + cta + b.footer(base=BASE)


def write_pages(option_dir, theme):
    dest = os.path.join(option_dir, "resources")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "index.html"), "w", encoding="utf-8") as f:
        f.write(page_resources(theme))
