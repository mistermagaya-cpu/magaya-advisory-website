"""Magaya Advisory | Website Generator | v1
Builds three deployable folders (Option 1, 2, 3) from one codebase.
The only difference between options is the theme class on <body>.
Run with: /workspace/pwenv/bin/python build.py
"""
import os, shutil, html
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
SITE = "https://magayaadvisory.co.zw/"
SUBSTACK = "https://magayaadvisory.substack.com/"

# Brand audit fix switches (26 November 2026). Defaults are palette A and insights option 1.
# Palette: "A" = brand card colours only. "B" = keep white, tint, rule and body ink for approval.
# Insights: 1 = Read our writing on Substack; 2 = First insights coming soon;
#           3 = First insights coming soon, with a Substack subscribe form.
# Switch without a rebuild by changing the body class: add palette-b, or set
# insights-opt-1, insights-opt-2 or insights-opt-3. Or change these flags and rebuild.
PALETTE = "A"
INSIGHTS_OPTION = 1

def theme_body_class(theme, *extra):
    classes = [theme, f"insights-opt-{INSIGHTS_OPTION}"]
    if PALETTE == "B":
        classes.append("palette-b")
    classes.extend(c for c in extra if c)
    return " ".join(classes)

# Brand Card v4 KEEP positioning line. Use word for word on the website.
POSITIONING_LINE = "One adviser for the decisions that grow your business."

def icon_links(base=""):
    return (
        f'<link rel="icon" href="{base}favicon.ico" sizes="any">\n'
        f'<link rel="icon" type="image/png" sizes="32x32" href="{base}assets/img/favicon-32.png">\n'
        f'<link rel="icon" type="image/png" sizes="192x192" href="{base}assets/img/icon-192.png">\n'
        f'<link rel="icon" type="image/png" sizes="512x512" href="{base}assets/img/icon-512.png">\n'
        f'<link rel="apple-touch-icon" sizes="180x180" href="{base}assets/img/apple-touch-icon.png">\n'
        f'<link rel="manifest" href="{base}site.webmanifest">\n'
    )

# ---- Placeholder contact details: search REPLACE in the HTML before going live ----
EMAIL = "admin@magayaadvisory.co.zw"
ADDRESS = "Westgate, Harare"
LINKEDIN = "https://www.linkedin.com/company/magayaadvisory"
CONTACTS = [  # names as supplied by the firm; no titles
    dict(name="Bruce", phone="+263 77 772 5570", tel="+263777725570", linkedin="https://www.linkedin.com/in/brucenigelmagaya/"),
    dict(name="Kuda", phone="+974 6009 2334", tel="+97460092334", linkedin="https://www.linkedin.com/in/kudakwashe-lovejoy-magaya-005/"),
]
CLIENTS = [  # logo files downloaded unaltered from each client's own website
    # Brand Card v4: AgroMine and Fresh Petals are the only named clients.
    # MSI, A to Z and DuraPro removed. Files remain in assets/clients/ unused.
    dict(name="FreshPetals Contractors", file="freshpetals.png", url="https://freshpetals.co.zw/"),
    dict(name="AgroMine Drones", file="agromine.png", url="https://www.agrominedrones.com/"),
]
def phone_items():
    return "".join(f'<li><a href="tel:{c["tel"]}">{c["name"]} {c["phone"]}</a></li>' for c in CONTACTS)

PRACTICES = [
    dict(key="it", file="it.html", num="01", name="IT Advisory",
         short="Technology strategy, systems selection, cybersecurity and data governance, aligned to how your business actually runs.",
         lead="We help owners and boards make technology decisions with the same discipline they apply to any other major investment, and we explain the reasoning in plain language.",
         statement="Technology should serve the business plan. We test every proposal against what it will cost, what it will change and what could go wrong.",
         areas=[("Technology strategy", "A practical roadmap that links systems spending to the goals of the business and the capacity of your team."),
                ("Systems selection", "Independent help to define requirements, compare vendors and negotiate terms before you commit."),
                ("Cybersecurity", "Risk assessments, policies and response plans that are proportionate to the size of your organisation."),
                ("Data protection and governance", "Practical steps to meet the Cyber and Data Protection Act and to keep your records accurate and secure."),
                ("Board technology reporting", "Clear reports that let directors oversee technology risk without needing a technical background.")]),
    dict(key="finance", file="finance.html", num="02", name="Finance Advisory",
         short="Capital planning, budgeting, financial modelling and transaction support for decisions that carry real weight.",
         lead="We give leaders a clear financial view of the choices in front of them, so that funding, investment and growth decisions rest on sound numbers.",
         statement="A good financial model does not predict the future. It shows you which assumptions matter most, so you can decide with your eyes open.",
         areas=[("Capital planning", "Funding options, capital structure and cash planning that match the stage and ambitions of the business."),
                ("Budgeting and forecasting", "Budgets your managers can own and forecasts that are updated as conditions change."),
                ("Financial modelling", "Transparent models for investments, pricing and expansion, built so that others can review them."),
                ("Transaction support", "Preparation, review and negotiation support for acquisitions, disposals and new investors."),
                ("Performance review", "An independent look at margins, costs and working capital, with practical recommendations.")]),
    dict(key="accounting", file="accounting.html", num="03", name="Accounting",
         short="Accurate books, statutory reporting, tax compliance and management accounts you can rely on every month.",
         lead="We keep your records accurate and your obligations met, and we turn the numbers into management information you can actually use.",
         statement="Reliable accounts are the foundation of every other decision. We aim for books that are right the first time and reports that arrive on time.",
         areas=[("Bookkeeping and management accounts", "Monthly records and concise management packs that show how the business is performing."),
                ("Statutory financial statements", "Annual financial statements prepared to the applicable reporting standards and ready for audit."),
                ("Tax compliance", "Preparation and submission of returns to ZIMRA, with a clear calendar so nothing is missed."),
                ("Payroll support", "Accurate payroll processing and statutory deductions handled with strict confidentiality."),
                ("Year end preparation", "An orderly close, reconciled balances and a smooth process with your auditors.")]),
    dict(key="legal", file="legal.html", num="04", name="Legal Advisory",
         short="Corporate governance, commercial contracts, regulatory compliance and company secretarial support.",
         lead="We help organisations put sound governance and clear agreements in place, so that legal risk is managed before it becomes a dispute.",
         statement="Most legal problems are cheaper to prevent than to resolve. We focus on clear agreements, good records and early advice.",
         areas=[("Corporate governance", "Board charters, policies and practical guidance that help directors meet their duties."),
                ("Commercial contracts", "Drafting and review of supply, service, employment and partnership agreements in plain terms."),
                ("Regulatory compliance", "A clear view of the laws and licences that apply to your sector, and a plan to stay compliant."),
                ("Company secretarial services", "Registrations, annual returns, statutory registers and minutes kept in good order."),
                ("Board and shareholder matters", "Support with resolutions, shareholder agreements and changes in ownership.")]),
]

PILLARS = [("One firm, four disciplines", "Technology, financial, accounting and legal questions answered by one coordinated team."),
           ("Local understanding", "Advice grounded in the Zimbabwean regulatory and business environment."),
           ("Plain language", "Clear recommendations with the reasoning set out, so you can act with confidence."),
           ("Discretion", "Every matter handled with strict confidentiality and professional care.")]
STEPS = [("01", "Initial conversation", "We listen to the matter and confirm whether we are the right adviser for it."),
         ("02", "Scope and proposal", "We set out the work, the timetable and the fee in writing before we begin."),
         ("03", "Analysis and advice", "We examine the facts and deliver clear recommendations with the reasoning shown."),
         ("04", "Implementation support", "Where you need us, we stay with you while decisions are put into effect.")]

E = html.escape

# ---------------- components ----------------
def head(title, desc, path, theme, base=""):
    url = SITE + ("" if path == "index.html" else path)
    return f"""<!DOCTYPE html>
<html lang="en-ZW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#093029">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Magaya Advisory">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/img/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_ZW">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{SITE}assets/img/og-image.png">
{icon_links(base)}<link rel="preload" href="{base}assets/fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/css/styles.css">
{motion_head_tags(base)}</head>
<body class="{theme_body_class(theme)}">
<a class="skip-link" href="#main">Skip to content</a>
"""

def nav(active, base=""):
    import publish_state as ps
    items = [(base + "services.html", "Services"), (base + "about.html", "About"), (base + "insights.html", "Insights"), (base + "events.html", "Events")] + ps.menu_extra(base) + [(base + "contact.html", "Contact")]
    links = "".join(f'<a class="nav-link" href="{h}"{" aria-current=\"page\"" if h == active or h == base + active else ""}>{t}</a>' for h, t in items)
    return f"""<header class="site-header">
  <div class="wrap nav">
    <a class="nav-logo" href="{base}index.html" aria-label="Magaya Advisory home">
      <!-- Locked v2 logo: No Tagline Transparent KEEP (mint lockup, used on emerald only). Do not edit. -->
      <img src="{base}assets/img/logo-no-tagline-mint.png" width="200" height="64" alt="Magaya Advisory">
    </a>
    <button class="nav-toggle" type="button" aria-controls="nav-menu" aria-expanded="false" aria-label="Open menu"><span></span></button>
    <nav class="nav-menu" id="nav-menu" aria-label="Main">
      {links}
      <a class="btn btn-gold btn-sm" href="{base}contact.html#book">Book a consultation</a>
    </nav>
  </div>
</header>
<main id="main">
"""

def footer_resources_col(base=""):
    """Sitewide footer column: Resources library and the Decision Clarity Library (Bruce, 17 Dec 2026)."""
    return (f'<div class="footer-resources"><h2>Resources</h2><ul>'
            f'<li><a href="{base}resources/">Resources</a></li>'
            f'<li><a href="{base}resources/decision-clarity/">Decision Clarity</a></li></ul></div>')


def footer(base=""):
    import publish_state as ps
    # Resources has its own footer column (17 Dec 2026), so it is not repeated in the Firm list.
    firm_extra = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in ps.footer_firm_extra(base) if not h.endswith("resources/"))
    pr = "".join(f'<li><a href="{base}{p["file"]}">{p["name"]}</a></li>' for p in PRACTICES)
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <a class="footer-logo" href="{base}index.html" aria-label="Magaya Advisory home">
        <!-- Locked v2 logo: Full Lockup Transparent KEEP (mint lockup on deep emerald). Do not edit. -->
        <img src="{base}assets/img/logo-full-lockup-mint.png" width="280" height="106" alt="Magaya Advisory, IT, Finance, Accounting and Legal">
      </a>
      <div class="footer-cols">
        <div><h2>Practices</h2><ul>{pr}</ul></div>
        <div><h2>Firm</h2><ul><li><a href="{base}about.html">About</a></li><li><a href="{base}services.html">Services</a></li><li><a href="{base}insights.html">Insights</a></li><li><a href="{base}events.html">Events</a></li>{firm_extra}<li><a href="{base}contact.html">Contact</a></li></ul></div>
        {footer_resources_col(base)}
        <div><h2>Contact</h2><ul>
          <li>{ADDRESS}</li>{phone_items()}<li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li></ul></div>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; <span id="year">2026</span> Magaya Advisory. All rights reserved.</p>
      <ul>
        <li><a href="{base}privacy.html">Privacy</a></li>
        <li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li>
        <li><a href="{SUBSTACK}" rel="noopener">Substack</a></li>
      </ul>
    </div>
  </div>
</footer>
<script src="{base}assets/js/main.js" defer></script>
{motion_scripts(base)}</body>
</html>
"""


# --- Motion C (Pattern led) KEEP: isolated hooks. CSS/JS live in motion.css and assets/js. ---
# Do not fold these into styles.css or main.js. Do not change copy, colours, clients, tagline or favicons.
def motion_head_tags(base=""):
    return (
        f'<link rel="stylesheet" href="{base}assets/css/motion.css">\n'
        '<script>document.documentElement.classList.add("js");</script>\n'
    )

def motion_scripts(base=""):
    return (
        f'<script src="{base}assets/js/vendor/gsap.min.js" defer></script>\n'
        f'<script src="{base}assets/js/vendor/ScrollTrigger.min.js" defer></script>\n'
        f'<script src="{base}assets/js/vendor/SplitText.min.js" defer></script>\n'
        f'<script src="{base}assets/js/vendor/DrawSVGPlugin.min.js" defer></script>\n'
        f'<script src="{base}assets/js/motion.js" defer></script>\n'
    )

BAND = '<div class="pattern-band" aria-hidden="true"></div>\n'
BAND_GOLD = '<div class="pattern-band gold-pattern" aria-hidden="true"></div>\n'

def index_list(rows, compact=False, links=True):
    out = []
    for num, name, href in rows:
        inner = f'<span class="num">{num}</span><span class="name">{name}</span>' + ('<span class="chev" aria-hidden="true">&rsaquo;</span>' if links else "")
        out.append(f'<li><a href="{href}">{inner}</a></li>' if links else f'<li><span class="row">{inner}</span></li>')
    return f'<ul class="index-list{" compact" if compact else ""}">{"".join(out)}</ul>'

def hero_home():
    rows = [(p["num"], p["name"], p["file"]) for p in PRACTICES]
    return f"""<section class="hero-split" aria-labelledby="hero-title">
  <div class="hero-copy">
    <p class="eyebrow">Independent advisory in Zimbabwe</p>
    <h1 class="display" id="hero-title">Clarity for the decisions that shape your business.</h1>
    <p class="lead">We advise owners, boards and executives on technology, finance, accounting and law, and we explain our reasoning in plain language.</p>
    <div class="btn-row"><a class="btn btn-primary" href="contact.html#book">Book a consultation</a><a class="btn btn-outline" href="insights.html">Read our insights</a></div>
  </div>
  <div class="hero-panel pattern on-dark">
    <p class="eyebrow">Our practices</p>
    {index_list(rows)}
    <p class="tagline">{POSITIONING_LINE}</p>
  </div>
</section>
"""

def hero_page(eyebrow, title, lead, panel_label, rows, crumbs, compact=True, links=True, buttons=True):
    cr = " &rsaquo; ".join(f'<a href="{h}">{t}</a>' if h else t for t, h in crumbs)
    btns = '<div class="btn-row"><a class="btn btn-primary" href="contact.html#book">Book a consultation</a></div>' if buttons else ""
    return f"""<section class="hero-split page" aria-labelledby="page-title">
  <div class="hero-copy">
    <p class="breadcrumb">{cr}</p>
    <p class="eyebrow">{eyebrow}</p>
    <h1 class="display" id="page-title">{title}</h1>
    <p class="lead">{lead}</p>
    {btns}
  </div>
  <div class="hero-panel pattern on-dark">
    <p class="eyebrow">{panel_label}</p>
    {index_list(rows, compact=compact, links=links)}
    <p class="tagline">{POSITIONING_LINE}</p>
  </div>
</section>
"""

def services_section(title="What we do", intro="Four practices that work as one, so advice in one area accounts for its effect on the others.", exclude=None, alt=False, eyebrow=None):
    rows = "".join(f"""<li><a class="practice-row" href="{p['file']}"><span class="num">{p['num']}</span><h3 class="h3">{p['name']}</h3><p class="desc">{p['short']}</p><span class="more">Explore &rsaquo;</span></a></li>"""
                   for p in PRACTICES if p["key"] != exclude)
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    return f"""<section class="section{' alt' if alt else ''}" aria-labelledby="services-title">
  <div class="wrap">
    <div class="section-head"><div>{eb}<h2 class="h2" id="services-title">{title}</h2></div><p class="intro">{intro}</p></div>
    <ul class="practice-rows">{rows}</ul>
  </div>
</section>
"""

def areas_section(p):
    rows = "".join(f'<li><div class="practice-row static"><span class="num">{i+1:02d}</span><h3 class="h3">{E(a)}</h3><p class="desc">{E(d)}</p></div></li>' for i, (a, d) in enumerate(p["areas"]))
    return f"""<section class="section" aria-labelledby="areas-title">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Scope of the practice</p><h2 class="h2" id="areas-title">What we cover</h2></div><p class="intro">Each engagement is scoped to the matter in front of you. These are the areas where clients most often ask for our help.</p></div>
    <ul class="practice-rows">{rows}</ul>
  </div>
</section>
"""

def why_section(eyebrow="Our approach", statement="We set out the reasoning, not just the answer. Every recommendation is written so that your board can follow it, question it and act on it.", items=None, steps=False):
    items = items or PILLARS
    if steps:
        pills = "".join(f'<div class="pillar"><span class="step">{n}</span><h3>{t}</h3><p>{d}</p></div>' for n, t, d in items)
    else:
        pills = "".join(f'<div class="pillar"><h3>{t}</h3><p>{d}</p></div>' for t, d in items)
    return f"""<section class="why" aria-label="{eyebrow}">
  <div class="wrap">
    <div class="why-top"><p class="eyebrow">{eyebrow}</p><div><p class="statement">{statement}</p><p class="attrib">Magaya Advisory</p></div></div>
    <div class="pillars">{pills}</div>
  </div>
</section>
"""

def trust_section():
    logos = "".join(f'<li><a href="{c["url"]}" rel="noopener" title="{E(c["name"])}"><img class="client-{c["file"][:-4]}" src="assets/clients/{c["file"]}" alt="{E(c["name"])} logo" loading="eager"></a></li>' for c in CLIENTS)
    return f"""<!-- Prior clients: logos are the clients' own files, unaltered. -->
<section class="trust" aria-labelledby="clients-title">
  <div class="wrap trust-inner"><div class="label"><p class="eyebrow">Clients</p><h2 id="clients-title">Selected clients</h2></div><ul class="trust-logos">{logos}</ul></div>
</section>
"""

def insights_section(heading_tag="h2", title="Notes for decision makers"):
    # Three honest treatments ship in the HTML. The visible one is chosen by
    # body.insights-opt-1 (default), insights-opt-2 or insights-opt-3.
    subscribe_form = f"""          <form action="{SUBSTACK}subscribe" method="get" target="_blank">
            <label class="visually-hidden" for="sub-email" style="position:absolute;left:-9999px">Your email address</label>
            <input id="sub-email" type="email" name="email" placeholder="Your email address" required autocomplete="email">
            <button class="btn btn-gold" type="submit">Subscribe</button>
          </form>"""
    return f"""<section class="section" aria-labelledby="insights-title">
  <div class="wrap">
    <div class="section-head stack"><div><p class="eyebrow">Insights</p><{heading_tag} class="h2" id="insights-title">{title}</{heading_tag}></div></div>
    <div class="insights-opt-panel insights-opt-1-panel">
      <div class="insights-cta-panel pattern on-dark">
        <p class="h3">Read our writing on Substack</p>
        <p>We use Substack to publish notes for decision makers on technology, finance, accounting and law. Visit the archive, or subscribe to receive new articles by email.</p>
        <div class="btn-row">
          <a class="btn btn-gold" href="{SUBSTACK}" rel="noopener">Read on Substack</a>
          <a class="btn btn-outline" href="{SUBSTACK}subscribe" rel="noopener">Subscribe</a>
        </div>
      </div>
    </div>
    <div class="insights-opt-panel insights-opt-2-panel">
      <div class="insights-soon-panel">
        <p class="h3">First insights coming soon</p>
        <p>We will publish notes for decision makers on technology, finance, accounting and law. The first briefing is in preparation.</p>
      </div>
    </div>
    <div class="insights-opt-panel insights-opt-3-panel">
      <div class="insights-soon-panel">
        <p class="h3">First insights coming soon</p>
        <p>We will publish notes for decision makers on technology, finance, accounting and law. Leave your email and we will send new articles when they appear.</p>
        <div class="subscribe pattern">
          <p class="eyebrow on-dark">The weekly brief</p>
          <p>New articles in your inbox. No noise.</p>
          <!-- Sends the reader to the Substack subscribe page with their email filled in. No backend needed. -->
{subscribe_form}
        </div>
      </div>
    </div>
  </div>
</section>
"""

def practice_options(selected=None):
    opts = ['<option value="" disabled' + ("" if selected else " selected") + '>Select a practice</option>']
    for p in PRACTICES:
        opts.append(f'<option data-key="{p["key"]}" value="{p["name"]}"{" selected" if selected == p["key"] else ""}>{p["name"]}</option>')
    opts.append('<option data-key="general" value="Not sure yet">Not sure yet</option>')
    return "".join(opts)

def contact_people():
    return "".join(f'<span class="person"><a href="tel:{c["tel"]}">{c["name"]} &middot; {c["phone"]}</a> <a class="li" href="{c["linkedin"]}" rel="noopener" aria-label="{c["name"]} on LinkedIn">LinkedIn</a></span>' for c in CONTACTS)

def book_section(full=False, selected=None, title_tag="h2"):
    extra = ""
    if full:
        extra = """<div class="field-row">
          <div class="field"><label for="f-org">Organisation</label><input id="f-org" name="organisation" type="text" placeholder="Company or organisation" autocomplete="organization"></div>
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" placeholder="Your phone number" autocomplete="tel"></div>
        </div>"""
    msg = """<div class="field"><label for="f-msg">How can we help?</label><textarea id="f-msg" name="message" placeholder="A short description of the matter"></textarea></div>""" if full else ""
    return f"""<section class="book" id="book" aria-labelledby="book-title">
  <div class="book-copy">
    <p class="eyebrow">Book a consultation</p>
    <{title_tag} class="h2" id="book-title">Start with a conversation.</{title_tag}>
    <p class="lead">Choose the practice your matter concerns and leave your details. An adviser will be in touch to arrange a time. All enquiries are confidential.</p>
    <div class="contact-lines">
      <strong>Prefer to call or write?</strong>
      {contact_people()}
      <span><a href="mailto:{EMAIL}">{EMAIL}</a></span>
      <span>{ADDRESS}</span>
      <span><a href="{LINKEDIN}" rel="noopener">Magaya Advisory on LinkedIn</a></span>
    </div>
  </div>
  <div class="book-form pattern">
    <!-- STATIC FORM, NO BACKEND: this form opens the visitor's email app addressed to {EMAIL}.
         To use a hosted form service or a cPanel PHP mailer instead, change the action attribute only. -->
    <form action="mailto:{EMAIL}?subject=Consultation%20request" method="post" enctype="text/plain" style="display:flex;flex-direction:column;gap:20px">
      <div class="field-row">
        <div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" type="text" placeholder="Your name" required autocomplete="name"></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" placeholder="you@company.co.zw" required autocomplete="email"></div>
      </div>
      {extra}
      <div class="field"><label for="f-practice">Practice area</label><select id="f-practice" name="practice" required>{practice_options(selected)}</select></div>
      {msg}
      <div><button class="btn btn-gold" type="submit">Book a consultation</button></div>
      <p class="form-note">Submitting opens your email app with these details. We use them only to respond to your enquiry. See our <a href="privacy.html">privacy notice</a>.</p>
    </form>
  </div>
</section>
"""

def cta_band(text="Have a matter to discuss? Speak to an adviser in confidence.", base=""):
    return f"""<section class="cta-band pattern" aria-label="Book a consultation"><div class="wrap inner"><p class="h2">{text}</p><a class="btn btn-gold" href="{base}contact.html#book">Book a consultation</a></div></section>
"""

# ---------------- pages ----------------
def page_index(t):
    return (head("Magaya Advisory | IT, Finance, Accounting and Legal Advisory in Zimbabwe",
                 "Independent advisory for owners, boards and executives in Zimbabwe. IT, finance, accounting and legal advice, explained in plain language.", "index.html", t)
            + nav("index.html") + hero_home() + BAND + services_section() + why_section() + trust_section()
            + insights_section() + BAND_GOLD + book_section() + footer())

def page_about(t):
    rows = [(p["num"], p["name"], p["file"]) for p in PRACTICES]
    body = f"""<section class="section" aria-labelledby="who-title">
  <div class="wrap two-col">
    <p class="eyebrow">Who we are</p>
    <div class="prose">
      <h2 id="who-title" class="h2" style="margin-top:0">One firm for the questions that cross disciplines.</h2>
      <p>Magaya Advisory is an independent advisory firm based in Zimbabwe. We work with owners, boards and executives who need sound advice on technology, finance, accounting and law.</p>
      <p>Most significant business decisions touch more than one of these areas. A new system affects your controls and your contracts. A new investor affects your accounts, your governance and your tax position. We bring the four disciplines together so that our advice accounts for the whole picture.</p>
      <p>We write our advice in plain language and we show our reasoning. Our aim is that every client can follow a recommendation, question it and act on it with confidence.</p>
    </div>
  </div>
</section>
"""
    return (head("About | Magaya Advisory", "Magaya Advisory is an independent IT, finance, accounting and legal advisory firm in Zimbabwe.", "about.html", t)
            + nav("about.html")
            + hero_page("About the firm", "An independent advisory firm for Zimbabwean business.", "We combine four disciplines in one coordinated team, so that leaders receive advice that is joined up, practical and clearly explained.", "Our practices", rows, [("Home", "index.html"), ("About", None)])
            + BAND + body + why_section() + why_section("How we work", "Every engagement follows the same disciplined path, so you always know what we are doing, why, and what it will cost.", STEPS, steps=True).replace('class="why"', 'class="why" style="border-top:1px solid var(--pattern-emerald)"', 1)
            + services_section("Our practices", alt=True) + BAND_GOLD + book_section() + footer())

def page_services(t):
    rows = [(p["num"], p["name"], p["file"]) for p in PRACTICES]
    return (head("Services | Magaya Advisory", "IT advisory, finance advisory, accounting and legal advisory for organisations in Zimbabwe.", "services.html", t)
            + nav("services.html")
            + hero_page("Services", "Four practices that work as one.", "Advice in one area accounts for its effect on the others. Choose a practice to see what we cover, or book a consultation and we will direct your matter to the right adviser.", "Our practices", rows, [("Home", "index.html"), ("Services", None)])
            + BAND + services_section("What we do", eyebrow="Overview")
            + why_section("How we work", "Every engagement follows the same disciplined path, so you always know what we are doing, why, and what it will cost.", STEPS, steps=True)
            + trust_section() + BAND_GOLD + book_section() + footer())

import rates as rates_mod  # IT rate card block, IT practice page and /bruce/ only

def page_practice(t, p):
    rows = [(f"{i+1:02d}", a, None) for i, (a, _) in enumerate(p["areas"])]
    return (head(f"{p['name']} | Magaya Advisory", f"{p['name']} in Zimbabwe. {p['short']}", p["file"], t)
            + nav("services.html")
            + hero_page(f"Practice {p['num']}", p["name"], p["lead"], "Within this practice", rows, [("Home", "index.html"), ("Services", "services.html"), (p["name"], None)], links=False)
            + BAND + areas_section(p)
            + (BAND + rates_mod.rates_section("wrap") if p["key"] == "it" else "")
            + why_section("Our view", p["statement"], STEPS, steps=True)
            + services_section("Related practices", "Matters rarely stay in one discipline. Our practices work together on the same engagement where it helps.", exclude=p["key"], alt=True)
            + BAND_GOLD + book_section(selected=p["key"]) + footer())

def page_insights(t):
    rows = [(p["num"], p["name"], SUBSTACK) for p in PRACTICES]
    return (head("Insights | Magaya Advisory", "Notes for decision makers on technology, finance, accounting and law in Zimbabwe, published on Substack.", "insights.html", t)
            + nav("insights.html")
            + hero_page("Insights", "Notes for decision makers.", "We use Substack to publish notes for decision makers on technology, finance, accounting and law.", "Topics we write about", rows, [("Home", "index.html"), ("Insights", None)], buttons=False).replace('<p class="lead">', '<p class="lead">', 1).replace("</p>\n    \n  </div>", f'</p>\n    <div class="btn-row"><a class="btn btn-primary" href="{SUBSTACK}" rel="noopener">Read on Substack</a><a class="btn btn-outline" href="{SUBSTACK}subscribe" rel="noopener">Subscribe</a></div>\n  </div>', 1)
            + BAND + insights_section() + cta_band() + footer())

def page_contact(t):
    rows = [(p["num"], p["name"], f"contact.html?practice={p['key']}#book") for p in PRACTICES]
    return (head("Book a Consultation | Magaya Advisory", "Book a confidential consultation with Magaya Advisory on an IT, finance, accounting or legal matter.", "contact.html", t)
            + nav("contact.html")
            + hero_page("Contact", "Have a matter to discuss?", "Share a few details and an adviser will respond as soon as possible. All enquiries are treated as confidential.", "Choose a practice", rows, [("Home", "index.html"), ("Contact", None)], buttons=False)
            + BAND + book_section(full=True) + footer())

def page_privacy(t):
    rows = [("01", "What we collect", "#collect"), ("02", "How we use it", "#use"), ("03", "Your rights", "#rights"), ("04", "Contact us", "#contact")]
    body = f"""<!-- Draft privacy notice for review by the firm before publication. -->
<section class="section" aria-label="Privacy notice">
  <div class="wrap two-col">
    <p class="eyebrow">Last updated 20 November 2026</p>
    <div class="prose">
      <p>Magaya Advisory respects your privacy. This notice explains what personal information we collect through this website, how we use it and the choices available to you. We handle personal information in line with the Cyber and Data Protection Act of Zimbabwe.</p>
      <h2 id="collect">What we collect</h2>
      <ul><li>Details you choose to send us, such as your name, email address, phone number, organisation and a description of your matter.</li><li>Basic technical information that your browser shares with our hosting provider, such as your IP address and the pages you visit, kept in standard server logs.</li></ul>
      <p>This website does not use advertising or tracking cookies.</p>
      <h2 id="use">How we use it</h2>
      <ul><li>To respond to your enquiry and arrange a consultation.</li><li>To keep records of our professional engagements as the law requires.</li><li>To keep this website secure and working properly.</li></ul>
      <p>We do not sell your personal information. We share it only with service providers who help us operate, such as our hosting and email providers, or where the law requires it.</p>
      <h2>Newsletter</h2>
      <p>Our articles are published on Substack. If you subscribe, Substack processes your email address under its own privacy policy.</p>
      <h2 id="rights">Your rights</h2>
      <p>You may ask to see the personal information we hold about you, ask us to correct it, or ask us to delete it where we are not required to keep it. You may also object to how we use it.</p>
      <h2 id="contact">Contact us</h2>
      <p>For any privacy question or request, write to <a href="mailto:{EMAIL}">{EMAIL}</a> or to {ADDRESS}.</p>
    </div>
  </div>
</section>
"""
    return (head("Privacy Notice | Magaya Advisory", "How Magaya Advisory collects, uses and protects personal information shared through this website.", "privacy.html", t)
            + nav("") + hero_page("Privacy", "Privacy notice.", "How we collect, use and protect the personal information you share with us through this website.", "On this page", rows, [("Home", "index.html"), ("Privacy", None)], buttons=False)
            + body + footer())

def page_404(t):
    rows = [(p["num"], p["name"], p["file"]) for p in PRACTICES]
    return (head("Page not found | Magaya Advisory", "The page you requested could not be found.", "404.html", t).replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"')
            + nav("") + hero_page("Page not found", "We could not find that page.", "The page may have moved. Use the links below or return to the home page.", "Our practices", rows, [("Home", "index.html")], buttons=False).replace("</p>\n    \n  </div>", '</p>\n    <div class="btn-row"><a class="btn btn-primary" href="index.html">Return home</a></div>\n  </div>', 1)
            + footer())

# Events and Highlights: data and the KEEP timeline page live in events.py so edits here stay small.
import events as events_mod

def page_events(t):
    return events_mod.page_events(t)

# /kuda/ is the v2 personal landing written by personal.py (the QR target).
# Legacy Option A/B layouts remain in kuda.py and are not written.
import personal as personal_mod
# Resources library: data and page live in resources.py. Written to resources/index.html.
import resources as resources_mod
# Decision Clarity Library (Risk Reward Navigator resources). Written to resources/decision-clarity/index.html.
import decision_clarity as decision_clarity_mod

PAGES = {"index.html": page_index, "about.html": page_about, "services.html": page_services,
         "insights.html": page_insights, "events.html": page_events,
         "contact.html": page_contact, "privacy.html": page_privacy, "404.html": page_404}

OPTIONS = {1: ("theme-1", "Faithful Option B v2"), 2: ("theme-2", "Bold diamond pattern bands"), 3: ("theme-3", "Mint Ledger editorial")}

def build_one(d, theme):
    """Write one complete site into folder d (recreated). Reads publish_state.STATE."""
    import publish_state as ps
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(os.path.join(HERE, "static"), d, ignore=shutil.ignore_patterns("*.pdf"))  # PDF stays in static on disk but is not shipped (Bruce KEEP 2 Dec 2026)
    for leftover in ("kuda-v2", "kuda-b"):
        leftover_path = os.path.join(d, leftover)
        if os.path.exists(leftover_path):
            shutil.rmtree(leftover_path)
    for name, fn in PAGES.items():
        open(os.path.join(d, name), "w").write(fn(theme))
    for p in PRACTICES:
        open(os.path.join(d, p["file"]), "w").write(page_practice(theme, p))
    personal_mod.write_pages(d, theme)
    resources_mod.write_pages(d, theme)
    decision_clarity_mod.write_pages(d, theme)
    urls = ["", "about.html", "services.html"] + [p["file"] for p in PRACTICES] + ["insights.html", "events.html", "contact.html", "privacy.html"]
    sm_rows = "".join(
        f"  <url><loc>{SITE}{u}</loc><lastmod>2026-11-26</lastmod><priority>{'1.0' if u == '' else '0.8'}</priority></url>\n" for u in urls)
    sm_rows += "".join(
        f"  <url><loc>{SITE}{u}</loc><lastmod>2026-12-02</lastmod><priority>0.8</priority></url>\n" for u in ps.sitemap_extra())
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + sm_rows + "</urlset>\n"
    open(os.path.join(d, "sitemap.xml"), "w").write(sm)
    open(os.path.join(d, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    open(os.path.join(d, ".htaccess"), "w").write("# Magaya Advisory | Apache settings for cPanel\nErrorDocument 404 /404.html\nDirectoryIndex index.html\nOptions -Indexes\n\nAddType application/pdf .pdf\nAddType application/vnd.openxmlformats-officedocument.presentationml.presentation .pptx\n\n<IfModule mod_expires.c>\n  ExpiresActive On\n  ExpiresByType text/css \"access plus 1 month\"\n  ExpiresByType application/javascript \"access plus 1 month\"\n  ExpiresByType image/png \"access plus 6 months\"\n  ExpiresByType image/svg+xml \"access plus 6 months\"\n  ExpiresByType font/woff2 \"access plus 1 year\"\n  ExpiresByType application/pdf \"access plus 1 month\"\n  ExpiresByType application/vnd.openxmlformats-officedocument.presentationml.presentation \"access plus 1 month\"\n</IfModule>\n\n# After SSL is active, uncomment to force HTTPS\n# RewriteEngine On\n# RewriteCond %{HTTPS} off\n# RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\n")
    shutil.copy(os.path.join(OUT, "README.md"), os.path.join(d, "README.md"))
    # Plan Finder preview (17 December 2026): combined Option C finance pages from v6 plus the Plan Finder.
    import plan_finder as plan_finder_mod
    plan_finder_mod.apply(d)
    # Static finance pages copied from finance_v6 carry their own footer: add the Resources column there too.
    decision_clarity_mod.apply_footer(d)
    print("built", d)


def build():
    for n, (theme, label) in OPTIONS.items():
        build_one(os.path.join(OUT, f"Option {n}"), theme)

if __name__ == "__main__":
    build()
