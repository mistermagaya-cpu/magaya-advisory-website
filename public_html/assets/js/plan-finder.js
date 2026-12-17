/* Magaya Advisory | Plan Finder script | v1 (local preview only)
   Vanilla JavaScript port of the Plan Finder pricing table. No timers, no autoplay, no network requests. */
(function () {
  "use strict";
  var TIER_KEY = "maPlanFinderTier";

  function store(tier) { try { if (tier) { sessionStorage.setItem(TIER_KEY, tier); } else { sessionStorage.removeItem(TIER_KEY); } } catch (e) {} }
  function recall() { try { return sessionStorage.getItem(TIER_KEY); } catch (e) { return null; } }

  // Contact page: note the IT tier chosen in the Plan Finder in the message field, if it is empty.
  function noteTierOnContact() {
    var form = document.querySelector('form select[name="practice"]');
    var msg = document.getElementById("f-msg");
    if (!form || !msg) { return; }
    var tier = recall();
    if (!tier) { return; }
    if (!msg.value) { msg.value = "Pricing assessment request for: " + tier + "."; }
    store(null);
  }

  function initFinder(root) {
    var status = root.querySelector("[data-pf-status]");
    var sub = root.querySelector("[data-pf-sub]");
    var clear = root.querySelector("[data-pf-clear]");
    var panels = Array.prototype.slice.call(root.querySelectorAll(".pf-panel"));
    var toggles = Array.prototype.slice.call(root.querySelectorAll("[data-pf-toggle]"));
    var SUB_IDLE = sub.textContent;
    var SUB_NONE = "Your selections require a tailored scope confirmed after assessment.";

    function active() {
      for (var i = 0; i < panels.length; i++) { if (!panels[i].hidden) { return panels[i]; } }
      return panels[0];
    }
    function data(panel) { return JSON.parse(panel.querySelector("[data-pf-data]").textContent); }
    function selected(panel) {
      return Array.prototype.slice.call(panel.querySelectorAll(".pf-check:checked")).map(function (c) { return c.getAttribute("data-pf-need"); });
    }
    function includes(d, fid, pid) { var f = d.features[fid]; return !!f && f[pid] === true; }

    function placeSpotlight(panel, planId) {
      var spot = panel.querySelector("[data-plan-spotlight]");
      var stage = panel.querySelector(".pf-stage");
      if (!planId) { spot.hidden = true; return; }
      var th = panel.querySelector('.pf-th-plan[data-pf-plan="' + planId + '"]');
      if (!th) { spot.hidden = true; return; }
      var sr = stage.getBoundingClientRect(), tr = th.getBoundingClientRect();
      spot.hidden = false;
      spot.style.left = (tr.left - sr.left) + "px";
      spot.style.width = tr.width + "px";
    }

    function render(panel, animate) {
      var d = data(panel);
      var needs = selected(panel);
      var best = null;
      if (needs.length) {
        d.plans.forEach(function (p) {
          if (!isFinite(p.sort) || p.sort < 0) { return; }
          var ok = needs.every(function (id) { return includes(d, id, p.id); });
          if (ok && (!best || p.sort < best.sort)) { best = p; }
        });
      }
      var rec = best ? best.id : null;
      panel.querySelectorAll(".pf-row").forEach(function (row) {
        var fid = row.getAttribute("data-pf-feature");
        var on = needs.indexOf(fid) !== -1;
        row.classList.toggle("is-selected", on);
        row.querySelectorAll(".pf-cell").forEach(function (cell) {
          var yes = includes(d, fid, cell.getAttribute("data-pf-plan"));
          cell.classList.toggle("is-dim", on && !yes);
        });
      });
      panel.querySelectorAll(".pf-th-plan").forEach(function (th) {
        var on = th.getAttribute("data-pf-plan") === rec;
        th.querySelector("[data-pf-best]").hidden = !on;
        th.classList.toggle("is-best", on);
      });
      panel.querySelectorAll(".pf-foot-cell").forEach(function (td) {
        td.classList.toggle("is-best", td.getAttribute("data-pf-plan") === rec);
      });
      if (animate && rec) {
        needs.forEach(function (fid) {
          var cell = panel.querySelector('.pf-cell[data-pf-need="' + fid + '"][data-pf-plan="' + rec + '"]');
          if (cell) { cell.classList.remove("is-confirm"); void cell.offsetWidth; cell.classList.add("is-confirm"); }
        });
      }
      placeSpotlight(panel, rec);
      var n = needs.length;
      if (n === 0) {
        status.textContent = "Select your requirements";
        sub.textContent = SUB_IDLE;
      } else if (best) {
        status.textContent = best.name + " covers all " + n + " " + (n === 1 ? "requirement" : "requirements") + " \u00B7 " + best.price + " " + best.interval;
        sub.textContent = SUB_IDLE;
      } else {
        status.textContent = "Request a custom assessment";
        sub.textContent = SUB_NONE;
      }
      clear.disabled = n === 0;
      panel.querySelector("[data-pf-count]").textContent = n + " selected";
      if (animate && rec && window.innerWidth < 900) {
        var sc = panel.querySelector("[data-pf-scroll]");
        var th = panel.querySelector('.pf-th-plan[data-pf-plan="' + rec + '"]');
        var req = panel.querySelector(".pf-th-req");
        if (sc && th && req) {
          var target = th.offsetLeft - req.offsetWidth;
          var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
          sc.scrollTo({ left: Math.max(0, target), behavior: reduce ? "auto" : "smooth" });
        }
      }
      root.setAttribute("data-pf-selected", String(n));
      root.setAttribute("data-pf-recommended", rec || "");
    }

    root.addEventListener("change", function (e) {
      if (!e.target.classList || !e.target.classList.contains("pf-check")) { return; }
      render(e.target.closest(".pf-panel"), true);
    });

    root.addEventListener("keydown", function (e) {
      var t = e.target;
      if (!t.classList || !t.classList.contains("pf-check")) { return; }
      var boxes = Array.prototype.slice.call(t.closest(".pf-panel").querySelectorAll(".pf-check"));
      var i = boxes.indexOf(t), n = null;
      if (e.key === "ArrowDown") { n = boxes[Math.min(i + 1, boxes.length - 1)]; }
      else if (e.key === "ArrowUp") { n = boxes[Math.max(i - 1, 0)]; }
      else if (e.key === "Home") { n = boxes[0]; }
      else if (e.key === "End") { n = boxes[boxes.length - 1]; }
      if (n) { e.preventDefault(); n.focus(); }
    });

    clear.addEventListener("click", function () {
      panels.forEach(function (p) { p.querySelectorAll(".pf-check").forEach(function (c) { c.checked = false; }); });
      store(null);
      render(active(), false);
      var first = active().querySelector(".pf-check");
      if (first) { first.focus(); }
    });

    toggles.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var key = btn.getAttribute("data-pf-toggle");
        toggles.forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
        panels.forEach(function (p) { p.hidden = p.getAttribute("data-pf-panel") !== key; });
        store(null);
        render(active(), false);
      });
    });

    root.addEventListener("click", function (e) {
      var a = e.target.closest ? e.target.closest("[data-pf-cta]") : null;
      if (!a) { return; }
      if (a.hasAttribute("data-pf-tier")) {
        store(a.getAttribute("data-pf-tier"));
      } else if (a.hasAttribute("data-frc-pick")) {
        // Mirror the rate card package buttons: preselect the package in the assessment form.
        var want = a.getAttribute("data-frc-pick").toLowerCase();
        var form = document.querySelector(".frc-form");
        if (form) {
          var boxes = form.querySelectorAll('input[name="services[]"]');
          for (var i = 0; i < boxes.length; i++) {
            if (boxes[i].value.toLowerCase() === want) { boxes[i].checked = true; boxes[i].dispatchEvent(new Event("change", { bubbles: true })); break; }
          }
        }
      }
    });

    var resize;
    window.addEventListener("resize", function () {
      clearTimeout(resize);
      resize = setTimeout(function () { render(active(), false); }, 80);
    });
    if (document.fonts && document.fonts.ready) { document.fonts.ready.then(function () { render(active(), false); }); }
    render(active(), false);
  }

  function start() {
    document.querySelectorAll("[data-plan-finder]").forEach(initFinder);
    noteTierOnContact();
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", start); } else { start(); }
})();
