/* PixPlay Learning: saves, progress, checklists, copy, share, tracking. Everything is stored on the reader's phone. */
(function () {
  var PL = window.PL || { t: {} };
  var T = PL.t;

  function get(key, fallback) {
    try { var v = localStorage.getItem("pl_" + key); return v ? JSON.parse(v) : fallback; } catch (e) { return fallback; }
  }
  function set(key, val) { try { localStorage.setItem("pl_" + key, JSON.stringify(val)); } catch (e) {} }
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  var toastEl = $(".toast"), toastTimer;
  function toast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg; toastEl.classList.add("show");
    clearTimeout(toastTimer); toastTimer = setTimeout(function () { toastEl.classList.remove("show"); }, 1800);
  }

  // ---- tracking (no-op until a stats URL is configured)
  var sid = get("sid", null);
  if (!sid) { sid = Math.random().toString(36).slice(2, 10); set("sid", sid); }
  // first-touch source: the Threads post tag (?from=) is kept for the whole visit, so later clicks are credited to it
  var from = new URLSearchParams(location.search).get("from");
  try { if (from) sessionStorage.setItem("pl_from", from); else from = sessionStorage.getItem("pl_from") || ""; } catch (e) { from = from || ""; }
  // the owner's own phones: open any page once with ?count=off (or ?count=on) and nothing they do is counted
  var q = new URLSearchParams(location.search).get("count");
  if (q === "off" || q === "on") set("nocount", q === "off");
  var counted = !get("nocount", false) && location.hostname.indexOf("pixplaysg.com") >= 0;
  // free tools: one anonymous step ("ideas:prompt") for the Mailroom stats page; never what people type
  PL.step = function (name) {
    if (!counted) return;
    var src = from || (document.referrer.indexOf(location.hostname) > 0 ? "site" : "direct");
    var data = JSON.stringify({ event: "tool", detail: name, source: src, session: sid });
    try { navigator.sendBeacon ? navigator.sendBeacon("/api/mail/t", data) : fetch("/api/mail/t", { method: "POST", body: data, keepalive: true }); } catch (e) {}
  };
  function track(event, label, extra) {
    if (!PL.track || !counted) return;  // previews and local tests are not counted
    var d = { event: event, label: label || "", page: "@pl/" + location.pathname, lang: PL.lang,
      ref: from, session: sid, ts: Date.now(), title: (document.title || "").split(" · ")[0].slice(0, 90) };
    if (extra) for (var k in extra) d[k] = extra[k];
    var data = JSON.stringify(d);
    try { navigator.sendBeacon ? navigator.sendBeacon(PL.track, data) : fetch(PL.track, { method: "POST", body: data, mode: "no-cors", keepalive: true }); } catch (e) {}
  }
  // who a link goes to, in plain words (for the stats sheet)
  var PARTNERS = [["fiverr.com", "Fiverr"], ["manychat", "ManyChat"], ["payhip.com", "Payhip"], ["metricool", "Metricool"],
    ["epidemicsound", "Epidemic Sound"], ["systeme.io", "Systeme.io"], ["canva.com", "Canva"], ["capcut", "CapCut"],
    ["make.com", "Make"], ["hostinger", "Hostinger"], ["heygen", "HeyGen"], ["elevenlabs", "ElevenLabs"], ["opus.pro", "OpusClip"],
    ["buffer.com", "Buffer"], ["kit.com", "Kit"], ["n8n", "n8n"], ["captions.ai", "Captions"], ["adobe.com", "Adobe Express"],
    ["youtube", "YouTube"], ["threads.", "Threads"], ["instagram", "Instagram"]];
  function partnerOf(a) {
    var h = a.hostname || "", path = a.pathname || "";
    if (h === location.hostname) return path.indexOf("/services") === 0 ? "PixPlay services" : "Internal";
    for (var i = 0; i < PARTNERS.length; i++) if (h.indexOf(PARTNERS[i][0]) >= 0) return PARTNERS[i][1];
    return h.replace(/^www\./, "");
  }
  function placeOf(a) {
    var o = a.getAttribute("data-out") || "";
    if (a.closest(".pop")) return "Popup";
    if (a.classList.contains("offer")) return "Offer box";
    if (o.indexOf("cta-") === 0) return "Big button";
    if (o.indexOf("brand-") === 0) return "Text link";
    if (o.indexOf("tb-") === 0) return "Toolbox";
    if (o.indexOf("free-") === 0) return "Free download";
    if (o === "services") return "Services button";
    if (a.closest(".tool")) return "Tool card";
    if (a.closest("nav, header")) return "Menu";
    if (a.closest("footer")) return "Footer";
    return o ? "Button" : "Link";
  }
  PL.send = track;  // used by free-tools.js
  track("view");

  // ---- done + progress
  var done = get("done", []);
  function isDone(slug) { return done.indexOf(slug) >= 0; }
  function paintProgress() {
    $$("[data-progress]").forEach(function (el) {
      var slugs = el.getAttribute("data-progress").split(",").filter(Boolean);
      var n = slugs.filter(isDone).length, total = +el.getAttribute("data-total") || slugs.length;
      var pct = total ? Math.round(100 * n / total) : 0;
      el.style.setProperty("--p", pct);
      var bar = $(".bar i", el); if (bar) bar.style.width = pct + "%";
      $(".prog-t", el).textContent = el.classList.contains("ring") ? n + "/" + total : n + "/" + total + " " + (T.done_of || "done");
    });
    $$("[data-row]").forEach(function (el) { el.classList.toggle("is-done", isDone(el.getAttribute("data-row"))); });
    $$("[data-done]").forEach(function (b) {
      var d = isDone(b.getAttribute("data-done"));
      b.classList.toggle("is-done", d);
      b.textContent = d ? b.getAttribute("data-donelabel") : b.getAttribute("data-label");
    });
  }
  $$("[data-done]").forEach(function (b) {
    b.addEventListener("click", function () {
      var slug = b.getAttribute("data-done");
      if (isDone(slug)) done = done.filter(function (s) { return s !== slug; });
      else { done.push(slug); track("done", slug); if (navigator.vibrate) navigator.vibrate(30); }
      set("done", done); paintProgress();
    });
  });

  // ---- saves
  var saved = get("saved", []);
  function paintSaves() {
    $$("[data-save]").forEach(function (b) {
      var on = saved.indexOf(b.getAttribute("data-save")) >= 0;
      b.classList.toggle("on", on);
      $("span", b).textContent = on ? T.saved : T.save;
    });
    $$("[data-saved-link]").forEach(function (tab) {
      var dot = $(".dot", tab);
      if (saved.length) { if (!dot) { dot = document.createElement("span"); dot.className = "dot"; tab.appendChild(dot); } dot.textContent = saved.length; }
      else if (dot) dot.remove();
    });
  }
  $$("[data-save]").forEach(function (b) {
    b.addEventListener("click", function () {
      var slug = b.getAttribute("data-save"), i = saved.indexOf(slug);
      if (i >= 0) saved.splice(i, 1); else { saved.unshift(slug); track("save", slug); toast("✓ " + T.saved); }
      set("saved", saved); paintSaves();
    });
  });

  // ---- saved page list
  var list = $("[data-saved-list]");
  if (list) {
    var tpl = $("#row-tpl");
    var rows = {};
    if (tpl) $$("[data-row]", tpl.content).forEach(function (r) { rows[r.getAttribute("data-row")] = r; });
    var shown = 0;
    saved.forEach(function (slug) { if (rows[slug]) { list.appendChild(rows[slug].cloneNode(true)); shown++; } });
    $("[data-saved-empty]").hidden = shown > 0;
  }

  // ---- library filter chips (?type=compare preselects)
  var chipsEl = $$("[data-filter]");
  function applyFilter(type) {
    chipsEl.forEach(function (c) { c.classList.toggle("on", c.getAttribute("data-filter") === type); });
    $$("[data-filtered] [data-type]").forEach(function (card) { card.hidden = type !== "all" && card.getAttribute("data-type") !== type; });
  }
  if (chipsEl.length) {
    chipsEl.forEach(function (c) { c.addEventListener("click", function () {
      var type = c.getAttribute("data-filter"); applyFilter(type);
      try { history.replaceState(null, "", type === "all" ? location.pathname : "?type=" + type); } catch (e) {}
    }); });
    var want = new URLSearchParams(location.search).get("type");
    if (want && $('[data-filter="' + want + '"]')) applyFilter(want);
  }

  // ---- continue where you left off
  var guideEl = $("[data-guide]");
  if (guideEl) set("last", guideEl.getAttribute("data-guide"));
  var cont = $("[data-continue]"), idxEl = $("#pl-index");
  if (cont && idxEl) {
    var last = get("last", null), index = [];
    try { index = JSON.parse(idxEl.textContent); } catch (e) {}
    var g = index.filter(function (x) { return x.slug === last; })[0];
    if (g && !isDone(g.slug)) {
      var a = $("a", cont); a.href = g.url; $(".cont-t", cont).textContent = g.title; cont.hidden = false;
    }
  }

  // ---- checklists
  var checks = get("checks", {});
  $$("[data-chk]").forEach(function (box) {
    var id = box.getAttribute("data-chk");
    box.checked = !!checks[id];
    box.addEventListener("change", function () { checks[id] = box.checked; set("checks", checks); });
  });

  // ---- copy
  function copyText(text) {
    function fallback() {
      return new Promise(function (ok) {
        var ta = document.createElement("textarea"); ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
        document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); } catch (e) {} ta.remove(); ok();
      });
    }
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text).catch(fallback);
    return fallback();
  }
  $$(".copy-btn").forEach(function (b) {
    var label = b.textContent;
    b.addEventListener("click", function () {
      var code = b.getAttribute("data-code"), box = b.closest(".copybox");
      copyText(code || (box && box.querySelector("pre").textContent) || "").then(function () {
        b.textContent = b.getAttribute("data-copied"); b.classList.add("ok");
        setTimeout(function () { b.textContent = label; b.classList.remove("ok"); }, 1600);
        track("copy", (guideEl && guideEl.getAttribute("data-guide")) || "");
      });
    });
  });

  // ---- share
  $$("[data-share]").forEach(function (b) {
    b.addEventListener("click", function () {
      var data = { title: document.title, url: location.href.split("#")[0].split("?")[0] };
      track("share", (guideEl && guideEl.getAttribute("data-guide")) || location.pathname);
      if (navigator.share) { navigator.share(data).catch(function () {}); return; }
      copyText(data.url).then(function () { toast(T.copied); });
    });
  });

  // ---- outbound tool clicks + language choice
  // every outbound link and every marked button: which partner, which button (its own text), where on the page
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[href]");
    if (!a) return;
    var external = a.hostname && a.hostname !== location.hostname;
    if (!external && !a.hasAttribute("data-out")) return;
    var lab = a.querySelector("b") || a;  // offer cards and tool rows: the bold title, not the small print
    var text = (lab.innerText || a.getAttribute("aria-label") || "").replace(/\s+/g, " ").replace(/[↗→]/g, "").trim().slice(0, 80);
    track("click", a.getAttribute("data-out") || "", { partner: partnerOf(a), button: text, place: placeOf(a) });
  }, true);
  // how far people read: one "read" event when a reader passes 75% of a guide
  var art = $("article"), readSent = false;
  if (art) window.addEventListener("scroll", function () {
    if (readSent) return;
    var r = art.getBoundingClientRect();
    if (r.height > 0 && (window.innerHeight - r.top) / r.height >= 0.75) { readSent = true; track("read", "75%"); }
  }, { passive: true });
  $$("[data-lang-switch]").forEach(function (a) { a.addEventListener("click", function () { set("lang", a.getAttribute("data-lang-switch")); }); });

  // ---- slideshow: swipe, dots, auto-advance (paused on touch/hover, off for reduced motion)
  $$("[data-show]").forEach(function (show) {
    var track = $(".slides", show), dots = $$(".sdot", show), n = dots.length, i = 0, timer = null;
    function go(k) { i = (k + n) % n; track.scrollTo({ left: track.clientWidth * i, behavior: "smooth" }); }
    function paint() {
      i = Math.round(track.scrollLeft / Math.max(1, track.clientWidth));
      dots.forEach(function (d, k) { d.classList.toggle("on", k === i); });
    }
    track.addEventListener("scroll", function () { window.requestAnimationFrame(paint); }, { passive: true });
    dots.forEach(function (d) { d.addEventListener("click", function () { go(+d.getAttribute("data-slide")); restart(); }); });
    var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    function restart() { clearInterval(timer); if (!still) timer = setInterval(function () { go(i + 1); }, 4000); }
    ["touchstart", "mouseenter"].forEach(function (e) { show.addEventListener(e, function () { clearInterval(timer); }, { passive: true }); });
    show.addEventListener("mouseleave", restart);
    restart();
  });

  // ---- tool finder
  var fd = $("[data-finder]"), fdData = $("#fd-data");
  if (fd && fdData) {
    var D = JSON.parse(fdData.textContent), steps = $$(".fd-step", fd), cur = 0;
    function show(n) { cur = n; steps.forEach(function (s, i) { s.hidden = i !== n; }); $(".fd-result", fd).hidden = true; window.scrollTo({ top: fd.offsetTop - 80, behavior: "smooth" }); }
    $$("[data-next]", fd).forEach(function (b) { b.addEventListener("click", function () {
      if (cur === 0 && !$$('input[name="goal"]:checked', fd).length) { $(".fd-err", fd).hidden = false; return; }
      $(".fd-err", fd).hidden = true; show(cur + 1);
    }); });
    $$("[data-back]", fd).forEach(function (b) { b.addEventListener("click", function () { show(cur - 1); }); });
    $("[data-again]", fd).addEventListener("click", function () { $$("input[type=checkbox]", fd).forEach(function (c) { c.checked = false; }); show(0); });
    $("[data-results]", fd).addEventListener("click", function () {
      var goals = $$('input[name="goal"]:checked', fd).map(function (c) { return c.value; });
      var tech = ($('input[name="tech"]:checked', fd) || {}).value, budget = ($('input[name="budget"]:checked', fd) || {}).value;
      var score = {}, why = {};
      goals.forEach(function (g) { (D.map[g] || []).forEach(function (k, i) {
        var t = D.tools[k], s = 10 - i * 3;
        if (t.tech && tech === "beg") s -= 4;
        if (t.tech && tech === "tech") s += 2;
        if (t.paid && budget === "free") s -= 3;
        score[k] = (score[k] || 0) + s; (why[k] = why[k] || []).push(D.goals[g]);
      }); });
      var keys = Object.keys(score).sort(function (a, b) { return score[b] - score[a]; }).slice(0, 5);
      var list = $(".fd-list", fd); list.innerHTML = "";
      keys.forEach(function (k, i) {
        var t = D.tools[k], el = document.createElement("a");
        el.className = "fd-card" + (i === 0 ? " best" : ""); el.href = t.url;
        el.innerHTML = '<img src="' + t.logo + '" width="48" height="48" alt="">' +
          '<span class="fd-card-b"><b></b><small class="fd-tag"></small><small class="fd-why"></small><small class="fd-plan"></small></span><span class="fd-go">' + D.t.read + ' →</span>';
        $("b", el).textContent = t.name + (t.use ? " · " + D.t.we_use : "");
        $(".fd-tag", el).textContent = t.tag;
        $(".fd-why", el).textContent = "✓ " + D.t.why + "：" + why[k].join(" / ");
        $(".fd-plan", el).textContent = "💳 " + t.plan;
        list.appendChild(el);
      });
      steps.forEach(function (s) { s.hidden = true; }); $(".fd-result", fd).hidden = false;
      track("finder", goals.join("+") + "|" + tech + "|" + budget);
      window.scrollTo({ top: fd.offsetTop - 80, behavior: "smooth" });
    });
  }

  // ---- newsletter form: show a thank-you after submit (Kit opens its confirmation in a new tab)
  $$("[data-nl]").forEach(function (f) { f.addEventListener("submit", function () {
    track("subscribe", location.pathname);
    setTimeout(function () { f.hidden = true; var ok = f.parentNode.querySelector(".nl-ok"); if (ok) ok.hidden = false; }, 300);
  }); });

  // close the mobile menu after picking a link
  $$(".menu-p a").forEach(function (a) { a.addEventListener("click", function () { var m = a.closest("details"); if (m) m.open = false; }); });

  // free-notes pop-up: when a reader is about to leave (desktop) or reaches the end of the page.
  // Only from the third visit, and only once ever (owner, 16 Dec 2026). A new visit = back after 30+ minutes away.
  (function () {
    var visits = 1, now = Date.now();
    try {
      var V = JSON.parse(localStorage.getItem("pl_visits") || "{}");
      visits = now - (V.t || 0) > 18e5 ? (V.n || 0) + 1 : V.n || 1;
      localStorage.setItem("pl_visits", JSON.stringify({ n: visits, t: now }));
    } catch (e) { return; }
    var pop = document.querySelector("[data-pop]");
    if (!pop) return;
    var until = pop.getAttribute("data-until");
    if (until && new Date().toISOString().slice(0, 10) > until) return;
    var KEY = "pl_pop", t0 = now, shown = false;
    if (visits < 3 || localStorage.getItem(KEY)) return;
    function open() {
      if (shown || Date.now() - t0 < 8000) return;
      shown = true; pop.hidden = false; document.body.classList.add("pop-on");
      try { localStorage.setItem(KEY, String(Date.now())); } catch (e) {}
    }
    function close() { pop.hidden = true; document.body.classList.remove("pop-on"); }
    pop.querySelectorAll("[data-pop-close]").forEach(function (b) { b.addEventListener("click", close); });
    pop.querySelectorAll(".pop-card").forEach(function (a) { a.addEventListener("click", function () { setTimeout(close, 300); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
    document.addEventListener("mouseout", function (e) { if (!e.relatedTarget && e.clientY <= 0) open(); });
    window.addEventListener("scroll", function () {
      var h = document.documentElement;
      if (h.scrollHeight > h.clientHeight * 1.5 && window.scrollY + h.clientHeight >= h.scrollHeight * 0.92) open();
    }, { passive: true });
  })();

  if (q === "off" || q === "on") toast(q === "off" ? "Your visits are not counted on this phone" : "Your visits are counted again");
  paintProgress(); paintSaves();
})();
