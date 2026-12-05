/* StyleVault wig finder: menu, visit/click events, live search. No cookies; ids live in this browser only. */
(function () {
  "use strict";
  var API = "https://ae-hair-search.ohadf1976.workers.dev";
  var PAGE = document.body.getAttribute("data-page") || "page";

  // menu
  var mb = document.querySelector(".menu-btn"), nav = document.querySelector(".nav");
  if (mb && nav) mb.addEventListener("click", function () {
    var open = nav.classList.toggle("open"); mb.setAttribute("aria-expanded", open ? "true" : "false");
  });

  // ids: visitor (kept) and session (this tab). Sessions start with "sv" so the shared dashboard can tell this site apart.
  function rid(n) { var s = ""; while (s.length < n) s += Math.random().toString(36).slice(2); return s.slice(0, n); }
  var u = "", s = "";
  try { u = localStorage.getItem("sv_u") || ""; if (!u) { u = rid(12); localStorage.setItem("sv_u", u); } } catch (e) { u = rid(12); }
  try { s = sessionStorage.getItem("sv_s") || ""; if (!s) { s = "sv" + rid(10); sessionStorage.setItem("sv_s", s); } } catch (e) { s = "sv" + rid(10); }
  function track(ev) {
    ev.u = u; ev.s = s;
    try {
      var body = JSON.stringify(ev);
      if (navigator.sendBeacon) navigator.sendBeacon(API + "/track", new Blob([body], { type: "text/plain" }));
      else fetch(API + "/track", { method: "POST", body: body, keepalive: true });
    } catch (e) {}
  }
  var qs = new URLSearchParams(location.search);
  var ref = "";
  try { ref = qs.get("utm_source") || (document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, "") : ""); } catch (e) {}
  if (ref === location.hostname.replace(/^www\./, "")) ref = "";
  if (!/HeadlessChrome/.test(navigator.userAgent)) track({ type: "visit", title: "sv:" + PAGE, ref: ref, cmp: qs.get("utm_campaign") || "" });

  // ---------- search ----------
  var form = document.getElementById("search-form");
  if (!form) {
    // pages without the search box (style pages): count clicks on the listings the server wrote in
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a.card");
      if (a) track({ type: "click", pid: a.getAttribute("data-pid"), title: a.getAttribute("data-t"), q: "sv:" + PAGE });
    });
    return;
  }
  var input = document.getElementById("q"), grid = document.getElementById("grid"), status = document.getElementById("status"), head = document.getElementById("results-title");
  var DEFAULT_Q = form.getAttribute("data-default") || "glueless human hair wig";

  function esc(t) { return String(t == null ? "" : t).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function money(v, cur) {
    var n = Number(v); if (!(n > 0)) return "";
    try { return new Intl.NumberFormat(undefined, { style: "currency", currency: cur || "USD" }).format(n); } catch (e) { return (cur || "USD") + " " + n.toFixed(2); }
  }
  function count(v) { var n = parseInt(String(v || "").replace(/\D/g, ""), 10); return n > 0 ? n.toLocaleString() : ""; }

  function skeleton() { var h = ""; for (var i = 0; i < 8; i++) h += '<div class="skel" aria-hidden="true"></div>'; grid.innerHTML = h; }

  function card(p, cur, q) {
    var meta = [];
    if (p.rating) meta.push("★ " + esc(p.rating));
    if (count(p.sold)) meta.push(count(p.sold) + " orders");
    var off = /^\d{1,2}%$/.test(String(p.discount || "")) && parseInt(p.discount, 10) >= 5 ? '<span class="off">-' + esc(p.discount) + "</span>" : "";
    return '<a class="card" href="' + esc(p.affiliate_url) + '" target="_blank" rel="noopener nofollow sponsored" data-pid="' + esc(p.id) + '" data-t="' + esc(String(p.title).slice(0, 70)) + '">'
      + '<div class="img"><img src="' + esc(p.image) + '" alt="' + esc(String(p.title).slice(0, 140)) + '" loading="lazy" width="350" height="350">' + off + "</div>"
      + '<div class="body"><h3>' + esc(p.title) + "</h3>"
      + (meta.length ? '<div class="meta">' + meta.join(" · ") + "</div>" : "")
      + '<div class="price"><small>from</small>' + money(p.price, cur) + "</div>"
      + '<div class="note">Shortest length. Longer hair, a bigger lace and higher density cost more.</div>'
      + '<div class="go">See the price for your length →</div></div></a>';
  }

  var seq = 0;
  function run(q, push) {
    q = String(q || "").replace(/\s+/g, " ").trim().slice(0, 80);
    if (!q) q = DEFAULT_Q;
    var my = ++seq;
    input.value = q === DEFAULT_Q && !qs.get("q") ? "" : q;
    head.textContent = q === DEFAULT_Q ? "Popular right now: glueless human hair wigs" : "Wigs for “" + q + "”";
    status.textContent = "Reading AliExpress listings…";
    skeleton();
    if (push) {
      var url = q === DEFAULT_Q ? location.pathname : location.pathname + "?q=" + encodeURIComponent(q).replace(/%20/g, "+");
      try { history.replaceState(null, "", url); } catch (e) {}
      track({ type: "search", q: q, title: "sv:" + PAGE });
    }
    var term = /\bwig|\bunit\b|\bbob\b|\bfrontal|\bclosure/i.test(q) ? q : q + " wig";
    fetch(API + "/search?acct=sv&q=" + encodeURIComponent(term))
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (my !== seq) return;
        var ps = ((d && d.products) || []).filter(function (p) { return p && p.title && p.image && p.affiliate_url && Number(p.price) > 0; });
        if (!ps.length) { grid.innerHTML = ""; status.textContent = "No wigs found for that search. Try fewer words, for example “body wave wig”."; return; }
        var where = d.country ? " for delivery to " + d.country : "";
        status.textContent = ps.length + " listings, prices in " + (d.currency || "USD") + where + ". Read live from AliExpress.";
        grid.innerHTML = ps.map(function (p) { return card(p, d.currency, q); }).join("");
      })
      .catch(function () {
        if (my !== seq) return;
        grid.innerHTML = "";
        status.textContent = "The search did not answer. Please try again in a moment.";
      });
  }

  form.addEventListener("submit", function (e) { e.preventDefault(); run(input.value, true); grid.scrollIntoView({ behavior: "smooth", block: "start" }); });
  document.querySelectorAll("[data-q]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      var add = b.getAttribute("data-q");
      var q = b.hasAttribute("data-add") && input.value ? input.value.replace(/\b(613|1b|27|30|99j|p4\/27|burgundy|blonde|highlight|ombre)\b/gi, "").trim() + " " + add : add;
      run(q, true);
      // style tiles are links (they work without JS); with JS, search in place and show the results
      if (b.tagName === "A") { e.preventDefault(); grid.scrollIntoView({ behavior: "smooth", block: "start" }); }
    });
  });
  grid.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a.card");
    if (a) track({ type: "click", pid: a.getAttribute("data-pid"), title: a.getAttribute("data-t"), q: input.value || DEFAULT_Q });
  });
  // the server already wrote these results into the page (functions/index.js): keep them, do not fetch twice
  var q0 = String(qs.get("q") || "").replace(/\s+/g, " ").trim().slice(0, 80);
  if (grid.getAttribute("data-ssr-q") && grid.getAttribute("data-ssr-q") === (q0 || DEFAULT_Q) && grid.querySelector("a.card")) {
    input.value = q0;
  } else run(q0, false);
})();

// 2026-12-05 cookie choice. Analytics cookies are off by default in the EEA, UK and Switzerland (Google Consent Mode,
// set in the page head); Clarity follows it. Visitors in a European time zone see one slim bar at the bottom of the
// page, which never covers content and is never shown again after a choice. /privacy has a button to change it.
(function () {
  var KEY = "sv_consent";
  var T = {
    en: ["We count visits with cookies from Google Analytics and Microsoft Clarity, to see which guides help. Allow analytics cookies?", "Allow", "No thanks", "Privacy"],
    de: ["Wir zählen Besuche mit Cookies von Google Analytics und Microsoft Clarity, um zu sehen, welche Ratgeber helfen. Analyse-Cookies erlauben?", "Erlauben", "Nein, danke", "Datenschutz"],
    fr: ["Nous comptons les visites avec des cookies de Google Analytics et Microsoft Clarity, pour savoir quels guides sont utiles. Autoriser les cookies de mesure ?", "Autoriser", "Non merci", "Confidentialité"],
    es: ["Contamos las visitas con cookies de Google Analytics y Microsoft Clarity para saber qué guías ayudan. ¿Permitir cookies de análisis?", "Permitir", "No, gracias", "Privacidad"],
    pt: ["Contamos as visitas com cookies do Google Analytics e do Microsoft Clarity, para saber que guias ajudam. Permitir cookies de análise?", "Permitir", "Não, obrigado", "Privacidade"],
    nl: ["We tellen bezoeken met cookies van Google Analytics en Microsoft Clarity, om te zien welke gidsen helpen. Analytische cookies toestaan?", "Toestaan", "Nee, bedankt", "Privacy"]
  };
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function apply(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
    try { if (window.gtag) gtag("consent", "update", { analytics_storage: v }); } catch (e) {}
    try { if (window.clarity) clarity("consentv2", { ad_Storage: "denied", analytics_Storage: v }); } catch (e) {}
  }
  function europe() {
    try { var z = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; return /^Europe\//.test(z) || /^Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe)$/.test(z); }
    catch (e) { return false; }
  }
  function bar() {
    if (document.getElementById("sv-consent")) return;
    var lang = (document.documentElement.lang || "en").slice(0, 2).toLowerCase();
    var t = T[lang] || T.en;
    var d = document.createElement("div");
    d.id = "sv-consent"; d.className = "sv-consent"; d.setAttribute("role", "region"); d.setAttribute("aria-label", t[3]);
    var p = document.createElement("p"); p.textContent = t[0] + " ";
    var a = document.createElement("a"); a.href = "/privacy"; a.textContent = t[3]; p.appendChild(a);
    var y = document.createElement("button"); y.type = "button"; y.className = "sv-consent-yes"; y.textContent = t[1];
    var n = document.createElement("button"); n.type = "button"; n.className = "sv-consent-no"; n.textContent = t[2];
    function done(v) { apply(v); d.remove(); }
    y.addEventListener("click", function () { done("granted"); });
    n.addEventListener("click", function () { done("denied"); });
    var b = document.createElement("div"); b.className = "sv-consent-btns"; b.appendChild(n); b.appendChild(y);
    d.appendChild(p); d.appendChild(b);
    document.body.appendChild(d);
  }
  var btn = document.querySelector("[data-sv-consent]");
  if (btn) btn.addEventListener("click", function () { try { localStorage.removeItem(KEY); } catch (e) {} bar(); });
  if (!get() && europe()) bar();
})();

// 2026-12-05 phones: keep the search bar pinned under the header once it scrolls out of view (home + /wigs/ pages).
(function () {
  var form = document.getElementById("search-form") || document.getElementById("wig-search");
  if (!form || !window.matchMedia) return;
  var mq = window.matchMedia("(max-width: 860px)");
  var header = document.querySelector(".top");
  var ph = document.createElement("div");
  ph.className = "search-ph";
  ph.setAttribute("aria-hidden", "true");
  form.parentNode.insertBefore(ph, form);
  var on = false, ticking = false;
  function update() {
    ticking = false;
    var hb = header ? Math.max(0, Math.round(header.getBoundingClientRect().bottom)) : 0;
    var fix = mq.matches && ph.getBoundingClientRect().top < hb;
    if (fix !== on) {
      if (fix) {
        var cs = getComputedStyle(form);
        ph.style.height = (form.getBoundingClientRect().height + parseFloat(cs.marginTop) + parseFloat(cs.marginBottom)) + "px";
      } else {
        ph.style.height = "0";
        form.style.top = "";
      }
      form.classList.toggle("is-fixed", fix);
      on = fix;
    }
    if (on) form.style.top = hb + "px";
  }
  function req() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener("scroll", req, { passive: true });
  window.addEventListener("resize", req);
  if (mq.addEventListener) mq.addEventListener("change", req);
  update();
})();
