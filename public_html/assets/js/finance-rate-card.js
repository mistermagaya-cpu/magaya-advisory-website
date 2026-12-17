/* Magaya Advisory | Finance Rate Card interactions | v1 (preview only)
   Tabs, package buttons that preselect a service, stepped form and inline
   validation. No prices are calculated and no quotation is shown. */
(function () {
  "use strict";

  // ---------- Tabs ----------
  document.querySelectorAll("[data-frc-tabs]").forEach(function (wrap) {
    var tabs = Array.prototype.slice.call(wrap.querySelectorAll('[role="tab"]'));
    function select(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
        var p = document.getElementById(t.getAttribute("aria-controls"));
        if (p) { p.hidden = !on; }
      });
      if (focus) { tab.focus(); }
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (e) {
        var n = null;
        if (e.key === "ArrowRight" || e.key === "ArrowDown") { n = tabs[(i + 1) % tabs.length]; }
        if (e.key === "ArrowLeft" || e.key === "ArrowUp") { n = tabs[(i - 1 + tabs.length) % tabs.length]; }
        if (e.key === "Home") { n = tabs[0]; }
        if (e.key === "End") { n = tabs[tabs.length - 1]; }
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
    wrap.classList.add("frc-tabs-ready");
  });

  // ---------- Package buttons preselect a service ----------
  document.querySelectorAll("[data-frc-pick]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var want = btn.getAttribute("data-frc-pick").toLowerCase();
      var form = document.querySelector(".frc-form");
      if (!form) { return; }
      // In a tabbed layout, make sure the packages tab is not required; nothing to do.
      var boxes = form.querySelectorAll('input[name="services[]"]');
      for (var i = 0; i < boxes.length; i++) {
        if (boxes[i].value.toLowerCase() === want) {
          boxes[i].checked = true;
          showStepOf(form, boxes[i]);
          break;
        }
      }
      document.querySelectorAll("[data-frc-pick]").forEach(function (b) { b.classList.remove("is-picked"); });
      btn.classList.add("is-picked");
    });
  });

  function showStepOf(form, el) {
    if (!form.classList.contains("is-stepped")) { return; }
    var fs = el.closest(".frc-step");
    if (fs) { goTo(form, parseInt(fs.getAttribute("data-step"), 10)); }
  }

  // ---------- Stepped form ----------
  function steps(form) { return Array.prototype.slice.call(form.querySelectorAll(".frc-step")); }
  function goTo(form, n, focus) {
    steps(form).forEach(function (fs) { fs.hidden = parseInt(fs.getAttribute("data-step"), 10) !== n; });
    form.querySelectorAll(".frc-progress li").forEach(function (li, i) {
      if (i + 1 === n) { li.setAttribute("aria-current", "step"); } else { li.removeAttribute("aria-current"); }
      li.classList.toggle("is-done", i + 1 < n);
    });
    form.setAttribute("data-current-step", String(n));
    if (focus) {
      var cur = form.querySelector('.frc-step[data-step="' + n + '"] legend');
      if (cur) { cur.setAttribute("tabindex", "-1"); cur.focus(); }
    }
  }
  document.querySelectorAll("form[data-frc-stepped]").forEach(function (form) {
    form.classList.add("is-stepped");
    var navs = form.querySelectorAll(".frc-step-nav");
    navs.forEach(function (n) { n.hidden = false; });
    // add Back / Continue to steps 1 and 2
    steps(form).forEach(function (fs) {
      var n = parseInt(fs.getAttribute("data-step"), 10);
      if (n < 3 && !fs.querySelector(".frc-step-nav")) {
        var nav = document.createElement("div");
        nav.className = "frc-step-nav";
        nav.innerHTML = (n > 1 ? '<button class="btn btn-outline frc-prev" type="button">Back</button>' : '<span></span>') +
          '<button class="btn btn-primary frc-next" type="button">Continue</button>';
        fs.appendChild(nav);
      }
    });
    form.addEventListener("click", function (e) {
      var cur = parseInt(form.getAttribute("data-current-step") || "1", 10);
      if (e.target.closest(".frc-next")) {
        if (validateStep(form, cur)) { goTo(form, Math.min(3, cur + 1), true); }
      } else if (e.target.closest(".frc-prev")) {
        goTo(form, Math.max(1, cur - 1), true);
      }
    });
    goTo(form, 1);
  });

  // ---------- Validation (native rules, shown inline) ----------
  function servicesOk(form) {
    return form.querySelectorAll('input[name="services[]"]:checked').length > 0;
  }
  function validateStep(form, n) {
    var fs = form.querySelector('.frc-step[data-step="' + n + '"]');
    var ok = true, first = null;
    fs.querySelectorAll("input,select,textarea").forEach(function (el) {
      if (el.name === "website") { return; }
      if (!el.checkValidity()) { ok = false; el.classList.add("frc-invalid"); if (!first) { first = el; } }
      else { el.classList.remove("frc-invalid"); }
    });
    if (n === 2) {
      var err = fs.querySelector("[data-frc-svc-error]");
      if (!servicesOk(form)) { ok = false; if (err) { err.hidden = false; } if (!first) { first = fs.querySelector('input[name="services[]"]'); } }
      else if (err) { err.hidden = true; }
    }
    if (!ok && first) {
      showStepOf(form, first);
      if (first.type === "checkbox" || first.tagName === "SELECT" || first.tagName === "INPUT" || first.tagName === "TEXTAREA") { first.focus(); }
      if (!form.checkValidity || true) { try { first.reportValidity(); } catch (x) {} }
    }
    return ok;
  }
  document.querySelectorAll("form[data-frc-validate]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      for (var n = 1; n <= 3; n++) {
        if (!validateStep(form, n)) { e.preventDefault(); return; }
      }
    });
    form.addEventListener("change", function (e) {
      if (e.target.matches('input[name="services[]"]') && servicesOk(form)) {
        var err = form.querySelector("[data-frc-svc-error]");
        if (err) { err.hidden = true; }
      }
      if (e.target.checkValidity && e.target.checkValidity()) { e.target.classList.remove("frc-invalid"); }
    });
  });

  // ---------- Thank you and error states after the PHP redirect ----------
  var q = new URLSearchParams(window.location.search).get("assessment");
  if (q === "sent" || q === "error") {
    var box = document.querySelector(q === "sent" ? ".frc-status-sent" : ".frc-status-error");
    if (box) {
      box.hidden = false;
      if (q === "sent") {
        var f = document.querySelector(".frc-form");
        if (f) { f.hidden = true; }
      }
      box.focus();
    }
  }

  // ---------- Preselect from ?service= links ----------
  var svc = new URLSearchParams(window.location.search).get("service");
  if (svc) {
    document.querySelectorAll('input[name="services[]"]').forEach(function (b) {
      if (b.value.toLowerCase() === svc.toLowerCase()) { b.checked = true; }
    });
  }
})();
