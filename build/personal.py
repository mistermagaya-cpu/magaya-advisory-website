"""Personal landing pages for Magaya Advisory, theme-2 review copies.

  kuda/index.html   Kuda Magaya QR page, v2 personal design with finance and
                    accounting copy. This is the QR target.
  bruce/index.html  Bruce Nigel Magaya, the same template in brand colours

Review state is controlled by publish_state.py. In state "review" both pages are noindex and carry
the preview banner. In states "A" and "B" (prepared 2 Dec 2026, not published) the banner, is-preview
class and noindex are dropped from /kuda/ and /bruce/.

Name lockup (same pattern on both pages): eyebrow, H1 name, one role line, intro that does not repeat
the name. The photo card has no caption strip, so the name appears once on the page.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, replace
from html import escape as E
from urllib.parse import quote

SITE = "https://magayaadvisory.co.zw/"
SUBSTACK = "https://magayaadvisory.substack.com/"
EMAIL = "admin@magayaadvisory.co.zw"

ICON_PIN = (
    '<svg viewBox="0 0 16 16" width="15" height="15" aria-hidden="true" focusable="false">'
    '<path fill="none" stroke="currentColor" stroke-width="1.5" '
    'd="M8 1.75a4.6 4.6 0 0 0-4.6 4.6c0 3.2 4.6 7.4 4.6 7.4s4.6-4.2 4.6-7.4A4.6 4.6 0 0 0 8 1.75z"/>'
    '<circle cx="8" cy="6.4" r="1.5" fill="currentColor"/></svg>'
)
ICON_CHEV = (
    '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false">'
    '<path fill="none" stroke="currentColor" stroke-width="1.6" d="M3 6l5 5 5-5"/></svg>'
)
ARROW = '<span class="lp-btn-arrow" aria-hidden="true">›</span>'


@dataclass
class Person:
    slug: str
    short_name: str
    full_name: str
    first_line: str
    last_line: str
    legal_line: str
    eyebrow: str
    intro: str
    description: str
    location: str
    wa_number: str
    wa_text: str
    wa_label: str
    email: str
    mailto_subject: str
    mailto_body: str
    phone_display: str
    linkedin: str
    linkedin_label: str
    linkedin_display: str
    vcf_filename: str
    vcard: str
    photo: str  # "kuda", "bruce" or "placeholder"
    offers: list
    interests: list
    event_default: str
    event_required: bool
    section_offer_index: str
    section_offer_title: str
    section_offer_aside: str
    section_sub_title: str
    section_sub_lead: str
    contact_index: str
    contact_title: str
    contact_lead: str
    form_lead: str
    page_title: str
    page_desc: str
    visual_kicker: str
    visual_caption: str
    visual_coord: str
    placeholder_line: str
    placeholder_base: str
    scroll_label: str
    resources_href: str
    resources_label: str
    head_cta: str
    form_title: str
    form_button: str
    primary_cta: str
    placeholder_foot: str
    photo_src: str
    rates: bool = False
    h1_class: str = ""


KUDA = Person(
    slug="kuda",
    short_name="Kuda Magaya",
    full_name="Kudakwashe Lovejoy Magaya",
    first_line="Kuda",
    last_line="Magaya",
    legal_line="Consultant and Speaker",
    eyebrow="Magaya Advisory",
    intro=(
        "I am with Magaya Advisory, an independent firm in Harare. "
        "I advise on finance and accounting matters as a consultant."
    ),
    description=(
        "I also take speaking engagements, and I make the material from those talks "
        "available offline and online."
    ),
    location="Westgate, Harare",
    wa_number="97460092334",
    wa_text="Hello Kuda, we met at Eclipse Connections. I would like to stay in touch.",
    wa_label="WhatsApp",
    email=EMAIL,
    mailto_subject="Hello Kuda, we met at Eclipse Connections",
    mailto_body="Hello Kuda,\n\nWe met at Eclipse Connections. I would like to stay in touch.\n",
    phone_display="+974 6009 2334",
    linkedin="https://www.linkedin.com/in/kudakwashe-lovejoy-magaya-005/",
    linkedin_label="LinkedIn",
    linkedin_display="/in/kudakwashe-lovejoy-magaya-005/",
    vcf_filename="kuda-magaya.vcf",
    vcard="""BEGIN:VCARD
VERSION:3.0
N:Magaya;Kudakwashe;Lovejoy;;
FN:Kudakwashe Lovejoy Magaya
NICKNAME:Kuda
ORG:Magaya Advisory
TEL;TYPE=CELL,VOICE:+97460092334
EMAIL;TYPE=WORK:admin@magayaadvisory.co.zw
ADR;TYPE=WORK:;;Westgate;Harare;;;Zimbabwe
URL:https://magayaadvisory.co.zw/kuda/
URL:https://www.linkedin.com/in/kudakwashe-lovejoy-magaya-005/
NOTE:Magaya Advisory. Finance and accounting consultant.
END:VCARD
""",
    photo="kuda",
    offers=[
        (
            "01",
            "Finance advisory",
            "Clear guidance on budgets, cash flow and financial planning, so leadership makes decisions from figures it understands and trusts.",
        ),
        (
            "02",
            "Accounting advisory",
            "Practical support on bookkeeping, records and financial reporting, from everyday questions to the statements the business, its lenders and its regulators rely on.",
        ),
        (
            "03",
            "Speaking engagements and resources",
            "Talks for professional audiences on finance and the changing world of work, prepared for the room. The material from each talk is available to read online or to take away.",
            "../resources/",
            "View resources",
        ),
        (
            "04",
            "Strategic advisory",
            "Most businesses do not know what they do not know, and long inefficiency starts to feel normal. I identify the systems and procedures that slow progress and redevelop the strategy behind them, from finance policies and roles to bringing purchasing, logistics and payroll within finance.",
        ),
    ],
    interests=[
        "Finance advisory",
        "Accounting advisory",
        "Speaking engagements and resources",
        "Strategic advisory",
        "A general conversation",
    ],
    event_default="Eclipse Connections, 25 Nov 2026",
    event_required=True,
    section_offer_index="01  /  What I offer",
    section_offer_title="What I offer.",
    section_offer_aside="A short view of the work I can take up after we meet.",
    section_sub_title="The weekly brief.",
    section_sub_lead="Short articles on technology, finance, accounting and law, sent to your inbox.",
    contact_index="02  /  A conversation is a good place to start",
    contact_title="Let us stay in touch.",
    contact_lead="Write, call or save a contact card. You can also request a follow up meeting below.",
    form_lead="Leave your details and the event where we met. I will come back to you.",
    page_title="Kuda Magaya | Magaya Advisory",
    page_desc=(
        "Kuda Magaya of Magaya Advisory. Get in touch by WhatsApp or email, "
        "save a contact card, subscribe to the firm brief, or request a follow up meeting."
    ),
    visual_kicker="Consultant and Speaker",
    visual_caption="Kuda Magaya",
    visual_coord="Consultant and Speaker",
    placeholder_line="",
    placeholder_base="",
    scroll_label="Explore what I offer",
    resources_href="../resources/",
    resources_label="View resources",
    head_cta="Request a meeting",
    form_title="Request a follow up meeting",
    form_button="Send request",
    primary_cta="",
    placeholder_foot="",
    photo_src="",
)


BRUCE = Person(
    slug="bruce",
    short_name="Bruce Nigel Magaya",
    full_name="Bruce Nigel Magaya",
    first_line="Bruce Nigel",
    last_line="Magaya",
    legal_line="IT Advisory Lead, Magaya Advisory",
    eyebrow="Magaya Advisory",
    intro=(
        "I am the single point of client support for technology procurement, "
        "integration and digital transformation."
    ),
    description=(
        "I lead the IT advisory division at Magaya Advisory. I work with businesses "
        "of every size on technology procurement and vetting, on SaaS and tool "
        "integration that improves efficiency, and on digital transformation, "
        "a structured conversation towards identifying where AI and technology can "
        "save the business time and cost."
    ),
    location="Westgate, Harare",
    wa_number="263777725570",
    wa_text="Hello Bruce, I would like to book a digital transformation call.",
    wa_label="WhatsApp",
    email=EMAIL,
    mailto_subject="Book a digital transformation call with Bruce",
    mailto_body="Hello Bruce,\n\nI would like to book a digital transformation call.\n",
    phone_display="+263 77 772 5570",
    linkedin="https://www.linkedin.com/in/brucenigelmagaya/",
    linkedin_label="LinkedIn",
    linkedin_display="/in/brucenigelmagaya",
    vcf_filename="bruce-nigel-magaya.vcf",
    vcard="""BEGIN:VCARD
VERSION:3.0
N:Magaya;Bruce;Nigel;;
FN:Bruce Nigel Magaya
TITLE:IT Advisory Lead
ORG:Magaya Advisory
TEL;TYPE=CELL,VOICE:+263777725570
EMAIL;TYPE=WORK:admin@magayaadvisory.co.zw
ADR;TYPE=WORK:;;Westgate;Harare;;;Zimbabwe
URL:https://magayaadvisory.co.zw/bruce/
URL:https://www.linkedin.com/in/brucenigelmagaya/
NOTE:Magaya Advisory. IT Advisory Lead.
END:VCARD
""",
    photo="bruce",
    offers=[
        (
            "01",
            "Technology procurement and vetting",
            "I help you assess and source the technology your business needs. That can include international sourcing and the tools that must prove their value before you commit.",
        ),
        (
            "02",
            "SaaS and tool integration",
            "I work with you to select and connect the SaaS tools and other software that reduce wasted effort and help your business work more efficiently.",
        ),
        (
            "03",
            "Digital transformation",
            "A structured conversation towards identifying where AI and technology can save the business time and cost. The scope is shaped around your business. There is no fixed brief and no set fee at the outset.",
        ),
        (
            "04",
            "One point of client support",
            "You deal with one person across procurement, integration and digital transformation work, so advice stays consistent and the next step is always clear.",
        ),
    ],
    interests=[
        "Digital transformation",
        "Technology procurement and vetting",
        "SaaS and tool integration",
        "A general conversation",
    ],
    event_default="",
    event_required=False,
    section_offer_index="01  /  What I offer",
    section_offer_title="What I offer.",
    section_offer_aside="Procurement, integration and digital transformation, held together by one point of client support.",
    section_sub_title="The weekly brief.",
    section_sub_lead="Short articles on technology, finance, accounting and law, sent to your inbox.",
    contact_index="02  /  A conversation is a good place to start",
    contact_title="Book a digital transformation call.",
    contact_lead="Tell me a little about your business. I will come back to you to arrange a time. You can also reach me on WhatsApp.",
    form_lead="Leave your details and I will come back to you to arrange a digital transformation call.",
    page_title="Bruce Nigel Magaya | IT Advisory Lead | Magaya Advisory",
    page_desc=(
        "Bruce Nigel Magaya, IT Advisory Lead at Magaya Advisory. Book a digital transformation call, "
        "get in touch by WhatsApp or email, or subscribe to the firm brief."
    ),
    visual_kicker="IT Advisory Lead",
    visual_caption="One point of client support",
    visual_coord="17.83°S · 31.05°E",
    placeholder_line="BNM",
    placeholder_base="Harare, Zimbabwe",
    scroll_label="Explore what I offer",
    resources_href="",
    resources_label="",
    head_cta="Book a digital transformation call",
    form_title="Book a digital transformation call",
    form_button="Send request",
    primary_cta="Book a digital transformation call",
    placeholder_foot="Magaya Advisory",
    photo_src="",
    rates=True,
)


# Kuda name lockup options (17:24 request). Intro never repeats the name. Applied by kuda_with_name().
KUDA_NAME_OPTIONS = {
    # Option 1 (recommended): H1 Kuda Magaya, role line Consultant and Speaker, as Bruce has H1 then role line.
    1: dict(first_line="Kuda", last_line="Magaya", legal_line="Consultant and Speaker", h1_class=""),
    # Option 2: legal name as the H1 (two lines, like Bruce Nigel / Magaya), same role line.
    2: dict(first_line="Kudakwashe Lovejoy", last_line="Magaya", legal_line="Consultant and Speaker", h1_class="lp-h1-long"),
    # Option 3: H1 Kuda Magaya, the full legal name once under it, only the intro changes.
    3: dict(first_line="Kuda", last_line="Magaya", legal_line="Kudakwashe Lovejoy Magaya", h1_class=""),
}
NAME_OPTION = int(os.environ.get("MA_KUDA_NAME", "1"))


def kuda_with_name(option: int = None) -> Person:
    return replace(KUDA, **KUDA_NAME_OPTIONS[option or NAME_OPTION])


# Bruce portrait modes
#   "studio"  earlier navy 4x5 studio photo filling the card (kept for comparison)
#   "crop"    CSS only crop of the same navy file, feathered into the card pattern. Illustration only,
#             NOT the Rowan image.
#   "cutout"  KEEP default. Rowan Portrait v1 transparent cutout. Uses Kuda's existing
#             .lp-portrait.cutout rules unchanged. Files expected in static/assets/img/:
#             bruce-nigel-magaya-portrait-navy-cutout.png and .webp
BRUCE_PORTRAIT = os.environ.get("MA_BRUCE_PORTRAIT", "cutout")  # cutout is KEEP (Portrait v1, 2 Dec 2026 17:57); "studio" and "crop" remain for comparison
BRUCE_CUTOUT_STEM = "bruce-nigel-magaya-portrait-navy-cutout"


def _bruce_cutout_size():
    from PIL import Image
    here = os.path.dirname(os.path.abspath(__file__))
    png = os.path.join(here, "static", "assets", "img", BRUCE_CUTOUT_STEM + ".png")
    if not os.path.isfile(png):
        return None
    with Image.open(png) as im:
        return im.size


def wa_href(person: Person) -> str:
    return f"https://wa.me/{person.wa_number}?text={quote(person.wa_text)}"


def mailto_href(person: Person) -> str:
    return (
        f"mailto:{person.email}"
        f"?subject={quote(person.mailto_subject)}"
        f"&body={quote(person.mailto_body)}"
    )


PREVIEW_BANNER = (
    '<p class="preview-banner" role="status">Preview. This page is under review.</p>'
)


def head(theme: str, person: Person) -> str:
    from build import theme_body_class, icon_links, motion_head_tags, motion_scripts
    url = SITE + person.slug + "/"
    import publish_state as ps
    public = ps.personal_public()
    body_cls = theme_body_class(theme, "lp-page", f"lp-{person.slug}", *([] if public else ["is-preview"]))
    robots = "" if public else '<meta name="robots" content="noindex, nofollow">\n'
    banner = ""  # Preview banner removed sitewide (Bruce, 17 Dec 2026).
    return f"""<!DOCTYPE html>
<html lang="en-ZW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(person.page_title)}</title>
{robots}<meta name="description" content="{E(person.page_desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#093029">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Magaya Advisory">
<meta property="og:title" content="{E(person.page_title)}">
<meta property="og:description" content="{E(person.page_desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/img/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_ZW">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(person.page_title)}">
<meta name="twitter:description" content="{E(person.page_desc)}">
<meta name="twitter:image" content="{SITE}assets/img/og-image.png">
{icon_links("../")}<link rel="preload" href="../assets/fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/css/styles.css">
<link rel="stylesheet" href="../assets/css/personal.css">
{motion_head_tags("../")}</head>
<body class="{body_cls}">
<a class="skip-link" href="#main">Skip to content</a>
{banner}"""


def header(person: Person) -> str:
    return f"""<header class="lp-head">
  <div class="lp-wrap lp-head-inner">
    <a class="lp-logo" href="../index.html" aria-label="Magaya Advisory home">
      <!-- Locked v2 logo: Light Background KEEP, used on white only. Do not edit. -->
      <img src="../assets/img/logo-light-background.png" width="200" height="84" alt="Magaya Advisory">
    </a>
    <a class="lp-head-cta" href="#follow-up">{E(person.head_cta)} <span class="lp-cta-arrow" aria-hidden="true">›</span></a>
  </div>
</header>
<main id="main">
"""


def visual(person: Person) -> str:
    if person.photo == "kuda":
        return """<div class="lp-visual">
      <div class="lp-portrait cutout">
        <picture>
          <source type="image/webp" srcset="../assets/img/kuda-magaya-portrait-cutout-v2.webp">
          <img src="../assets/img/kuda-magaya-portrait-cutout-v2.png" width="792" height="1188" alt="Kuda Magaya">
        </picture>
      </div>
    </div>"""
    if person.photo == "bruce":
        size = _bruce_cutout_size()
        if BRUCE_PORTRAIT == "cutout" and size:
            w, h = size
            return f"""<div class="lp-visual">
      <div class="lp-portrait cutout">
        <picture>
          <source type="image/webp" srcset="../assets/img/{BRUCE_CUTOUT_STEM}.webp">
          <img src="../assets/img/{BRUCE_CUTOUT_STEM}.png" width="{w}" height="{h}" alt="Bruce Nigel Magaya">
        </picture>
      </div>
    </div>"""
        crop_cls = " lp-portrait-crop" if BRUCE_PORTRAIT == "crop" else ""
        return f"""<div class="lp-visual">
      <div class="lp-portrait{crop_cls}">
        <picture>
          <source type="image/webp" srcset="../assets/img/bruce-nigel-magaya-portrait-navy.webp">
          <img src="../assets/img/bruce-nigel-magaya-portrait-navy.jpg" width="1800" height="2250" alt="Bruce Nigel Magaya">
        </picture>
      </div>
    </div>"""
    photo = ""
    if person.photo_src:
        src = person.photo_src
        stem, _, ext = src.rpartition(".")
        jpg = (stem + ".jpg") if stem else src
        photo = (
            f"<picture>"
            f'<source type="image/webp" srcset="{E(src)}">'
            f'<img class="lp-portrait-photo" src="{E(jpg)}" width="800" height="1000" '
            f'alt="{E(person.full_name)}" '
            f"""onload="this.closest('.lp-visual').classList.add('has-photo')" """
            f"""onerror="this.style.display='none'">"""
            f"</picture>"
        )
    foot = f"<span>{E(person.placeholder_foot)}</span>" if person.placeholder_foot else ""
    return f"""<div class="lp-visual">
      <div class="lp-portrait lp-portrait-swap">
        {photo}
        <div class="lp-placeholder" role="img" aria-label="Placeholder portrait card for {E(person.full_name)}">
          <div class="lp-placeholder-top">
            <span>{E(person.visual_kicker)}</span>
            <span>{E(person.visual_coord)}</span>
          </div>
          <div class="lp-placeholder-mark">
            <div class="lp-points" aria-hidden="true"><span></span><i></i><span></span></div>
            <p class="lp-mono">{E(person.placeholder_line)}</p>
            <p>{E(person.visual_caption)}</p>
          </div>
          <div class="lp-placeholder-base">
            <span>{E(person.placeholder_base)}</span>
            {foot}
          </div>
        </div>
      </div>
    </div>"""



def description_html(person: Person) -> str:
    text = person.description
    needle = "offline and online"
    if person.resources_href and needle in text:
        before, after = text.split(needle, 1)
        return (
            f'<p class="lp-desc">{E(before)}'
            f'<a href="{E(person.resources_href)}">{E(needle)}</a>'
            f"{E(after)}</p>"
        )
    return f'<p class="lp-desc">{E(text)}</p>'


def hero_actions(person: Person, *, gold_whatsapp: bool) -> str:
    wa = f'<a class="btn {"btn-gold" if gold_whatsapp else "btn-outline"}" href="{wa_href(person)}" rel="noopener">{E(person.wa_label)}{ARROW if gold_whatsapp else ""}</a>'
    email = f'<a class="btn btn-outline" href="{mailto_href(person)}">Email</a>'
    save = f'<a class="btn btn-outline" href="{E(person.vcf_filename)}">Save contact</a>'
    linkedin = f'<a class="lp-soft" href="{E(person.linkedin)}" rel="noopener">{E(person.linkedin_label)}</a>'
    if person.primary_cta:
        primary = (
            f'<a class="btn btn-gold" href="#follow-up">{E(person.primary_cta)}{ARROW}</a>'
        )
        return primary + wa + email + save + linkedin
    return wa + email + save + linkedin


def hero(person: Person) -> str:
    legal = (
        f'<p class="lp-legal">{E(person.legal_line)}</p>' if person.legal_line else ""
    )
    actions = hero_actions(person, gold_whatsapp=not person.primary_cta)
    return f"""<section class="lp-hero lp-wrap" aria-labelledby="lp-name">
  <div class="lp-hero-copy">
    <div class="lp-hero-copy-top">
      <p class="lp-eyebrow"><span class="lp-dot" aria-hidden="true"></span>{E(person.eyebrow)}</p>
      <h1 id="lp-name"{(' class="' + person.h1_class + '"') if person.h1_class else ""}>{E(person.first_line)}<br>{E(person.last_line)}<span class="lp-period">.</span></h1>
      {legal}
    </div>
    <div class="lp-hero-copy-rest">
      <p class="lp-intro">{E(person.intro)}</p>
      {description_html(person)}
      <p class="lp-location">{ICON_PIN}<span>{E(person.location)}</span></p>
      <div class="lp-actions">
        {actions}
      </div>
    </div>
  </div>
  <div class="lp-hero-visual">
    {visual(person)}
  </div>
  <a class="lp-scroll" href="#offers">{ICON_CHEV} {E(person.scroll_label)}</a>
</section>
"""


def offers(person: Person) -> str:
    items = []
    for entry in person.offers:
        num, title, text, *rest = entry
        link = ""
        if len(rest) == 2:
            href, label = rest
            link = (
                f'<p class="lp-offer-link"><a href="{E(href)}">{E(label)}</a></p>'
            )
        items.append(
            f'<li>'
            f'<div class="lp-offer-top"><span>{num}</span></div>'
            f"<h3>{E(title)}</h3>"
            f"<p>{E(text)}</p>"
            f"{link}"
            f"</li>"
        )
    return f"""<section class="lp-section" id="offers" aria-labelledby="offers-title">
  <div class="lp-wrap">
    <div class="lp-head-row">
      <div>
        <p class="lp-index">{E(person.section_offer_index)}</p>
        <h2 id="offers-title">{E(person.section_offer_title)}</h2>
      </div>
      <p class="lp-aside">{E(person.section_offer_aside)}</p>
    </div>
    <ol class="lp-offers-grid">{''.join(items)}</ol>
  </div>
</section>
"""


def subscribe(person: Person) -> str:
    uid = person.slug + "-sub-email"
    return f"""<section class="lp-section lp-subscribe" aria-labelledby="sub-title">
  <div class="lp-wrap">
    <div class="lp-head-row">
      <div>
        <p class="lp-index">The firm brief</p>
        <h2 id="sub-title">{E(person.section_sub_title)}</h2>
      </div>
      <p class="lp-aside">{E(person.section_sub_lead)}</p>
    </div>
    <form action="{SUBSTACK}subscribe" method="get" target="_blank" rel="noopener">
      <label class="visually-hidden" for="{uid}">Your email address</label>
      <input id="{uid}" type="email" name="email" placeholder="Your email address" required autocomplete="email">
      <button class="btn btn-gold" type="submit">Subscribe</button>
    </form>
    <p class="lp-sub-alt"><a href="{SUBSTACK}subscribe" rel="noopener">Open the subscribe page</a></p>
  </div>
</section>
"""


def details(person: Person) -> str:
    rows = [
        (
            "WhatsApp",
            person.phone_display,
            wa_href(person),
            "›",
        ),
        (
            "Email",
            person.email,
            mailto_href(person),
            "›",
        ),
        (
            "Save",
            "Contact card",
            person.vcf_filename,
            "›",
        ),
        (
            "LinkedIn",
            person.linkedin_display,
            person.linkedin,
            "›",
        ),
        (
            "Location",
            person.location,
            "",
            "",
        ),
    ]
    html = []
    for label, value, href, mark in rows:
        inner = (
            f'<span class="lbl">{E(label)}</span>'
            f"<strong>{E(value)}</strong>"
            f'<span class="mark" aria-hidden="true">{E(mark)}</span>'
        )
        if href:
            rel = ' rel="noopener"' if href.startswith("http") else ""
            html.append(f'<a href="{E(href)}"{rel}>{inner}</a>')
        else:
            html.append(f"<div>{inner}</div>")
    return f'<div class="lp-details">{"".join(html)}</div>'


def follow_up(person: Person) -> str:
    prefix = person.slug
    opts = "".join(
        f'<option value="{E(item)}">{E(item)}</option>' for item in person.interests
    )
    required = " required" if person.event_required else ""
    event_value = f' value="{E(person.event_default)}"' if person.event_default else ""
    return f"""<div class="lp-form-wrap" id="follow-up">
      <h3 class="lp-form-heading" id="follow-title">{E(person.form_title)}</h3>
      <p class="lp-lead">{E(person.form_lead)}</p>
      <div class="lp-alert" id="lp-sent" hidden>Thank you. Your request has been sent. We will be in touch.</div>
      <div class="lp-alert" id="lp-error" hidden>The request could not be sent. Please try again or use WhatsApp or email.</div>
      <form class="lp-form" id="lp-form" action="/{E(person.slug)}/lead.php" method="post">
        <input type="hidden" name="return" value="{E(person.slug)}">
        <input type="hidden" name="contact" value="{E(person.slug)}">
        <input type="hidden" name="utm_source" id="utm_source" value="">
        <div class="field hp visually-hidden" aria-hidden="true">
          <label for="{prefix}-website">Website</label>
          <input id="{prefix}-website" type="text" name="website" tabindex="-1" autocomplete="off">
        </div>
        <div class="field">
          <label for="{prefix}-name">Name</label>
          <input id="{prefix}-name" type="text" name="name" required maxlength="400" autocomplete="name">
        </div>
        <div class="field">
          <label for="{prefix}-email">Email</label>
          <input id="{prefix}-email" type="email" name="email" required maxlength="400" autocomplete="email">
        </div>
        <div class="field">
          <label for="{prefix}-phone">Phone or WhatsApp</label>
          <input id="{prefix}-phone" type="tel" name="phone" required maxlength="400" autocomplete="tel">
        </div>
        <div class="field">
          <label for="{prefix}-company">Company</label>
          <input id="{prefix}-company" type="text" name="company" maxlength="400" autocomplete="organization">
        </div>
        <div class="field">
          <label for="{prefix}-interest">Interest</label>
          <select id="{prefix}-interest" name="interest" required>
            <option value="" selected disabled>Please select</option>
            {opts}
          </select>
        </div>
        <div class="field">
          <label for="{prefix}-event">Event met at</label>
          <input id="{prefix}-event" type="text" name="event"{required} maxlength="400"{event_value}>
        </div>
        <div class="lp-form-actions">
          <button class="btn btn-gold" type="submit">{E(person.form_button)}</button>
          <p class="lp-form-note">Your details are sent to Magaya Advisory and are not published.</p>
        </div>
      </form>
    </div>"""


def contact_actions(person: Person) -> str:
    gold_whatsapp = not person.primary_cta
    wa = (
        f'<a class="btn {"btn-gold" if gold_whatsapp else "btn-outline"}" href="{wa_href(person)}" rel="noopener">'
        f'{E(person.wa_label)}{ARROW if gold_whatsapp else ""}</a>'
    )
    return (
        wa
        + f'<a class="btn btn-outline" href="{mailto_href(person)}">Email</a>'
        + f'<a class="btn btn-outline" href="{E(person.vcf_filename)}">Save contact</a>'
    )


def contact(person: Person) -> str:
    actions = contact_actions(person)
    return f"""<section class="lp-section lp-contact" aria-labelledby="contact-title">
  <div class="lp-wrap lp-contact-grid">
    <div class="lp-contact-copy">
      <p class="lp-index">{E(person.contact_index)}</p>
      <h2 id="contact-title">{E(person.contact_title)}</h2>
      <p class="lp-lead">{E(person.contact_lead)}</p>
      <div class="lp-actions">
        {actions}
      </div>
    </div>
    {details(person)}
    {follow_up(person)}
  </div>
</section>
"""


SCRIPT = """<script>
(function () {
  var params = new URLSearchParams(window.location.search);
  var sent = document.getElementById('lp-sent');
  var err = document.getElementById('lp-error');
  var form = document.getElementById('lp-form');
  if (params.get('sent') === '1' && sent && form) {
    form.hidden = true;
    sent.hidden = false;
    if (sent.scrollIntoView) sent.scrollIntoView({behavior: 'smooth', block: 'start'});
  }
  if (params.get('error') === '1' && err) {
    err.hidden = false;
  }
  var utm = params.get('utm_source');
  var field = document.getElementById('utm_source');
  if (utm && field) field.value = utm;
})();
</script>
"""


def footer() -> str:
    from build import motion_scripts
    return f"""</main>
<footer class="lp-foot">
  <div class="lp-wrap lp-foot-inner">
    <p>&copy; <span id="year">2026</span> Magaya Advisory. Westgate, Harare.</p>
    <ul>
      <li><a href="../index.html">Home</a></li>
      <li><a href="../events.html">Events</a></li>
      <li><a href="../resources/">Resources</a></li>
      <li><a href="../resources/decision-clarity/">Decision Clarity</a></li>
      <li><a href="../privacy.html">Privacy</a></li>
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
  </div>
</footer>
{SCRIPT}
{motion_scripts("../")}</body>
</html>
"""


BAND = '<div class="pattern-band" aria-hidden="true"></div>\n'
BAND_GOLD = '<div class="pattern-band gold-pattern" aria-hidden="true"></div>\n'


def page_personal(theme: str, person: Person) -> str:
    from rates import rates_section
    rates = (rates_section("lp-wrap", base="../") + BAND) if person.rates else ""
    return (
        head(theme, person)
        + header(person)
        + hero(person)
        + BAND
        + offers(person)
        + BAND_GOLD
        + rates
        + subscribe(person)
        + BAND
        + contact(person)
        + footer()
    )


def write_person(option_dir: str, theme: str, person: Person) -> str:
    dest = os.path.join(option_dir, person.slug)
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "index.html"), "w", encoding="utf-8") as f:
        f.write(page_personal(theme, person))
    with open(
        os.path.join(dest, person.vcf_filename), "w", encoding="utf-8", newline="\r\n"
    ) as f:
        f.write(person.vcard)
    print("wrote", dest)
    return dest


def write_pages(option_dir: str, theme: str) -> None:
    write_person(option_dir, theme, kuda_with_name())
    write_person(option_dir, theme, BRUCE)
