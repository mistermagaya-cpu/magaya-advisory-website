/* Magaya Advisory | Motion Direction Pattern led | v1
   Isolated KEEP motion for the generated site. Transform and opacity only.
   Logos are never tweened. Content is visible without JavaScript.
   prefers-reduced-motion shows final states and does not inject pattern layers. */
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.documentElement.classList.toggle("reduce-motion", reduce);

  if (reduce || typeof gsap === "undefined") {
    document.documentElement.classList.add("motion-ready");
    return;
  }

  gsap.registerPlugin(ScrollTrigger, SplitText, DrawSVGPlugin);

  var EASE = "power2.out";
  var EASE3 = "power3.out";

  function readyFonts(cb) {
    var done = false;
    function run() {
      if (done) return;
      done = true;
      cb();
    }
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(run, run);
    else run();
    setTimeout(run, 2000);
  }

  function isLogo(el) {
    if (!el || !el.closest) return false;
    if (el.closest(".nav-logo, .footer-logo, .lp-logo")) return true;
    if (el.tagName === "IMG" && /Magaya Advisory/i.test(el.getAttribute("alt") || "")) return true;
    return false;
  }

  function markRevealed(targets) {
    gsap.utils.toArray(targets).forEach(function (el) {
      if (el && el.classList) el.classList.add("is-revealed");
    });
  }

  function reveal(targets, vars) {
    vars = vars || {};
    var list = gsap.utils.toArray(targets).filter(function (el) { return el && !isLogo(el); });
    if (!list.length) return;
    var fromY = vars.y == null ? 28 : vars.y;
    var tweenVars = {
      y: 0,
      opacity: 1,
      duration: vars.duration == null ? 0.9 : vars.duration,
      ease: vars.ease || EASE,
      stagger: vars.stagger || 0,
      delay: vars.delay || 0,
      onComplete: function () { markRevealed(this.targets()); }
    };
    if (vars.scrollTrigger) tweenVars.scrollTrigger = vars.scrollTrigger;
    return gsap.fromTo(list, { y: fromY, opacity: 0 }, tweenVars);
  }

  function revealIf(selector, vars) {
    if (!document.querySelector(selector)) return;
    return reveal(selector, vars);
  }

  function onScroll(trigger, start) {
    return { trigger: trigger, start: start || "top 85%", once: true };
  }

  function splitTitle(el, type) {
    if (!el || isLogo(el)) return null;
    var vars = { type: type || "lines", aria: "auto", linesClass: "split-line" };
    var split = SplitText.create(el, vars);
    gsap.set(el, { opacity: 1 });
    el.classList.add("is-revealed");
    return split;
  }

  function drawRule(rule, trigger) {
    if (!rule) return;
    gsap.set(rule, { opacity: 1, drawSVG: "0%" });
    if (rule.ownerSVGElement) rule.ownerSVGElement.classList.add("is-revealed");
    gsap.fromTo(rule, { drawSVG: "0%" }, {
      drawSVG: "100%",
      duration: 0.8,
      ease: EASE,
      scrollTrigger: onScroll(trigger || rule, "top 88%")
    });
  }

  function makeRule() {
    var svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("class", "title-rule");
    svg.setAttribute("width", "160");
    svg.setAttribute("height", "4");
    svg.setAttribute("viewBox", "0 0 160 4");
    svg.setAttribute("fill", "none");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("focusable", "false");
    var line = document.createElementNS("http://www.w3.org/2000/svg", "line");
    line.setAttribute("x1", "0");
    line.setAttribute("y1", "2");
    line.setAttribute("x2", "160");
    line.setAttribute("y2", "2");
    line.setAttribute("stroke", "#BCA757");
    line.setAttribute("stroke-width", "2");
    svg.appendChild(line);
    return svg;
  }

  function injectTitleRules() {
    var headings = document.querySelectorAll(".section-head h2, .book-copy h2, .trust .label h2");
    headings.forEach(function (h) {
      if (h.parentNode && h.parentNode.querySelector(":scope > .title-rule")) return;
      h.insertAdjacentElement("afterend", makeRule());
    });
    var whyEyebrow = document.querySelector(".why-top > .eyebrow");
    if (whyEyebrow && !whyEyebrow.parentNode.querySelector(".why-intro, :scope > .title-rule")) {
      var wrap = document.createElement("div");
      wrap.className = "why-intro";
      whyEyebrow.parentNode.insertBefore(wrap, whyEyebrow);
      wrap.appendChild(whyEyebrow);
      wrap.appendChild(makeRule());
    }
  }

  function shouldPattern(el) {
    var theme2 = document.body.classList.contains("theme-2");
    if (el.classList.contains("pattern-band")) return theme2;
    if (el.classList.contains("site-header") || el.classList.contains("why")) return theme2;
    if (el.classList.contains("hero-panel") && el.classList.contains("pattern")) {
      return !document.body.classList.contains("theme-3");
    }
    if (el.classList.contains("book-form") && el.classList.contains("pattern")) {
      return theme2;
    }
    return false;
  }

  function setupPatternLayers() {
    var hosts = [];
    var header = document.querySelector(".site-header");
    var heroPanel = document.querySelector(".hero-panel");
    var why = document.querySelector(".why");
    var bookForm = document.querySelector(".book-form");
    if (header) hosts.push(header);
    if (heroPanel) hosts.push(heroPanel);
    if (why) hosts.push(why);
    if (bookForm) hosts.push(bookForm);
    document.querySelectorAll(".pattern-band").forEach(function (b) { hosts.push(b); });
    hosts = hosts.filter(shouldPattern);

    hosts.forEach(function (host) {
      if (host.querySelector(".pattern-parallax")) return;
      var isHeader = host.classList.contains("site-header");
      if (!isHeader) host.classList.add("pattern-host");
      var wrap = document.createElement("div");
      wrap.className = "pattern-parallax";
      wrap.setAttribute("aria-hidden", "true");
      var drift = document.createElement("div");
      drift.className = "pattern-drift";
      wrap.appendChild(drift);
      if (isHeader) {
        var clip = document.createElement("div");
        clip.className = "header-pattern-clip";
        clip.setAttribute("aria-hidden", "true");
        clip.appendChild(wrap);
        host.insertBefore(clip, host.firstChild);
      } else {
        host.insertBefore(wrap, host.firstChild);
      }
    });
    if (hosts.length) document.documentElement.classList.add("pattern-layers-on");
    return hosts;
  }

  function animatePatterns(hosts) {
    hosts.forEach(function (host) {
      var wrap = host.querySelector(".pattern-parallax");
      var drift = host.querySelector(".pattern-drift");
      if (!wrap || !drift) return;
      var tile = host.classList.contains("pattern-band") && window.innerWidth <= 640 ? 56 : 96;
      gsap.to(drift, { x: tile, y: tile, duration: 28, ease: "none", repeat: -1 });
      gsap.to(drift, { opacity: 0.78, duration: 3.6, ease: "power1.inOut", yoyo: true, repeat: -1 });
      gsap.to(wrap, {
        y: host.classList.contains("pattern-band") ? 18 : 28,
        ease: "none",
        scrollTrigger: {
          trigger: host,
          start: "top bottom",
          end: "bottom top",
          scrub: 0.7
        }
      });
    });
  }

  readyFonts(function () {
    injectTitleRules();

    var heroTitle = document.querySelector("#hero-title, h1.display, #page-title, .lp-hero h1, #lp-name");
    if (heroTitle && !isLogo(heroTitle)) {
      heroTitle.classList.add("split-title");
      var heroSplit = splitTitle(heroTitle, "lines");
      var lines = heroSplit && heroSplit.lines ? heroSplit.lines : [];
      var tl = gsap.timeline({ defaults: { ease: EASE } });
      if (document.querySelector(".hero-copy .eyebrow")) {
        tl.add(reveal(".hero-copy .eyebrow", { y: 20, duration: 0.7 }), 0);
      }
      if (document.querySelector(".lp-eyebrow")) {
        tl.add(reveal(".lp-eyebrow", { y: 20, duration: 0.7 }), 0);
      }
      if (lines.length) {
        tl.fromTo(lines,
          { y: 28, opacity: 0 },
          { y: 0, opacity: 1, duration: 1.0, stagger: 0.12, ease: EASE, onComplete: function () { markRevealed(this.targets()); } },
          0.18
        );
      } else {
        tl.add(reveal(heroTitle, { y: 28, duration: 1.0 }), 0.18);
      }
      tl.add(reveal(".hero-copy .lead, .lp-intro", { y: 20, duration: 0.85 }), "-=0.5");
      tl.add(reveal(".hero-copy .btn-row, .lp-actions, .lp-scroll", { y: 16, duration: 0.7 }), "-=0.45");
    } else {
      revealIf(".hero-copy .eyebrow, .lp-eyebrow", { y: 20, duration: 0.7 });
      revealIf(".hero-copy .lead, .lp-intro", { y: 20, duration: 0.85, delay: 0.15 });
      revealIf(".hero-copy .btn-row, .lp-actions", { y: 16, duration: 0.7, delay: 0.3 });
    }

    revealIf(".hero-panel .eyebrow", { y: 20, duration: 0.7, delay: 0.2 });
    revealIf(".index-list li", { y: 22, duration: 0.8, stagger: 0.1, delay: 0.32 });
    revealIf(".hero-panel .tagline", { y: 16, duration: 0.7, delay: 0.7 });
    revealIf(".lp-visual", { y: 24, duration: 1.0, delay: 0.25 });

    document.querySelectorAll(".title-rule").forEach(function (svg) {
      var line = svg.querySelector("line");
      var trigger = svg.closest(".section-head, .why-top, .why-intro, .label, .book-copy") || svg;
      drawRule(line, trigger);
    });

    document.querySelectorAll(".section-head h2, .book-copy h2, .trust .label h2, .why .statement, .lp-section h2, .lp-head-row h2").forEach(function (el) {
      if (el === heroTitle) return;
      el.classList.add("split-title");
      var split = splitTitle(el, "lines");
      var bits = split && split.lines && split.lines.length ? split.lines : [el];
      gsap.fromTo(bits,
        { y: 24, opacity: 0 },
        {
          y: 0,
          opacity: 1,
          duration: 0.9,
          stagger: 0.1,
          ease: EASE,
          onComplete: function () { markRevealed(this.targets()); },
          scrollTrigger: onScroll(el, "top 85%")
        }
      );
    });

    document.querySelectorAll(".section-head .intro").forEach(function (intro) {
      reveal(intro, { y: 20, duration: 0.85, scrollTrigger: onScroll(intro) });
    });

    gsap.utils.toArray(".practice-row").forEach(function (row) {
      reveal(row, { y: 28, duration: 0.95, scrollTrigger: onScroll(row, "top 88%") });
    });

    revealIf(".why .statement", { y: 28, duration: 1.05, ease: EASE3, scrollTrigger: onScroll(".why-top", "top 80%") });
    revealIf(".why .attrib", { y: 16, duration: 0.7, scrollTrigger: onScroll(".why .attrib", "top 90%") });
    revealIf(".pillar", { y: 24, duration: 0.9, stagger: 0.12, scrollTrigger: onScroll(".pillars", "top 85%") });

    revealIf(".trust .label", { y: 20, duration: 0.8, scrollTrigger: onScroll(".trust", "top 85%") });
    revealIf(".trust-logos li", { y: 18, duration: 0.85, stagger: 0.1, scrollTrigger: onScroll(".trust-logos", "top 88%") });

    revealIf(".featured", { y: 28, duration: 1.0, scrollTrigger: onScroll(".featured", "top 85%") });
    revealIf(".article", { y: 22, duration: 0.85, stagger: 0.12, scrollTrigger: onScroll(".side", "top 85%") });
    revealIf(".subscribe", { y: 22, duration: 0.9, scrollTrigger: onScroll(".subscribe", "top 88%") });

    revealIf(".book-copy .eyebrow", { y: 16, duration: 0.7, scrollTrigger: onScroll(".book-copy") });
    revealIf(".book-copy .lead", { y: 20, duration: 0.85, scrollTrigger: onScroll(".book-copy .lead") });
    revealIf(".book-copy .contact-lines", { y: 18, duration: 0.8, scrollTrigger: onScroll(".book-copy .contact-lines") });
    revealIf(".book-form", { y: 24, duration: 1.0, scrollTrigger: onScroll(".book-form", "top 85%") });

    revealIf(".event-item", { y: 24, duration: 0.9, stagger: 0.1, scrollTrigger: onScroll(".events-groups, .event-item", "top 88%") });
    revealIf(".events-group-head", { y: 20, duration: 0.85, stagger: 0.1, scrollTrigger: onScroll(".events-group-head", "top 88%") });
    revealIf(".resource-item", { y: 24, duration: 0.9, stagger: 0.1, scrollTrigger: onScroll(".resource-item", "top 88%") });

    revealIf(".lp-head-row", { y: 20, duration: 0.85, scrollTrigger: onScroll(".lp-head-row", "top 85%") });
    revealIf(".lp-offers-grid li", { y: 24, duration: 0.9, stagger: 0.1, scrollTrigger: onScroll(".lp-offers-grid", "top 88%") });
    revealIf(".lp-subscribe form, .lp-sub-alt", { y: 20, duration: 0.85, scrollTrigger: onScroll(".lp-subscribe", "top 88%") });
    revealIf(".lp-contact-copy", { y: 22, duration: 0.9, scrollTrigger: onScroll(".lp-contact", "top 85%") });
    revealIf(".lp-details", { y: 20, duration: 0.85, scrollTrigger: onScroll(".lp-details", "top 88%") });
    revealIf(".lp-form-wrap", { y: 24, duration: 1.0, scrollTrigger: onScroll(".lp-form-wrap", "top 85%") });

    revealIf(".footer-cols", { y: 20, duration: 0.9, scrollTrigger: onScroll(".site-footer", "top 90%") });
    revealIf(".footer-bottom, .lp-foot", { y: 12, duration: 0.7, scrollTrigger: onScroll(".footer-bottom, .lp-foot", "top 95%") });

    animatePatterns(setupPatternLayers());

    document.documentElement.classList.add("motion-ready");
    ScrollTrigger.refresh();
  });
})();
