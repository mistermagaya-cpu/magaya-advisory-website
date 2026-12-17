"""Kuda Magaya personal landing page for Magaya Advisory.

Two layouts are generated so the firm can choose:
  kuda/index.html     Option A, emerald hero full bleed (QR target, pending KEEP)
  kuda-b/index.html   Option B, white body with an emerald band (review only)

Also writes kuda-magaya.vcf into both folders. The lead form posts to
kuda/lead.php, which is copied from static and is not live until uploaded.
"""
from __future__ import annotations

import os
from html import escape as E

SITE = "https://magayaadvisory.co.zw/"
SUBSTACK = "https://magayaadvisory.substack.com/"
EMAIL = "admin@magayaadvisory.co.zw"
WA_NUMBER = "97460092334"
WA_TEXT = (
    "Hello Kuda, we met at Eclipse Connections. I would like to stay in touch."
)
LINKEDIN = "https://www.linkedin.com/in/kudakwashe-lovejoy-magaya-005/"
EVENT_DEFAULT = "Eclipse Connections, 25 Nov 2026"
FN_FULL = "Kudakwashe Lovejoy Magaya"
FN_SHORT = "Kuda Magaya"

INTRO = (
    "I am Kuda Magaya of Magaya Advisory, an independent firm in Harare. "
    "I advise on finance and accounting matters as a consultant. I also take "
    "speaking engagements, and I make the material from those talks available "
    "offline and online."
)
RESOURCES_HREF = "../resources/"

OFFERS = [
    (
        "01",
        "Finance advisory",
        "Practical guidance on finance matters, so the figures that guide the business are clear and well considered.",
    ),
    (
        "02",
        "Accounting advisory",
        "Support with accounting matters, from daily questions to the records and reports the business relies on.",
    ),
    (
        "03",
        "Speaking engagements",
        "Talks for professional audiences, prepared for the room and followed by material that can be used afterwards.",
    ),
    (
        "04",
        "Talks and resources",
        "Material from speaking engagements, available to read online or to take away.",
        "../resources/",
        "View resources",
    ),
]

INTERESTS = [
    "Finance advisory",
    "Accounting advisory",
    "Speaking engagements",
    "Talks and resources",
    "A general conversation",
]

VCARD = """BEGIN:VCARD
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
"""


def wa_href():
    from urllib.parse import quote
    return f"https://wa.me/{WA_NUMBER}?text={quote(WA_TEXT)}"


def mailto_href():
    from urllib.parse import quote
    subject = "Hello Kuda, we met at Eclipse Connections"
    body = (
        "Hello Kuda,\n\n"
        "We met at Eclipse Connections. I would like to stay in touch.\n"
    )
    return f"mailto:{EMAIL}?subject={quote(subject)}&body={quote(body)}"


def intro_html():
    phrase = "offline and online"
    before, after = INTRO.split(phrase, 1)
    return (
        f"{E(before)}<a href=\"{E(RESOURCES_HREF)}\">{E(phrase)}</a>{E(after)}"
    )


def head(theme, variant):
    from build import theme_body_class, icon_links
    folder = "kuda/" if variant == "a" else "kuda-b/"
    url = SITE + folder
    body_cls = theme_body_class(theme, "kuda-page", f"kuda-{variant}")
    title = "Kuda Magaya | Magaya Advisory"
    desc = (
        "Kuda Magaya of Magaya Advisory. Get in touch by WhatsApp or email, "
        "save a contact card, subscribe to the firm brief, or request a follow up meeting."
    )
    noindex = ""
    if variant != "a":
        noindex = '<meta name="robots" content="noindex, nofollow">\n'
    return f"""<!DOCTYPE html>
<html lang="en-ZW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
{noindex}<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#093029">
<meta property="og:type" content="profile">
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
{icon_links("../")}<link rel="preload" href="../assets/fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/css/styles.css">
<link rel="stylesheet" href="../assets/css/kuda.css">
</head>
<body class="{body_cls}">
<a class="skip-link" href="#main">Skip to content</a>
"""


def header():
    return """<header class="kuda-head">
  <div class="kuda-shell">
    <a href="../index.html" aria-label="Magaya Advisory home">
      <!-- Locked v2 logo: No Tagline Transparent KEEP (mint lockup, used on emerald only). Do not edit. -->
      <img src="../assets/img/logo-no-tagline-mint.png" width="200" height="64" alt="Magaya Advisory">
    </a>
  </div>
</header>
<main id="main">
"""


def hero():
    return f"""<section class="kuda-hero" aria-labelledby="kuda-name">
  <div class="kuda-shell">
    <div class="kuda-photo">
      <picture>
        <source type="image/webp" srcset="../assets/img/kuda-magaya-portrait.webp">
        <img src="../assets/img/kuda-magaya-portrait.jpg" width="600" height="600" alt="Kuda Magaya">
      </picture>
    </div>
    <p class="eyebrow">Magaya Advisory</p>
    <h1 class="display" id="kuda-name">{E(FN_SHORT)}</h1>
    <p class="kuda-legal-name">{E(FN_FULL)}</p>
    <div class="kuda-btn-stack kuda-hero-actions">
      <a class="btn btn-gold" href="{wa_href()}" rel="noopener">WhatsApp</a>
      <a class="btn btn-outline" href="{mailto_href()}">Email</a>
      <a class="btn btn-outline" href="kuda-magaya.vcf">Save contact</a>
    </div>
    <a class="kuda-soft-link" href="{LINKEDIN}" rel="noopener">LinkedIn</a>
    <p class="lead">{intro_html()}</p>
  </div>
</section>
"""


def offers():
    items = []
    for entry in OFFERS:
        num, title, text, *rest = entry
        link = ""
        if len(rest) == 2:
            href, label = rest
            link = f'<p class="kuda-offer-link"><a href="{E(href)}">{E(label)}</a></p>'
        items.append(
            f'<li><span class="num">{num}</span><h3>{E(title)}</h3><p>{E(text)}</p>{link}</li>'
        )
    items = "".join(items)
    return f"""<section class="kuda-offers" aria-labelledby="offers-title">
  <div class="kuda-shell">
    <h2 class="h2" id="offers-title">What I offer</h2>
    <ol>{items}</ol>
  </div>
</section>
"""


def actions():
    return f"""<section class="kuda-actions" aria-labelledby="actions-title">
  <div class="kuda-shell">
    <h2 class="h2" id="actions-title">Get in touch</h2>
    <div class="kuda-btn-stack">
      <a class="btn btn-gold" href="{wa_href()}" rel="noopener">WhatsApp</a>
      <a class="btn btn-outline" href="{mailto_href()}">Email</a>
      <a class="btn btn-outline" href="kuda-magaya.vcf">Save contact</a>
    </div>
    <a class="kuda-soft-link" href="{LINKEDIN}" rel="noopener">LinkedIn</a>
  </div>
</section>
"""


def subscribe():
    return f"""<section class="kuda-subscribe" aria-labelledby="sub-title">
  <div class="kuda-shell">
    <h2 class="h2" id="sub-title">The weekly brief</h2>
    <p class="kuda-section-lead">Short articles on technology, finance, accounting and law, sent to your inbox.</p>
    <form action="{SUBSTACK}subscribe" method="get" target="_blank" rel="noopener">
      <label class="visually-hidden" for="kuda-sub-email">Your email address</label>
      <input id="kuda-sub-email" type="email" name="email" placeholder="Your email address" required autocomplete="email">
      <button class="btn btn-gold" type="submit">Subscribe</button>
    </form>
    <p class="kuda-sub-alt"><a href="{SUBSTACK}subscribe" rel="noopener">Open the subscribe page</a></p>
  </div>
</section>
"""


def follow_up(variant):
    ret = "kuda" if variant == "a" else "kuda-b"
    opts = "".join(f'<option value="{E(item)}">{E(item)}</option>' for item in INTERESTS)
    return f"""<section class="kuda-form-block" id="follow-up" aria-labelledby="follow-title">
  <div class="kuda-shell">
    <h2 class="h2" id="follow-title">Request a follow up meeting</h2>
    <p class="kuda-section-lead">Leave your details and the event where we met. I will come back to you.</p>
    <div class="kuda-alert" id="kuda-sent" hidden>Thank you. Your request has been sent. We will be in touch.</div>
    <div class="kuda-alert" id="kuda-error" hidden>The request could not be sent. Please try again or use WhatsApp or email.</div>
    <form class="kuda-form" id="kuda-form" action="/kuda/lead.php" method="post">
      <input type="hidden" name="return" value="{ret}">
      <input type="hidden" name="utm_source" id="utm_source" value="">
      <div class="field hp visually-hidden" aria-hidden="true">
        <label for="website">Website</label>
        <input id="website" type="text" name="website" tabindex="-1" autocomplete="off">
      </div>
      <div class="field">
        <label for="name">Name</label>
        <input id="name" type="text" name="name" required maxlength="400" autocomplete="name">
      </div>
      <div class="field">
        <label for="email">Email</label>
        <input id="email" type="email" name="email" required maxlength="400" autocomplete="email">
      </div>
      <div class="field">
        <label for="phone">Phone or WhatsApp</label>
        <input id="phone" type="tel" name="phone" required maxlength="400" autocomplete="tel">
      </div>
      <div class="field">
        <label for="company">Company</label>
        <input id="company" type="text" name="company" maxlength="400" autocomplete="organization">
      </div>
      <div class="field">
        <label for="interest">Interest</label>
        <select id="interest" name="interest" required>
          <option value="" selected disabled>Please select</option>
          {opts}
        </select>
      </div>
      <div class="field">
        <label for="event">Event met at</label>
        <input id="event" type="text" name="event" required maxlength="400" value="{E(EVENT_DEFAULT)}">
      </div>
      <button class="btn btn-gold" type="submit">Send request</button>
      <p class="kuda-form-note">Your details are sent to Magaya Advisory and are not published.</p>
    </form>
  </div>
</section>
"""


SCRIPT = """<script>
(function () {
  var params = new URLSearchParams(window.location.search);
  var sent = document.getElementById('kuda-sent');
  var err = document.getElementById('kuda-error');
  var form = document.getElementById('kuda-form');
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


def footer():
    return f"""</main>
<footer class="kuda-foot">
  <div class="kuda-shell">
    <p>&copy; <span id="year">2026</span> Magaya Advisory. Westgate, Harare.</p>
    <ul>
      <li><a href="../index.html">Home</a></li>
      <li><a href="../events.html">Events</a></li>
      <li><a href="../resources/">Resources</a></li>
      <li><a href="../privacy.html">Privacy</a></li>
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
  </div>
</footer>
{SCRIPT}
</body>
</html>
"""


def page_kuda(theme, variant="a"):
    return (
        head(theme, variant)
        + header()
        + hero()
        + offers()
        + subscribe()
        + follow_up(variant)
        + footer()
    )


def write_pages(option_dir, theme):
    for variant, folder in (("a", "kuda"), ("b", "kuda-b")):
        dest = os.path.join(option_dir, folder)
        os.makedirs(dest, exist_ok=True)
        with open(os.path.join(dest, "index.html"), "w", encoding="utf-8") as f:
            f.write(page_kuda(theme, variant))
        with open(os.path.join(dest, "kuda-magaya.vcf"), "w", encoding="utf-8", newline="\r\n") as f:
            f.write(VCARD)
        print("wrote", dest)
