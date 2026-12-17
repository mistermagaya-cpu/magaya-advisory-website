"""IT rate card block for Magaya Advisory.

Source of truth (from 17 December 2026): this file. The IT Rate Card PDF is generated
from it by /workspace/Magaya Advisory/3 Working/IT Rate Card/gen_final.py, so the website
and the PDF always carry the same wording and figures. Do not paraphrase or add figures
without Bruce's approval. Client facing copy uses no dashes: ranges are written "$X to $Y".
Internal floors, hour caps and discount rules live in the IT Pricing Logic Reference and
must never be published here.
Not a standalone page: it is rendered only on /bruce/ and it.html.
"""
from __future__ import annotations

import re
from html import escape as E


def _nb(s: str) -> str:
    """Escape, and keep hyphenated words on one line (kept for safety; copy avoids hyphens)."""
    return re.sub(r"\b([A-Za-z]+-[A-Za-z]+)\b", r'<span class="nb">\1</span>', E(s))

KICKER = "RATE CARD | IT SERVICES"
TITLE = "Magaya Advisory, IT Arm"
INTRO = (
    "Websites, digital infrastructure and business systems for Zimbabwean SMEs, "
    "built to drive sales and keep running month after month. All fees are quoted in USD "
    "and are exclusive of VAT where VAT is applicable and chargeable by Magaya Advisory. "
    "VAT will be shown separately on the invoice where required."
)
NOTICE = (
    "This is an indicative pricing guide, not a formal quotation. Final fees are confirmed "
    "in writing following a scope assessment before work begins."
)

WEBSITES = (
    "1. Website packages",
    ["Package", "Setup (once off)", "What is included"],
    [
        ["Starter / AI Website", "From $150 to $350", "3 to 5 pages, WhatsApp integration, mobile money ready, 30 days post launch support, up to 2 hours. Fast launch for presence and early leads."],
        ["Growth / Standard", "From $350 to $650", "Up to 8 to 10 pages plus blog, advanced WhatsApp flows, payments and basic inventory, SEO, analytics."],
        ["Premium / Automation / E commerce", "From $650 to $1,500+", "Custom automation, CRM and API integrations, full e commerce, priority support, extended optimisation."],
        ["Custom platforms", "Quoted per project", "Multi feature platforms (payments, WhatsApp agents, quoting, mobile apps, internal systems). Fixed fee, paid in milestones."],
    ],
)
WEBSITES_NOTE = (
    "The package is set by scope, integrations, payment rails, inventory or e commerce needs, "
    "content readiness and compliance requirements, not by page count alone. Every website "
    "package includes two revision rounds; further revisions are billed at $95 per hour."
)

INFRA = (
    "2. Digital infrastructure",
    ["Item", "Fee", "Notes"],
    [
        ["Shared / managed hosting", "$5 to $25 / month", "SSL and backups included. Annual billing preferred."],
        ["VPS / custom hosting", "$20 to $80+ / month", "For heavier sites and custom platforms."],
        ["Domain and business email", "About $1 to $10 / user / month", ".co.zw domains typically $5 to $18 / year. Often bundled."],
        ["Third party software and tools", "At cost", "Billed to the client at cost (for example WhatsApp platforms, maps, cloud databases)."],
    ],
)
INFRA_NOTE = (
    "Hosting, domain, email and third party fees are billed separately from monthly "
    "retainers unless they are bundled in writing."
)

RETAINERS = (
    "3. Monthly retainers",
    ["Tier", "Monthly", "Includes"],
    [
        ["Basic Care", "From $30 to $50", "Hosting management, security and updates, backups, monitoring and minor edits, up to 2 hours a month."],
        ["Growth / Sales Support", "$60 to $120", "Everything in Basic Care, plus a monthly performance review, lead, WhatsApp and payment optimisation, 4 to 6 hours of support a month and priority response."],
        ["Premium / Advisory", "$150 to $250+", "Managed service and automation support, 8 to 12 hours a month, quarterly strategy aligned with Magaya Advisory finance, accounting and legal services, and a dedicated contact."],
    ],
)
RETAINERS_NOTE = (
    "One primary retainer applies to each client. Where general care and systems support are "
    "both needed, they are scoped as a single blended retainer so that no work is charged twice. "
    "Work beyond the included hours is agreed and quoted before it starts. Heavier ongoing work "
    "(for example running fiscalisation, bookkeeping, or acting as Data Protection Officer) is "
    "quoted separately or bundled with the Magaya Advisory accounting and legal arms."
)

SYSTEMS_TITLE = "4. Business systems setup packages"
SYSTEMS_INTRO = "Each package is a fixed once off setup fee, with an optional ongoing retainer for that service."
SYSTEMS_HEAD = ["Service", "Scope", "Setup fee (USD)", "Retainer (USD)", "Ongoing tier"]
SYSTEMS = [
    ["WhatsApp Commerce", "Business profile, catalogue, chat flows, automated replies, EcoCash/PayNow payment links.", "$350 to $600", "$60 to $100 /mo", "Growth / Sales Support"],
    ["Mobile money reconciliation", "Process maps, reconciliation workflow, fraud checks, staff training.", "$400 to $700", "$100 to $200 /mo", "Growth or Advisory"],
    ["ZIMRA fiscalisation readiness", "Readiness assessment, fiscal device, virtual fiscalisation and API configuration guidance. Statutory VAT and tax compliance is handled by our accounting arm.", "$250 to $450", "$60 to $100 /mo", "Growth or custom"],
    ["Cloud accounting setup", "Software configuration, integrations, reporting SOPs and training (QuickBooks, Sage, Odoo, Zoho). Chart of accounts review, data migration and records clean up are handled by our accounting arm.", "$500 to $900", "$150 to $300 /mo", "Premium / Advisory"],
    ["Cybersecurity and data protection", "Technical security policies, staff awareness, controls checklist (passwords, backups, MFA, access) and a technical Cyber and Data Protection Act roadmap. Data Protection Officer legal duties and POTRAZ licensing advice are provided with our legal arm.", "$600 to $1,200", "$150 to $350 /mo", "Premium / Advisory"],
    ["CRM and lead follow up", "Lightweight pipeline, quote and payment tracking, follow up templates.", "$300 to $550", "$75 to $150 /mo", "Growth or Advisory"],
    ["Digital marketing and content", "Content calendar, ad copy, landing page text, reporting templates.", "$200 to $400", "$100 to $250 /mo", "Growth or Advisory"],
    ["Staff training and SOPs", "Training modules and user guides for any of the above. Add on to any setup.", "$150 to $300 (add on)", "No retainer", "As needed"],
]
SYSTEMS_NOTE = (
    "The service specific retainer applies when that service is the focus of the engagement; "
    "the general retainer tiers in section 3 apply otherwise. A client never pays both for the "
    "same work."
)

SCOPE_TITLE = "5. Onboarding, migration and cross practice work"
SCOPE = [
    "Legacy data migration, historical records clean up and rebuilds of existing websites or systems are assessed and quoted separately from the setup packages and monthly retainers.",
    "ZIMRA fiscalisation: our IT arm configures fiscal devices, virtual fiscalisation and API connections; our accounting arm handles statutory VAT and tax compliance.",
    "Cloud accounting: our IT arm configures the software and integrations; our accounting arm reviews the chart of accounts and handles data migration and records clean up.",
    "Cybersecurity and data protection: our IT arm delivers the technical security controls and technical roadmap; Data Protection Officer legal duties and POTRAZ legal advice are scoped and priced by our legal arm.",
    "Where more than one Magaya Advisory arm is involved, you receive one combined quotation with no duplicated work.",
]

HOURLY_TITLE = "6. Consulting and advisory hourly rates"
HOURLY_INTRO = "For pure advisory work or custom projects not covered by the packages above."
HOURLY_HEAD = ["Rate", "USD per hour", "Typical use"]
HOURLY = [
    ["Standard", "$15 to $20", "General IT advisory, systems reviews, smaller ad hoc requests."],
    ["Premium", "$30 to $50", "Specialist work such as cybersecurity, data protection and combined IT, finance and legal advisory."],
]

TERMS_TITLE = "7. Payment terms"
TERMS = [
    "Setup: 40 to 50% deposit to start, balance on launch or milestone. Larger custom platforms are paid in staged milestones.",
    "Retainers: billed monthly in advance, with a 3 to 6 month minimum preferred. An annual prepayment incentive may be offered by written agreement.",
    "Retainers need 30 days written notice to cancel. Unused retainer hours do not roll over.",
    "Websites and custom builds: two revision rounds included, then $95 per hour. Custom builds typically take 6 to 8 weeks from deposit.",
    "Urgent or accelerated turnaround: a surcharge of 25 to 50% applies where agreed in advance.",
    "Late payment: 5% per month on overdue amounts. Hosting may be suspended while a service plan is unpaid.",
    "Payment by EcoCash, bank transfer and other local rails.",
]

CTA_TITLE = "Request a pricing assessment"
CTA_TEXT = (
    "Tell us about your business and the services you need. We will review your requirements "
    "and confirm an indicative scope and fee in writing before any work begins."
)
CTA_LABEL = "Request a pricing assessment"
CTA_HREF = "contact.html?practice=it#book"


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


def rates_section(wrap_class="wrap", base="") -> str:
    """Return the rates section. wrap_class matches the host page's content width.
    base is the relative path to the site root ("" on it.html, "../" on /bruce/)."""
    web = _table("rt-3", WEBSITES[1], WEBSITES[2], {1})
    infra = _table("rt-3", INFRA[1], INFRA[2], {1})
    ret = _table("rt-3", RETAINERS[1], RETAINERS[2], {1})
    sysx = _table("rt-5", SYSTEMS_HEAD, SYSTEMS, {2, 3})
    hourly = _table("rt-3 rt-hourly", HOURLY_HEAD, HOURLY, {1})
    scope = "".join(f"<li>{E(t)}</li>" for t in SCOPE)
    terms = "".join(f"<li>{E(t)}</li>" for t in TERMS)
    return f"""<section class="rates-section" id="rates" aria-labelledby="rates-title">
  <div class="{wrap_class} rates-wrap">
    <header class="rates-head">
      <p class="rates-kicker">{E(KICKER)}</p>
      <h2 class="rates-title" id="rates-title">{E(TITLE)}</h2>
      <p class="rates-intro">{E(INTRO)}</p>
      <p class="rates-note">{E(NOTICE)}</p>
    </header>
    <div class="rates-block">
      <h3 class="rates-h3">{E(WEBSITES[0])}</h3>
      {web}
      <p class="rates-note">{E(WEBSITES_NOTE)}</p>
    </div>
    <div class="rates-block">
      <h3 class="rates-h3">{E(INFRA[0])}</h3>
      {infra}
      <p class="rates-note">{E(INFRA_NOTE)}</p>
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
      <h3 class="rates-h3">{E(SCOPE_TITLE)}</h3>
      <ul class="rates-list">{scope}</ul>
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
    <div class="rates-block rates-cta">
      <h3 class="rates-h3">{E(CTA_TITLE)}</h3>
      <p class="rates-sub">{E(CTA_TEXT)}</p>
      <div class="btn-row"><a class="btn btn-primary" href="{E(base + CTA_HREF)}">{E(CTA_LABEL)}</a></div>
    </div>
  </div>
</section>
"""
