"""Check local href, src and srcset targets in the built Option 2 site."""
from __future__ import annotations
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse, unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(os.path.dirname(HERE), "Option 2")

ATTRS = {"href", "src", "action", "poster"}

class Collector(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.page = page
        self.refs = []
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if not v:
                continue
            if k in ATTRS or k.endswith("src"):
                self.refs.append((tag, k, v))
            if k == "srcset":
                for part in v.split(","):
                    url = part.strip().split(" ")[0]
                    if url:
                        self.refs.append((tag, "srcset", url))

def resolve(page, url):
    if url.startswith(("mailto:", "tel:", "javascript:", "data:", "#")):
        return ("skip", url)
    parsed = urlparse(url)
    if parsed.scheme in ("http", "https"):
        return ("external", url)
    path = unquote(parsed.path)
    if path.startswith("/"):
        # Site-root path such as /kuda/lead.php
        local = os.path.join(ROOT, path.lstrip("/"))
        return ("local", local)
    joined = urljoin("file://" + page, url)
    local = unquote(urlparse(joined).path)
    return ("local", local)

def main():
    html_files = []
    for dirpath, _, filenames in os.walk(ROOT):
        for name in filenames:
            if name.endswith(".html"):
                html_files.append(os.path.join(dirpath, name))
    missing = []
    external = set()
    checked = 0
    for page in sorted(html_files):
        html = open(page, encoding="utf-8").read()
        c = Collector(page)
        c.feed(html)
        for tag, attr, url in c.refs:
            kind, target = resolve(page, url)
            if kind == "skip":
                continue
            if kind == "external":
                external.add(target)
                continue
            checked += 1
            if not (os.path.isfile(target) or os.path.isdir(target)):
                rel_page = os.path.relpath(page, ROOT)
                missing.append((rel_page, attr, url, target))
    print(f"HTML pages: {len(html_files)}")
    print(f"Local targets checked: {checked}")
    print(f"External URLs (not fetched): {len(external)}")
    if missing:
        print(f"MISSING ({len(missing)}):")
        for row in missing:
            print(" ", row[0], row[1], row[2], "->", row[3])
        sys.exit(1)
    print("All local href/src targets exist.")
    # Useful extras
    for name in ("favicon.ico", "site.webmanifest", "assets/img/favicon-32.png",
                 "assets/img/apple-touch-icon.png", "assets/img/icon-192.png",
                 "assets/img/icon-512.png"):
        path = os.path.join(ROOT, name)
        print(("OK" if os.path.isfile(path) else "MISSING"), name)

if __name__ == "__main__":
    main()
