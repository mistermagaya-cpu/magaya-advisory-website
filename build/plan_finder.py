"""Magaya Advisory | Plan Finder | v2 (local preview only, awaits KEEP, EDIT, HOLD or CUT).

Vanilla HTML, CSS and JavaScript port of the Plan Finder pricing table interaction.
No React, Tailwind or shadcn. Rendered only on:
  Finance and Accounting: accounting.html and finance.html (combined Option C layout from v6)
  IT Services: it.html and bruce/index.html, inside the rates section above the detailed tables

Figures are read from the approved sources and never invented:
  IT: rates.py (single source of truth, updated by MA Pricing Agent on 17 December 2026)
  Finance: Kuda rate card source 2026-12-14.md as rendered on the v6 combined pages
Visible copy uses no dashes.
"""
from __future__ import annotations

import json
import os
import re
import shutil
from html import escape as E

import rates as R

HERE = os.path.dirname(os.path.abspath(__file__))
V6 = os.path.join(HERE, "finance_v6")  # approved Option C pages from the v6 deploy, copied into _build so the build is self contained

# ---------------------------------------------------------------- data

def _row(table, name):
    for r in table[2] if isinstance(table, tuple) else table:
        if r[0] == name:
            return r
    raise KeyError(name)


def finance_data():
    plans = [
        {"id": "essentials", "name": "Finance Essentials", "sort": 210, "price": "From $210", "interval": "/month",
         "cta": "Assess Essentials", "pick": "Finance Essentials"},
        {"id": "compliance", "name": "Finance & Compliance", "sort": 305, "price": "From $305", "interval": "/month",
         "cta": "Assess Compliance", "pick": "Finance & Compliance"},
        {"id": "manager", "name": "Outsourced Finance Manager", "sort": 550, "price": "$550 to $890", "interval": "/month",
         "cta": "Assess Manager", "pick": "Outsourced Finance Manager"},
        {"id": "head", "name": "Outsourced Head of Finance", "sort": 950, "price": "$950 to $1,500+", "interval": "/month",
         "cta": "Assess Head of Finance", "pick": "Outsourced Head Of Finance"},
    ]
    T, F = True, False
    feats = [
        ("Core accounting", [
            ("records", "Accounting records and transaction recording", [T, T, T, T]),
            ("bankrec", "Bank reconciliations", [T, T, T, T]),
            ("payables", "Accounts payable and receivable monitoring", [T, T, T, T]),
        ]),
        ("Reporting and compliance", [
            ("mgmt", "Monthly management accounts", [F, T, T, T]),
            ("cashflow", "Cash flow reporting and monitoring", [F, T, T, T]),
            ("payroll", "Payroll administration support", [F, T, T, T]),
            ("vat", "VAT and statutory compliance coordination", [F, T, T, T]),
        ]),
        ("Strategic leadership", [
            ("forecast", "Cash flow forecasting and working capital management", [F, F, T, T]),
            ("controls", "Internal financial controls review", [F, F, T, T]),
            ("board", "Management and board reporting", [F, F, F, T]),
            ("oversight", "Oversight of the finance function", [F, F, F, T]),
        ]),
        ("Outside the monthly packages", [
            ("cleanup", "Historical clean up or multi entity audit", [F, F, F, F]),
        ]),
    ]
    return {"plans": plans, "features": feats, "ids": [p["id"] for p in plans]}


def _ret(name):
    return _row(R.RETAINERS, name)


def _web(name):
    return _row(R.WEBSITES, name)


def it_data():
    bc, gr, pr = _ret("Basic Care"), _ret("Growth / Sales Support"), _ret("Premium / Advisory")
    retainers = {
        "key": "retainers", "label": "Monthly retainers",
        "plans": [
            {"id": "basic", "name": bc[0], "sort": 30, "price": bc[1], "interval": "/month", "cta": "Assess Basic Care"},
            {"id": "growth", "name": gr[0], "sort": 60, "price": gr[1], "interval": "/month", "cta": "Assess Growth"},
            {"id": "premium", "name": pr[0], "sort": 150, "price": pr[1], "interval": "/month", "cta": "Assess Premium"},
        ],
        "features": [
            ("Routine care", [
                ("hosting", "Hosting management, security, updates and backups", [True, True, True]),
                ("monitor", "Monitoring and minor edits", [True, True, True]),
                ("h2", "Up to 2 hours of support a month", [True, True, True]),
            ]),
            ("Growth and sales support", [
                ("review", "Monthly performance review", [False, True, True]),
                ("optimise", "Lead, WhatsApp and payment optimisation", [False, True, True]),
                ("h46", "4 to 6 hours of support a month", [False, True, True]),
                ("priority", "Priority response", [False, True, True]),
            ]),
            ("Managed service and advisory", [
                ("managed", "Managed service and automation support", [False, False, True]),
                ("h812", "8 to 12 hours of support a month", [False, False, True]),
                ("quarterly", "Quarterly strategy with finance, accounting and legal", [False, False, True]),
                ("dedicated", "Dedicated contact", [False, False, True]),
            ]),
            ("Quoted separately", [
                ("heavy", "Running fiscalisation, bookkeeping or Data Protection Officer duties", [False, False, False]),
            ]),
        ],
    }
    st, gw, pw = _web("Starter / AI Website"), _web("Growth / Standard"), _web("Premium / Automation / E commerce")
    websites = {
        "key": "websites", "label": "Website packages",
        "plans": [
            {"id": "starter", "name": st[0], "sort": 150, "price": st[1], "interval": "once off", "cta": "Assess Starter"},
            {"id": "webgrowth", "name": gw[0], "sort": 350, "price": gw[1], "interval": "once off", "cta": "Assess Growth"},
            {"id": "webpremium", "name": pw[0], "sort": 650, "price": pw[1], "interval": "once off", "cta": "Assess Premium"},
        ],
        "features": [
            ("Launch and presence", [
                ("pages", "Website of 3 to 5 pages", [True, True, True]),
                ("whatsapp", "WhatsApp integration", [True, True, True]),
                ("momo", "Mobile money ready", [True, True, True]),
                ("support30", "30 days post launch support, up to 2 hours", [True, False, False]),
            ]),
            ("Growth and sales", [
                ("morepages", "Up to 8 to 10 pages plus blog", [False, True, True]),
                ("flows", "Advanced WhatsApp flows", [False, True, True]),
                ("payments", "Payments and basic inventory", [False, True, True]),
                ("seo", "SEO and analytics", [False, True, True]),
            ]),
            ("Automation and commerce", [
                ("automation", "Custom automation", [False, False, True]),
                ("crm", "CRM and API integrations", [False, False, True]),
                ("ecom", "Full e commerce", [False, False, True]),
                ("prio", "Priority support and extended optimisation", [False, False, True]),
            ]),
            ("Quoted per project", [
                ("custom", "Custom platform, mobile app or internal system", [False, False, False]),
            ]),
        ],
        "note": R.WEBSITES_NOTE,
    }
    return [retainers, websites]


# ---------------------------------------------------------------- markup

SLIDERS = ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#D0EFEA" stroke-width="2" '
           'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
           '<line x1="4" y1="6" x2="20" y2="6"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="18" x2="20" y2="18"/>'
           '<circle cx="9" cy="6" r="2" fill="#093029"/><circle cx="15" cy="12" r="2" fill="#093029"/>'
           '<circle cx="8" cy="18" r="2" fill="#093029"/></svg>')
CHECK = ('<svg class="pf-tick" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false">'
         '<path d="M3 8.5l3.2 3L13 4.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
DASHMARK = ('<svg class="pf-no" viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
            '<path d="M4.5 4.5l7 7"/><path d="M11.5 4.5l-7 7"/></svg>')

SUB_IDLE = "Indicative lowest tier covering your selections. All fees in USD, exclusive of VAT where applicable."


def _table(uid, plans, features, cta_html):
    n = len(plans)
    cols = '<col class="pf-col-req">' + '<col class="pf-col-plan">' * n
    head = ['<th scope="col" class="pf-th-req"><span class="pf-th-title">Select your requirements</span>'
            '<span class="pf-count" data-pf-count>0 selected</span></th>']
    for i, p in enumerate(plans):
        head.append(
            f'<th scope="col" class="pf-th-plan" data-pf-plan="{E(p["id"])}" data-pf-index="{i}">'
            f'<span class="pf-best" data-pf-best hidden>Best fit</span>'
            f'<span class="pf-plan-name">{E(p["name"])}</span>'
            f'<span class="pf-plan-price"><span class="pf-price">{E(p["price"])}</span> '
            f'<span class="pf-interval">{E(p["interval"])}</span></span></th>')
    bodies = []
    k = 0
    for gi, (group, rows) in enumerate(features):
        trs = [f'<tr class="pf-group"><td colspan="{n + 1}"><span class="pf-group-label">{E(group)}</span></td></tr>']
        for fid, label, avail in rows:
            cid = f"{uid}-{fid}"
            cells = [f'<th scope="row" class="pf-req"><label class="pf-label" for="{cid}">'
                     f'<input type="checkbox" class="pf-check" id="{cid}" data-pf-need="{E(fid)}" data-pf-row="{k}">'
                     f'<span class="pf-box" aria-hidden="true">{CHECK}</span>'
                     f'<span class="pf-req-text">{E(label)}</span></label></th>']
            for i, p in enumerate(plans):
                ok = bool(avail[i])
                cells.append(
                    f'<td class="pf-cell {"is-yes" if ok else "is-no"}" data-pf-plan="{E(p["id"])}" data-pf-need="{E(fid)}">'
                    f'<span class="pf-mark" data-need-confirm>{CHECK if ok else DASHMARK}</span>'
                    f'<span class="pf-vh">{"Included" if ok else "Not included"}</span></td>')
            trs.append(f'<tr class="pf-row" data-pf-feature="{E(fid)}">' + "".join(cells) + "</tr>")
            k += 1
        bodies.append("<tbody>" + "".join(trs) + "</tbody>")
    foot = ['<tr class="pf-foot"><th scope="row" class="pf-req pf-foot-label">Your next step</th>']
    for p in plans:
        foot.append(f'<td class="pf-cell pf-foot-cell" data-pf-plan="{E(p["id"])}">{cta_html(p)}</td>')
    return (f'<table class="pf-table pf-plans-{n}"><colgroup>{cols}</colgroup>'
            f'<thead><tr>{"".join(head)}</tr></thead>{"".join(bodies)}'
            f'<tbody class="pf-tfoot">{"".join(foot)}</tbody></table>')


def _panel(uid, plans, features, cta_html, key=None, hidden=False, note=None):
    data = {"plans": [{"id": p["id"], "name": p["name"], "sort": p["sort"], "price": p["price"], "interval": p["interval"]}
                      for p in plans],
            "features": {fid: {plans[i]["id"]: bool(a[i]) for i in range(len(plans))}
                         for _, rows in features for fid, _, a in rows}}
    attr = f' data-pf-panel="{key}"' if key else ""
    note_html = f'<p class="pf-note">{E(note)}</p>' if note else ""
    return (f'<div class="pf-panel"{attr}{" hidden" if hidden else ""}>'
            f'<div class="pf-scroll" data-pf-scroll tabindex="0" role="region" aria-label="Plan comparison, scroll sideways to see every plan">'
            f'<div class="pf-stage"><div class="pf-spotlight" data-plan-spotlight hidden aria-hidden="true"></div>'
            f'{_table(uid, plans, features, cta_html)}</div></div>'
            f'<p class="pf-swipe" aria-hidden="true">Scroll sideways to see every plan</p>{note_html}'
            f'<script type="application/json" data-pf-data>{json.dumps(data, ensure_ascii=False)}</script></div>')


def _shell(uid, kind, title, panels, toggle=""):
    return f"""<div class="pf pf-{kind}" data-plan-finder id="{uid}" data-pf-kind="{kind}">
  <div class="pf-head">
    <span class="pf-icon">{SLIDERS}</span>
    <div class="pf-head-text">
      <p class="pf-kicker">{E(title)}</p>
      <p class="pf-status" data-pf-status aria-live="polite">Select your requirements</p>
      <p class="pf-sub" data-pf-sub>{E(SUB_IDLE)}</p>
    </div>
    <button type="button" class="pf-clear" data-pf-clear disabled>Clear</button>
  </div>
  {toggle}
  {panels}
  <noscript><p class="pf-note">The interactive guide needs JavaScript. The full rate card below lists every package and fee.</p></noscript>
</div>"""


def finance_finder(uid="pf-finance"):
    d = finance_data()

    def cta(p):
        return (f'<a class="pf-cta" href="#pricing-assessment" data-pf-cta data-frc-pick="{E(p["pick"])}">'
                f'{E(p["cta"])}<span class="pf-vh"> for {E(p["name"])}</span></a>')
    panel = _panel(uid, d["plans"], d["features"], cta)
    return _shell(uid, "finance", "Indicative package guide", panel)


def it_finder(uid, base=""):
    sets = it_data()
    href = base + R.CTA_HREF

    def cta(p):
        return (f'<a class="pf-cta" href="{E(href)}" data-pf-cta data-pf-tier="{E(p["name"])}">'
                f'{E(p["cta"])}<span class="pf-vh"> for {E(p["name"])}</span></a>')
    toggle = (f'<div class="pf-toggle" role="group" aria-label="Choose the type of IT service">'
              + "".join(f'<button type="button" class="pf-toggle-btn" data-pf-toggle="{s["key"]}" '
                        f'aria-pressed="{"true" if i == 0 else "false"}">{E(s["label"])}</button>'
                        for i, s in enumerate(sets)) + "</div>")
    panels = "".join(_panel(f"{uid}-{s['key']}", s["plans"], s["features"], cta, key=s["key"],
                            hidden=(i != 0), note=s.get("note")) for i, s in enumerate(sets))
    return _shell(uid, "it", "Indicative package guide", panels, toggle)


# ---------------------------------------------------------------- page hooks

CSS_LINK = '<link rel="stylesheet" href="{base}assets/css/plan-finder.css">'
JS_TAG = '<script src="{base}assets/js/plan-finder.js" defer></script>'


def _assets(html, base):
    if "plan-finder.css" not in html:
        html = html.replace("</head>", CSS_LINK.format(base=base) + "\n" + JS_TAG.format(base=base) + "\n</head>", 1)
    return html


def add_it(html, base=""):
    if "data-plan-finder" in html:
        return html
    marker = '    <div class="rates-block">\n      <h3 class="rates-h3">1. Website packages</h3>'
    assert html.count(marker) == 1, "rates marker not found"
    block = ('    <div class="rates-block pf-block">\n      <h3 class="rates-h3">Find your indicative package</h3>\n'
             + it_finder("pf-it", base) + "\n    </div>\n")
    html = html.replace(marker, block + marker, 1)
    return _assets(html, base)


def add_finance(html):
    if "data-plan-finder" in html:
        return html
    marker = '<div class="frc-block frc-packages" id="c-packages">'
    assert html.count(marker) == 1, "finance packages marker not found"
    block = ('<div class="frc-block pf-block" id="plan-finder">\n'
             '<h3 class="frc-h3">FIND YOUR INDICATIVE PACKAGE</h3>\n'
             + finance_finder() + "\n</div>\n")
    html = html.replace(marker, block + marker, 1)
    return _assets(html, "")


def _theme_of(d):
    m = re.search(r'<body class="(theme-\d)', open(os.path.join(d, "index.html"), encoding="utf-8").read())
    return m.group(1)


def install_finance_option_c(d):
    """Bring the approved combined Option C Finance and Accounting pages from the v6 deploy
    stage into a freshly built option folder. The generator itself does not build them."""
    theme = _theme_of(d)
    for page in ("accounting.html", "finance.html"):
        s = open(os.path.join(V6, page), encoding="utf-8").read()
        s = re.sub(r'<body class="theme-\d', f'<body class="{theme}', s, count=1)
        open(os.path.join(d, page), "w", encoding="utf-8").write(s)
    for rel in ("assets/css/finance-rate-card.css", "assets/js/finance-rate-card.js", "pricing-assessment.php"):
        shutil.copy2(os.path.join(V6, rel), os.path.join(d, rel))
    if os.path.isdir(os.path.join(V6, "private")) and not os.path.isdir(os.path.join(d, "private")):
        shutil.copytree(os.path.join(V6, "private"), os.path.join(d, "private"))


def apply(d):
    """Called by build.py after each option folder is written."""
    install_finance_option_c(d)
    for rel in ("assets/css/plan-finder.css", "assets/js/plan-finder.js"):
        shutil.copy2(os.path.join(HERE, "static", rel), os.path.join(d, rel))
    for page, base in (("it.html", ""), (os.path.join("bruce", "index.html"), "../")):
        p = os.path.join(d, page)
        s = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write(add_it(s, base))
    for page in ("accounting.html", "finance.html"):
        p = os.path.join(d, page)
        s = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write(add_finance(s))
    # Contact page notes the IT tier chosen in the Plan Finder, when the visitor arrives from it.
    p = os.path.join(d, "contact.html")
    s = open(p, encoding="utf-8").read()
    if "plan-finder.js" not in s:
        s = s.replace("</body>", '<script src="assets/js/plan-finder.js" defer></script>\n</body>', 1)
        open(p, "w", encoding="utf-8").write(s)
