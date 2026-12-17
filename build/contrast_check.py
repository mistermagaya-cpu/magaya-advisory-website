"""Contrast check for Magaya Advisory brand audit typography fixes.
Run: /workspace/pwenv/bin/python contrast_check.py
Reports WCAG 2.x contrast ratios for brand pairs and for computed text
styles on the built Option 2 home, insights, events, resources, kuda and bruce pages.
"""
from __future__ import annotations
import os, re, json
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
OPT2 = os.path.join(OUT, "Option 2")

BRAND = {
    "Emerald": "#093029",
    "Deep Emerald": "#062E27",
    "Pattern Emerald": "#10352E",
    "Mint": "#D0EFEA",
    "Gold Light": "#BCA757",
    "Gold": "#9F8A44",
    "Gold Dark": "#846F31",
    "White": "#FFFFFF",
    # Unapproved (Option B only), included for comparison
    "Body ink (unapproved)": "#2E4A44",
    "Tint (unapproved)": "#F4F8F7",
    "Rule (unapproved)": "#E3ECEA",
}

def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4))

def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def luminance(h):
    r, g, b = hex_to_rgb(h)
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)

def contrast(a, b):
    l1, l2 = luminance(a), luminance(b)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)

def parse_color(css):
    """Return #rrggbb or None for transparent/unparsed."""
    if not css:
        return None
    css = css.strip().lower()
    if css in ("transparent", "rgba(0, 0, 0, 0)"):
        return None
    m = re.match(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", css)
    if m:
        return "#{:02X}{:02X}{:02X}".format(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.match(r"#([0-9a-f]{3,8})$", css)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return "#" + h[:6].upper()
    return None

def effective_bg(page, el):
    return page.evaluate(
        """(el) => {
          let n = el;
          while (n && n !== document.documentElement) {
            const s = getComputedStyle(n);
            const c = s.backgroundColor;
            if (c && c !== 'transparent' && c !== 'rgba(0, 0, 0, 0)') return c;
            n = n.parentElement;
          }
          return getComputedStyle(document.body).backgroundColor;
        }""",
        el,
    )

def classify(ratio, size_px, weight):
    bold = int(weight or 400) >= 700
    large = size_px >= 24 or (size_px >= 18.66 and bold)
    if large:
        level = "AAA" if ratio >= 4.5 else ("AA" if ratio >= 3 else "FAIL")
        kind = "large"
    else:
        level = "AAA" if ratio >= 7 else ("AA" if ratio >= 4.5 else "FAIL")
        kind = "normal"
    return kind, level

def goldish(hexcol):
    if not hexcol:
        return False
    h = hexcol.upper()
    return h in {"#BCA757", "#9F8A44", "#846F31"}

def main():
    print("=== Brand pair ratios ===")
    pairs = [
        ("Mint", "Emerald"),
        ("Mint", "Deep Emerald"),
        ("Emerald", "Mint"),
        ("Emerald", "White"),
        ("Gold Light", "Emerald"),
        ("Gold", "Emerald"),
        ("Gold Dark", "Emerald"),
        ("Gold Light", "White"),
        ("Gold", "White"),
        ("Gold Dark", "White"),
        ("Gold Light", "Mint"),
        ("Gold", "Mint"),
        ("Gold Dark", "Mint"),
        ("Emerald", "Gold Light"),
        ("White", "Emerald"),
    ]
    for fg, bg in pairs:
        r = contrast(BRAND[fg], BRAND[bg])
        # report both normal and large thresholds
        normal = "AA" if r >= 4.5 else "FAIL"
        large = "AA" if r >= 3 else "FAIL"
        print(f"  {fg} on {bg}: {r:.2f}:1  normal {normal}  large {large}  ({BRAND[fg]} on {BRAND[bg]})")

    pages = [
        ("index.html", "Home"),
        ("about.html", "About"),
        ("services.html", "Services"),
        ("it.html", "IT"),
        ("finance.html", "Finance"),
        ("accounting.html", "Accounting"),
        ("legal.html", "Legal"),
        ("insights.html", "Insights"),
        ("events.html", "Events"),
        ("contact.html", "Contact"),
        ("privacy.html", "Privacy"),
        ("404.html", "404"),
        (os.path.join("resources", "index.html"), "Resources"),
        (os.path.join("resources", "decision-clarity", "index.html"), "Decision Clarity"),
        (os.path.join("kuda", "index.html"), "Kuda"),
        (os.path.join("bruce", "index.html"), "Bruce"),
    ]
    print("\n=== Computed text on Option 2 (palette A, insights option 1) ===")
    failures = []
    gold_small = []
    checked = 0
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        ctx = b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        page = ctx.new_page()
        for rel, label in pages:
            url = "file://" + os.path.join(OPT2, rel)
            page.goto(url)
            page.wait_for_timeout(200)
            items = page.evaluate(
                """() => {
                  const sel = 'h1,h2,h3,h4,p,a,span,li,label,button,small,.eyebrow,.meta,.num,.lead,.display';
                  const nodes = Array.from(document.querySelectorAll(sel));
                  const out = [];
                  for (const el of nodes) {
                    const s = getComputedStyle(el);
                    if (s.display === 'none' || s.visibility === 'hidden') continue;
                    const text = (el.innerText || '').trim();
                    if (!text) continue;
                    // only leaf-ish text: skip if all text comes from a child also in the set
                    out.push({
                      tag: el.tagName.toLowerCase(),
                      className: el.className && String(el.className) || '',
                      color: s.color,
                      fontSize: s.fontSize,
                      fontWeight: s.fontWeight,
                      text: text.slice(0, 80)
                    });
                  }
                  return out;
                }"""
            )
            # We need background per element; do a second pass in Python via locators would be slow.
            # Re-query with bg in the same evaluate.
            rows = page.evaluate(
                """() => {
                  const sel = 'h1,h2,h3,h4,p,a,span,li,label,button,.eyebrow,.meta,.index-list .num,.pillar .step,.field label';
                  const nodes = Array.from(document.querySelectorAll(sel));
                  function parse(css) {
                    if (!css || css === 'transparent' || css === 'rgba(0, 0, 0, 0)') return null;
                    return css;
                  }
                  function bg(el) {
                    let n = el;
                    while (n && n !== document.documentElement) {
                      const c = parse(getComputedStyle(n).backgroundColor);
                      if (c) return c;
                      n = n.parentElement;
                    }
                    return getComputedStyle(document.body).backgroundColor;
                  }
                  const out = [];
                  const seen = new Set();
                  for (const el of nodes) {
                    const s = getComputedStyle(el);
                    if (s.display === 'none' || s.visibility === 'hidden') continue;
                    const cs = getComputedStyle(el);
                    if (cs.display === 'none') continue;
                    // skip if not visible in layout (zero size and not a typography label)
                    const r = el.getBoundingClientRect();
                    if (r.width === 0 && r.height === 0) continue;
                    const text = (el.childNodes && Array.from(el.childNodes)
                      .filter(n => n.nodeType === 3)
                      .map(n => n.textContent.trim())
                      .join(' ')) || '';
                    const own = text.trim();
                    const color = s.color;
                    const key = color + '|' + s.fontSize + '|' + s.fontWeight + '|' + bg(el) + '|' + (el.className||'') + '|' + el.tagName;
                    if (seen.has(key)) continue;
                    seen.add(key);
                    out.push({
                      tag: el.tagName.toLowerCase(),
                      className: String(el.className || '').split(' ').slice(0, 4).join(' '),
                      color, bg: bg(el),
                      fontSize: s.fontSize,
                      fontWeight: s.fontWeight,
                      sample: (own || (el.innerText||'').trim()).slice(0, 70)
                    });
                  }
                  return out;
                }"""
            )
            print(f"\n-- {label} --")
            for row in rows:
                fg = parse_color(row["color"])
                bgc = parse_color(row["bg"])
                if not fg or not bgc:
                    continue
                if fg.upper() == bgc.upper():
                    continue
                size = float(row["fontSize"].replace("px", "") or 0)
                ratio = contrast(fg, bgc)
                kind, level = classify(ratio, size, row["fontWeight"])
                checked += 1
                flag = ""
                if goldish(fg) and kind == "normal":
                    flag = " GOLD_SMALL"
                    gold_small.append((label, row, fg, bgc, ratio, size))
                if level == "FAIL":
                    flag += " FAIL"
                    failures.append((label, row, fg, bgc, ratio, size, kind, level))
                if flag:
                    print(f"  {level} {ratio:.2f}:1 {fg} on {bgc}  {size:.1f}px w{row['fontWeight']} {kind}  .{row['className']} «{row['sample']}»{flag}")
            # also print a short summary of unique passing pairs? skip, keep output tight
        ctx.close()
        b.close()

    print(f"\n=== Summary ===")
    print(f"Unique typography samples checked: {checked}")
    print(f"Contrast failures: {len(failures)}")
    print(f"Remaining gold used as small/normal text: {len(gold_small)}")
    if failures:
        print("FAILURES:")
        for label, row, fg, bgc, ratio, size, kind, level in failures:
            print(f"  [{label}] {ratio:.2f}:1 {fg} on {bgc} {size:.1f}px .{row['className']} «{row['sample']}»")
    if gold_small:
        print("GOLD SMALL TEXT:")
        for label, row, fg, bgc, ratio, size in gold_small:
            print(f"  [{label}] {ratio:.2f}:1 {fg} on {bgc} {size:.1f}px .{row['className']} «{row['sample']}»")
    if not failures and not gold_small:
        print("No contrast failures and no remaining small gold text on the checked pages.")

if __name__ == "__main__":
    main()
