"""Events and Highlights page for Magaya Advisory.

Add a new entry to events.json, then run build.py. Required fields:
type (Speaking, Attending, or Spotlight), title, host, start, end, venue,
member, summary, image, image_alt. Optional: series, link.

start and end are ISO datetimes with an offset, for example
2026-11-25T10:00:00+02:00 (Harare time). The page groups entries as
Upcoming or Past from those times, and the page script repeats the
split in the browser so a rebuild is not needed at the end of an event.

The KEEP layout is the timeline list at events.html, linked from the nav,
footer and sitemap.
"""
from __future__ import annotations

import json
import os
from datetime import datetime
from zoneinfo import ZoneInfo
from html import escape as E

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, "events.json")
HARARE = ZoneInfo("Africa/Harare")
TYPES = ("Speaking", "Attending", "Spotlight")

EMPTY = {
    "upcoming": {
        "All": "No upcoming events to show.",
        "Speaking": "No upcoming speaking engagements to show.",
        "Attending": "No upcoming conferences are listed yet.",
        "Spotlight": "No upcoming spotlights are listed yet.",
    },
    "past": {
        "All": "No past events are listed yet.",
        "Speaking": "No past speaking engagements are listed yet.",
        "Attending": "No past conferences are listed yet.",
        "Spotlight": "No past spotlights are listed yet.",
    },
}


def load_events():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    events = []
    for ev in data.get("events", []):
        typ = ev.get("type")
        if typ not in TYPES:
            print("skipping event with unknown type:", ev.get("id") or ev.get("title"))
            continue
        ev = dict(ev)
        ev["start_dt"] = datetime.fromisoformat(ev["start"]).astimezone(HARARE)
        ev["end_dt"] = datetime.fromisoformat(ev["end"]).astimezone(HARARE)
        events.append(ev)
    events.sort(key=lambda e: e["start_dt"])
    return events


def when(ev, now=None):
    now = now or datetime.now(HARARE)
    return "upcoming" if ev["end_dt"] >= now else "past"


def format_parts(ev):
    start, end = ev["start_dt"], ev["end_dt"]
    return {
        "weekday": start.strftime("%A"),
        "day": f"{start.day} {start.strftime('%B %Y')}",
        "time": f"{start.strftime('%H:%M')} to {end.strftime('%H:%M')}",
        "display": (
            f"{start.strftime('%A')} {start.day} {start.strftime('%B %Y')}, "
            f"{start.strftime('%H:%M')} to {end.strftime('%H:%M')}, Harare time"
        ),
    }


def render_event(ev):
    d = format_parts(ev)
    typ = E(ev["type"])
    title = E(ev["title"])
    host = E(ev.get("host") or "")
    series = E(ev.get("series") or "")
    venue = E(ev.get("venue") or "")
    member = E(ev.get("member") or "")
    summary = E(ev.get("summary") or "")
    image = E(ev.get("image") or "")
    alt = E(ev.get("image_alt") or ev["title"])
    link = ev.get("link") or ""
    media = ""
    if image:
        media = (
            f'<figure class="event-media">'
            f'<img src="{image}" alt="{alt}" width="1600" height="900" loading="lazy">'
            f"</figure>"
        )
    else:
        media = (
            f'<figure class="event-media pattern" aria-hidden="true">'
            f'<span class="event-type on-dark" style="padding:24px">{typ}</span>'
            f"</figure>"
        )
    series_html = f'<p class="event-series">{series}</p>' if series else ""
    host_html = f'<p class="event-host">{host}</p>' if host else ""
    venue_html = f'<p class="event-venue">{venue}</p>' if venue else ""
    member_html = f'<p class="event-member">{member}</p>' if member else ""
    summary_html = f'<p class="event-summary">{summary}</p>' if summary else ""
    link_html = ""
    if link:
        link_html = (
            f'<a class="event-link" href="{E(link)}" rel="noopener">'
            f"Event details &rsaquo;</a>"
        )
    return f"""<article class="event-item" data-event data-type="{typ}" data-end="{E(ev['end'])}" data-start="{E(ev['start'])}">
  {media}
  <div class="event-date">
    <p class="event-weekday">{E(d['weekday'])}</p>
    <p class="event-day">{E(d['day'])}</p>
    <p class="event-time">{E(d['time'])}, Harare time</p>
  </div>
  <div class="event-body">
    <p class="event-type">{typ}</p>
    <h4 class="event-title">{title}</h4>
    {host_html}{series_html}{venue_html}{member_html}{summary_html}{link_html}
  </div>
</article>
"""


def render_group(name, label, lead, items, now_filter="All"):
    cards = "".join(render_event(ev) for ev in items)
    empty_hidden = " hidden" if items else ""
    empty_text = EMPTY[name][now_filter]
    return f"""<section class="events-group" id="{name}" data-group="{name}" aria-labelledby="{name}-title">
  <div class="events-group-head">
    <h3 class="h3" id="{name}-title">{label}</h3>
    <p class="events-group-lead">{lead}</p>
  </div>
  <div class="events-items" data-count="{len(items)}">{cards}</div>
  <p class="events-empty"{empty_hidden}>{empty_text}</p>
</section>
"""


def filters():
    chips = []
    for label in ("All",) + TYPES:
        pressed = "true" if label == "All" else "false"
        chips.append(
            f'<button class="events-chip" type="button" data-filter="{label}" '
            f'aria-pressed="{pressed}">{label}</button>'
        )
    return (
        '<div class="events-filters" role="group" aria-label="Filter events by type">'
        + "".join(chips)
        + "</div>"
    )


SCRIPT = r"""
<script>
(function () {
  var root = document.querySelector("[data-events-root]");
  if (!root) return;
  var chips = root.querySelectorAll("[data-filter]");
  var items = Array.prototype.slice.call(root.querySelectorAll("[data-event]"));
  var now = Date.now();
  var empty = {
    upcoming: {
      All: "No upcoming events to show.",
      Speaking: "No upcoming speaking engagements to show.",
      Attending: "No upcoming conferences are listed yet.",
      Spotlight: "No upcoming spotlights are listed yet."
    },
    past: {
      All: "No past events are listed yet.",
      Speaking: "No past speaking engagements are listed yet.",
      Attending: "No past conferences are listed yet.",
      Spotlight: "No past spotlights are listed yet."
    }
  };
  function groupOf(el) {
    var end = Date.parse(el.getAttribute("data-end"));
    return isNaN(end) || end >= now ? "upcoming" : "past";
  }
  function place() {
    items.forEach(function (el) {
      var g = root.querySelector('[data-group="' + groupOf(el) + '"] .events-items');
      if (g && el.parentNode !== g) g.appendChild(el);
    });
  }
  function apply(filter) {
    items.forEach(function (el) {
      var show = filter === "All" || el.getAttribute("data-type") === filter;
      if (show) el.removeAttribute("hidden");
      else el.setAttribute("hidden", "");
    });
    ["upcoming", "past"].forEach(function (name) {
      var group = root.querySelector('[data-group="' + name + '"]');
      if (!group) return;
      var box = group.querySelector(".events-items");
      var visible = group.querySelectorAll("[data-event]:not([hidden])").length;
      if (box) box.setAttribute("data-count", String(visible));
      var msg = group.querySelector(".events-empty");
      if (msg) {
        msg.textContent = (empty[name] && empty[name][filter]) || empty[name].All;
        if (visible > 0) msg.setAttribute("hidden", "");
        else msg.removeAttribute("hidden");
      }
    });
  }
  place();
  var current = "All";
  chips.forEach(function (btn) {
    btn.addEventListener("click", function () {
      current = btn.getAttribute("data-filter");
      chips.forEach(function (c) {
        c.setAttribute("aria-pressed", c === btn ? "true" : "false");
      });
      apply(current);
    });
  });
  apply(current);
})();
</script>
"""


def hero(b):
    rows = [("01", "Speaking", None), ("02", "Attending", None), ("03", "Spotlight", None)]
    return f"""<section class="hero-split page" aria-labelledby="page-title">
  <div class="hero-copy">
    <p class="breadcrumb"><a href="index.html">Home</a> &rsaquo; Events</p>
    <p class="eyebrow">Events</p>
    <h1 class="display" id="page-title">Events and Highlights.</h1>
    <p class="lead">Speaking engagements, conferences the firm is attending, and highlights of work by our members.</p>
    <div class="btn-row"><a class="btn btn-primary" href="#upcoming">View upcoming events</a><a class="btn btn-outline" href="contact.html#book">Book a consultation</a></div>
  </div>
  <div class="hero-panel pattern on-dark">
    <p class="eyebrow">What you will find</p>
    {b.index_list(rows, compact=True, links=False)}
    <p class="tagline">{b.POSITIONING_LINE}</p>
  </div>
</section>
"""


def listing():
    events = load_events()
    upcoming = [e for e in events if when(e) == "upcoming"]
    past = [e for e in events if when(e) == "past"]
    # Upcoming soonest first; past most recent first.
    upcoming.sort(key=lambda e: e["start_dt"])
    past.sort(key=lambda e: e["start_dt"], reverse=True)
    groups = (
        render_group("upcoming", "Upcoming", "Engagements that have not yet taken place.", upcoming)
        + render_group("past", "Past", "A record of speaking, conferences and member highlights.", past)
    )
    return f"""<section class="section events-page" data-events-root aria-labelledby="events-title">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="eyebrow">Diary</p>
        <h2 class="h2" id="events-title">Upcoming and past events</h2>
      </div>
      <p class="intro">Filter by type to see speaking engagements, conferences the firm is attending, and member spotlights.</p>
    </div>
    {filters()}
    <div class="events-groups events-layout-a">
      {groups}
    </div>
  </div>
</section>
{SCRIPT}
"""


def page_events(theme):
    """Return the full HTML for the Events and Highlights page."""
    import build as b

    path = "events.html"
    title = "Events and Highlights | Magaya Advisory"
    desc = (
        "Speaking engagements, conferences Magaya Advisory is attending, "
        "and highlights of work by our members."
    )
    head = b.head(title, desc, path, theme)
    extra_css = '<link rel="stylesheet" href="assets/css/events.css">\n'
    head = head.replace(
        '<link rel="stylesheet" href="assets/css/styles.css">\n',
        '<link rel="stylesheet" href="assets/css/styles.css">\n' + extra_css,
        1,
    )
    nav = b.nav("events.html")
    body = listing()
    cta = b.cta_band(
        "Planning an event or want to involve the firm? Speak to an adviser in confidence."
    )
    return head + nav + hero(b) + b.BAND + body + b.BAND_GOLD + cta + b.footer()
