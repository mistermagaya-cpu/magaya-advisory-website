/* Magaya Advisory | Decision Clarity | v1
   Browse by need filter for resources/decision-clarity/. No timers, no network requests.
   Uses event delegation so it keeps working if motion scripts re-render nodes. */
(function () {
  function q(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function apply(need, label) {
    var cards = q("[data-dc-card]");
    var total = cards.length, shown = 0;
    cards.forEach(function (card) {
      var match = need === "all" || (" " + card.getAttribute("data-needs") + " ").indexOf(" " + need + " ") !== -1;
      card.hidden = !match;
      card.classList.toggle("is-in", match);
      if (match) shown++;
    });
    q(".dc-pill").forEach(function (p) { p.setAttribute("aria-pressed", p.getAttribute("data-need") === need ? "true" : "false"); });
    var status = document.getElementById("dc-status");
    if (status) {
      status.textContent = need === "all"
        ? "Showing all " + total + " resources."
        : "Showing " + shown + " of " + total + " resources for " + label + ".";
    }
  }
  document.addEventListener("click", function (e) {
    var p = e.target && e.target.closest ? e.target.closest(".dc-pill") : null;
    if (!p) return;
    apply(p.getAttribute("data-need"), p.textContent.replace(/\s*\(\d+\)\s*$/, "").trim());
  });
})();
