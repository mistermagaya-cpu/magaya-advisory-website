"""IT rate card block for Magaya Advisory.

Source of truth: /workspace/Magaya Advisory/3 Working/IT Rate Card/Magaya Advisory | IT Rate Card.pdf
(final card, built by gen_final.py in that folder). Wording and figures are copied
exactly, including the spaced hyphens in price ranges. Do not paraphrase or add
figures. Not a standalone page: it is rendered only on /bruce/ and it.html.
"""
from __future__ import annotations

import re
from html import escape as E


def _nb(s: str) -> str:
    """Escape, and keep hyphenated words such as E-commerce on one line."""
    return re.sub(r"\b([A-Za-z]+-[A-Za-z]+)\b", r'<span class="nb">\1</span>', E(s))

KICKER = "RATE CARD | IT SERVICES"
TITLE = "Magaya Advisory, IT Arm"
INTRO = (
    "Websites, digital infrastructure and business systems for Zimbabwean SMEs, "
    "built to drive sales and keep running month after month. All figures in USD, "
    "exclusive of VAT (15.5% where applicable). Final fees are confirmed in writing "
    "before work begins."
)

WEBSITES = (
    "1. Website packages",
    ["Package", "Setup (once-off)", "What is included"],
    [
        ["Starter / AI Website", "$150 - $350", "3-5 pages, WhatsApp integration, mobile money ready, 30-60 days support. Fast launch for presence and early leads."],
        ["Growth / Standard", "$350 - $650", "Up to 8-10 pages plus blog, advanced WhatsApp flows, payments and basic inventory, SEO, analytics."],
        ["Premium / Automation / E-commerce", "$650 - $1,500+", "Custom automation, CRM/API integrations, full e-commerce, priority support, extended optimisation."],
        ["Custom platforms", "Quoted per project", "Multi-feature platforms (payments, WhatsApp agents, quoting, mobile apps, internal systems). Fixed fee, paid in milestones."],
    ],
)

INFRA = (
    "2. Digital infrastructure",
    ["Item", "Fee", "Notes"],
    [
        ["Shared / managed hosting", "$5 - $25 / month", "SSL and backups included. Annual billing preferred."],
        ["VPS / custom hosting", "$20 - $80+ / month", "For heavier sites and custom platforms."],
        ["Domain and business email", "~$1 - $10 / user / month", ".co.zw domains typically $5 - $18 / year. Often bundled."],
        ["Third-party software and tools", "At cost", "Billed to the client at cost (for example WhatsApp platforms, maps, cloud databases)."],
    ],
)

RETAINERS = (
    "3. Monthly retainers",
    ["Tier", "Monthly", "Includes"],
    [
        ["Basic Care", "$25 - $50", "Hosting management, security and updates, backups, minor edits (about 2 hrs/month), monitoring."],
        ["Growth / Sales Support", "$50 - $120", "Everything in Basic, plus a monthly performance review, lead, WhatsApp and payment optimisation, 4-6 hrs support, priority response."],
        ["Premium / Advisory", "$120 - $250+", "Full managed service, automation support, quarterly strategy aligned with Magaya Advisory finance, accounting and legal services, dedicated contact."],
    ],
)
RETAINERS_NOTE = (
    "Heavier ongoing work (for example running fiscalisation, bookkeeping, or acting as "
    "Data Protection Officer) is quoted separately or bundled with the Magaya Advisory "
    "accounting and legal arms."
)

SYSTEMS_TITLE = "4. Business systems setup packages"
SYSTEMS_INTRO = "Each package is a fixed one-off setup fee, with an optional ongoing retainer for that service."
SYSTEMS_HEAD = ["Service", "Scope", "Setup fee (USD)", "Retainer (USD)", "Ongoing tier"]
SYSTEMS = [
    ["WhatsApp Commerce", "Business profile, catalogue, chat flows, automated replies, EcoCash/PayNow payment links.", "$350 - $600", "$50 - $100 /mo", "Growth / Sales Support"],
    ["Mobile money reconciliation", "Process maps, reconciliation workflow, fraud checks, staff training.", "$400 - $700", "$100 - $200 /mo", "Basic Care or Growth"],
    ["ZIMRA fiscalisation readiness", "Readiness assessment, compliance checklist, device vs virtual/API guidance. With the accounting arm.", "$250 - $450", "$50 - $100 /mo", "Advisory or custom"],
    ["Cloud accounting setup", "Chart of accounts, migration checklist, reporting SOPs, training (QuickBooks, Sage, Odoo, Zoho). With the accounting arm.", "$500 - $900", "$150 - $300 /mo", "Premium / Advisory"],
    ["Cybersecurity and data protection", "Policies, staff awareness, controls checklist (passwords, backups, MFA, access), Cyber and Data Protection Act roadmap incl. DPO and POTRAZ licence.", "$600 - $1,200", "$150 - $350 /mo", "Premium / Advisory"],
    ["CRM and lead follow-up", "Lightweight pipeline, quote and payment tracking, follow-up templates.", "$300 - $550", "$75 - $150 /mo", "Growth / Sales Support"],
    ["Digital marketing and content", "Content calendar, ad copy, landing page text, reporting templates.", "$200 - $400", "$100 - $250 /mo", "Growth or Advisory"],
    ["Staff training and SOPs", "Training modules and user guides for any of the above. Add-on to any setup.", "$150 - $300 (add-on)", "No retainer", "As needed"],
]
SYSTEMS_NOTE = (
    "The service-specific retainers apply when that service is the focus of the engagement; "
    "the general retainer tiers in section 3 apply otherwise (for example Cloud accounting at "
    "$150 - $300 and Cybersecurity at $150 - $350, against Premium / Advisory at $120 - $250+)."
)

HOURLY_TITLE = "5. Consulting and advisory hourly rates"
HOURLY_INTRO = "For pure advisory work or custom projects not covered by the packages above."
HOURLY_HEAD = ["Rate", "USD per hour", "Typical use"]
HOURLY = [
    ["Standard", "$15 - $20", "General IT advisory, systems reviews, smaller ad-hoc requests."],
    ["Premium", "$30 - $50", "Specialist work such as cybersecurity, data protection and combined IT, finance and legal advisory."],
]

TERMS_TITLE = "6. Payment terms"
TERMS = [
    "Setup: 40-50% deposit to start, balance on launch or milestone. Larger custom platforms are paid in staged milestones.",
    "Retainers: billed monthly in advance, 3-6 month minimum preferred. Annual prepay includes 1 month free.",
    "Retainers need 30 days written notice to cancel. Unused retainer hours do not roll over.",
    "Custom builds: typically 6-8 weeks from deposit. Two revision rounds included, then $95 per hour.",
    "Late payment: 5% per month on overdue amounts. Hosting may be suspended while a service plan is unpaid.",
    "Payment by EcoCash, bank transfer and other local rails.",
]


def _table(cls, head, rows, price_cols, name_col=0):
    """Semantic table. Below 900px the CSS turns every row into a labelled card."""
    th = "".join(f'<th scope="col">{E(h)}</th>' for h in head)
    body = []
    for row in rows:
        cells = []
        for i, val in enumerate(row):
            kind = "name" if i == name_col else ("price" if i in price_cols else "text")
            cells.append(f'<td class="rt-{kind}" data-label="{E(head[i])}">{_nb(val) if kind == "name" else E(val)}</td>')
        body.append("<tr>" + "".join(cells) + "</tr>")
    return (
        f'<table class="rates-table {cls}"><thead><tr>{th}</tr></thead>'
        f'<tbody>{"".join(body)}</tbody></table>'
    )


def rates_section(wrap_class="wrap") -> str:
    """Return the rates section. wrap_class matches the host page's content width."""
    web = _table("rt-3", WEBSITES[1], WEBSITES[2], {1})
    infra = _table("rt-3", INFRA[1], INFRA[2], {1})
    ret = _table("rt-3", RETAINERS[1], RETAINERS[2], {1})
    sysx = _table("rt-5", SYSTEMS_HEAD, SYSTEMS, {2, 3})
    hourly = _table("rt-3 rt-hourly", HOURLY_HEAD, HOURLY, {1})
    terms = "".join(f"<li>{E(t)}</li>" for t in TERMS)
    return f"""<section class="rates-section" id="rates" aria-labelledby="rates-title">
  <div class="{wrap_class} rates-wrap">
    <header class="rates-head">
      <p class="rates-kicker">{E(KICKER)}</p>
      <h2 class="rates-title" id="rates-title">{E(TITLE)}</h2>
      <p class="rates-intro">{E(INTRO)}</p>
    </header>
    <div class="rates-block">
      <h3 class="rates-h3">{E(WEBSITES[0])}</h3>
      {web}
    </div>
    <div class="rates-block">
      <h3 class="rates-h3">{E(INFRA[0])}</h3>
      {infra}
    </div>
    <div class="rates-block">
      <h3 class="rates-h3">{E(RETAINERS[0])}</h3>
      {ret}
      <p class="rates-note">{E(RETAINERS_NOTE)}</p>
    </div>
    <div class="rates-block">
      <h3 class="rates-h3">{E(SYSTEMS_TITLE)}</h3>
      <p class="rates-sub">{E(SYSTEMS_INTRO)}</p>
      {sysx}
      <p class="rates-note">{E(SYSTEMS_NOTE)}</p>
    </div>
    <div class="rates-block">
      <h3 class="rates-h3">{E(HOURLY_TITLE)}</h3>
      <p class="rates-sub">{E(HOURLY_INTRO)}</p>
      {hourly}
    </div>
    <div class="rates-block">
      <h3 class="rates-h3">{E(TERMS_TITLE)}</h3>
      <ul class="rates-list">{terms}</ul>
    </div>
  </div>
</section>
"""
