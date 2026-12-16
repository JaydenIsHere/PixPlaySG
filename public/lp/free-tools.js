/* PixPlay free tools: 64 ideas + hook maker. Everything runs on the reader's phone; what they type is never sent anywhere. */
(function () {
  var root = document.querySelector("[data-ft]"); if (!root) return;
  var PL = window.PL || {}, send = function (l) { if (PL.send) PL.send("finder", l); };
  function $(s, r) { return (r || root).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || root).querySelectorAll(s)); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function get(k, d) { try { return JSON.parse(localStorage.getItem("ft_" + k)) || d; } catch (e) { return d; } }
  function set(k, v) { try { localStorage.setItem("ft_" + k, JSON.stringify(v)); } catch (e) {} }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function fill(s, t, c) { return cap(s.replace(/\{T\}/g, function () { return cap(t); }).replace(/\{C\}/g, function () { return cap(c); }).replace(/\{t\}/g, function () { return t; }).replace(/\{c\}/g, function () { return c; })); }
  function copy(btn, text, label) {
    var old = btn.getAttribute("data-l") || btn.textContent; btn.setAttribute("data-l", old);
    var ok = function () { btn.textContent = "Copied ✓"; setTimeout(function () { btn.textContent = old; }, 1600); };
    var fb = function () { var a = el("textarea"); a.value = text; a.style.cssText = "position:fixed;opacity:0"; document.body.appendChild(a); a.select(); try { document.execCommand("copy"); } catch (e) {} a.remove(); ok(); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, fb); else fb();
    if (PL.send) PL.send("copy", label);
  }
  function go(e) { window.scrollTo({ top: e.getBoundingClientRect().top + scrollY - 70, behavior: "smooth" }); }

  // ------------------------------------------------------------------ 64 ideas
  // 8 types of video. {t} = what they sell (any noun), {c} = customers (plural), {T}/{C} = same with a capital.
  var A = [
    { i: "⚠️", n: "Mistakes", bg: "#fdecef", t: "3 mistakes {c} make with {t}", h: ["3 mistakes I see {c} make with {t}.", "{C}, please stop doing this with {t}."], f: "Show each mistake for a few seconds, then the right way. Keep the biggest one for last." },
    { i: "💬", n: "Real question", bg: "#e7f1ff", t: "The question {c} always ask about {t}", h: ["{C} keep asking me the same question about {t}.", "Here's my honest answer to a question about {t}."], f: "Put a real question from your messages on screen and answer it in one take." },
    { i: "🔍", n: "Before you buy", bg: "#fff4de", t: "What {c} should check before paying for {t}", h: ["Before you pay for {t}, check these 3 things.", "{C}: don't pay for {t} until you've checked this."], f: "Point at each thing as you say it. Be honest, even when the answer isn't you." },
    { i: "🎬", n: "Behind the scenes", bg: "#eeeafe", t: "Behind the scenes: {t} for {c}", h: ["Here's what really goes into {t}.", "Here's the part of {t} that {c} never get to see."], f: "Film 4 short clips while you work: start, middle, a close-up, the finish. Add a voice-over after." },
    { i: "🚫", n: "Myth", bg: "#ffe9dc", t: "A myth about {t} that {c} still hear", h: ["People keep telling {c} this about {t}. It isn't true.", "I wish {c} would stop believing this about {t}."], f: "Say the myth, pause, then show what really happens." },
    { i: "💰", n: "Price", bg: "#e6f8ea", t: "{T} for {c}: what you're really paying for", h: ["What are you really paying for with {t}?", "Let's talk about what {t} should cost."], f: "Lay out what's included: materials, time, skill. Show it, don't just list it." },
    { i: "❤️", n: "Customer story", bg: "#ffe8f3", t: "A true customer story about {t}", h: ["A customer came to us about {t}. Here's what happened.", "This is my favourite story about {t}."], f: "Tell one true story: the problem, what you did, how it ended. Ask permission before you show anyone." },
    { i: "⚡", n: "Quick tip", bg: "#e7fbfa", t: "One quick tip on {t} for {c}", h: ["{C}, save this tip about {t}.", "One small thing that makes {t} better."], f: "One tip only, under 20 seconds. Show it working." }
  ];
  var P = [
    ["☕", "Café or restaurant", "Coffee|Breakfast|Lunch sets|Desserts|New menu items|Takeaway|Table bookings|Our ingredients", "Office workers|Parents with kids|Students|First-time visitors|Regulars|Couples|Remote workers|Tourists"],
    ["💇", "Salon or beauty", "Haircuts|Hair colour|Hair treatments|Nails|Facials|Home care|First visits|Bridal looks", "New mums|Brides|Busy professionals|Students|People with damaged hair|First-time clients|Regulars|Men"],
    ["🏋️", "Fitness coach", "Personal training|Weight loss|Strength training|Home workouts|Meal planning|Back pain|Short workouts|Trial sessions", "Beginners|Office workers|New mums|People over 50|Runners|Busy parents|Frequent travellers|People who quit the gym"],
    ["📚", "Tutor or teacher", "Exam prep|Homework help|Maths|Reading|Writing|Online lessons|Study plans|Trial lessons", "Parents of young kids|Parents of teens|Shy students|Students who hate studying|Top students|Adult learners|Students behind in class|Homeschoolers"],
    ["🏠", "Real estate agent", "Selling a home|Buying a home|Renting|Home viewings|Pricing a home|Home loans|Paperwork|Neighbourhoods", "First-time buyers|Families|Newlyweds|Landlords|Investors|Retirees|Tenants|People moving cities"],
    ["🛍️", "Online shop", "Best sellers|New arrivals|Gift sets|Delivery|Returns|Sizing|Packaging|Product care", "First-time buyers|Gift shoppers|Repeat customers|Bargain hunters|Last-minute shoppers|Overseas buyers|Parents|People comparing brands"],
    ["🧁", "Home baker", "Birthday cakes|Cookies|Custom orders|Wedding cakes|Gift boxes|Allergy-friendly bakes|Cake flavours|Delivery", "Busy parents|Brides|Office teams|Last-minute planners|People with allergies|Gift shoppers|First-time customers|Party hosts"],
    ["📸", "Photo or video", "Family photos|Wedding photos|Product photos|Headshots|Short videos|Editing|Locations|Photo packages", "Couples|New parents|Small business owners|Camera-shy people|Job seekers|Pet owners|Event planners|Graduates"],
    ["💼", "Consultant or service", "First consultations|Our process|Pricing|Contracts|Audits|Monthly support|Case studies|Deadlines", "New business owners|Growing teams|Freelancers|Family businesses|Busy founders|People on a tight budget|People switching providers|Non-technical owners"],
    ["🔧", "Home services", "Repairs|Emergency calls|Renovation|Cleaning|Quotes|Maintenance|Materials|Warranties", "New homeowners|Landlords|Tenants|Busy families|Older homeowners|Shop owners|Pet owners|People who love DIY"],
    ["✏️", "Something else", "|||||||", "First-time customers|Regulars|Busy parents|Office workers|Gift shoppers|People on a budget|Small business owners|Last-minute buyers"]
  ];
  var EG = ["Your best seller", "Most asked about", "How it works", "Price", "First visit", "A new offer", "After-care", "What makes you different"];
  // pairings that cover every topic, customer and video type once in 8 picks (multiplication in GF(8); type = row xor column)
  var M2 = [0, 2, 4, 6, 3, 1, 7, 5];

  if (root.getAttribute("data-ft") === "ideas") {
    var st = get("ideas", null), k = 0, cur = 0;
    var valid = function (s) { return s && P[s.p] && Array.isArray(s.t) && Array.isArray(s.c) && s.t.length === 8 && s.c.length === 8; };
    if (!valid(st)) st = null;
    var idea = function (n, week2) {
      var r = n >> 3, c = n & 7, a = A[r ^ c], t = low(st.t[r]), cu = low(st.c[c]), alt = week2 ? 1 : 0;
      return { a: a, t: t, c: cu, title: fill(a.t, t, cu), hook: fill(a.h[alt], t, cu), film: a.f };
    };
    // mid-sentence: lower-case the first letter unless the word looks like a name or an acronym ("HDB", "iPhone", "Botox" typed by the user stay)
    var known = {}; P.forEach(function (p) { (p[2] + "|" + p[3]).split("|").forEach(function (w) { known[w] = 1; }); });
    function low(s) { s = s.trim(); return known[s] ? s.charAt(0).toLowerCase() + s.slice(1) : s; }
    var text = function (x) { return x.title + "\nSay: " + x.hook + "\nFilm: " + x.film; };
    var pre = $("[data-presets]");
    P.forEach(function (p, i) {
      var b = el("button", "ft-chip", p[0] + " " + p[1]); b.type = "button";
      b.onclick = function () {
        st = { p: i, t: p[2].split("|"), c: p[3].split("|") }; while (st.t.length < 8) st.t.push("");
        set("ideas", st); squares(); $("[data-result]").hidden = true; send("ideas-start"); go($("[data-step2]"));
      };
      pre.appendChild(b);
    });
    var squares = function () {
      $$(".ft-chip").forEach(function (b, i) { b.classList.toggle("on", i === st.p); b.setAttribute("aria-pressed", i === st.p); });
      $("[data-step2]").hidden = false;
      ["t", "c"].forEach(function (key) {
        var sq = $('[data-sq="' + key + '"]'); sq.textContent = "";
        for (var j = 0; j < 9; j++) {
          if (j === 4) { var m = el("div", "ft-mid"); m.appendChild(el("span", "", P[st.p][0])); m.appendChild(el("b", "", key === "t" ? "You sell" : "Who buys")); sq.appendChild(m); continue; }
          (function (n) {
            var a = el("textarea"); a.value = st[key][n]; a.maxLength = 40; a.rows = 2; a.placeholder = key === "t" ? EG[n] : "Who?";
            a.setAttribute("aria-label", (key === "t" ? "Thing you sell " : "Customer type ") + (n + 1));
            a.oninput = function () { a.value = a.value.replace(/\n/g, " "); st[key][n] = a.value; a.classList.remove("bad"); set("ideas", st); $("[data-result]").hidden = true; };
            sq.appendChild(a);
          })(j > 4 ? j - 1 : j);
        }
      });
    };
    var card = function (n) {
      cur = n; $$(".ft-64 button").forEach(function (b, i) { b.classList.toggle("on", i === n); b.setAttribute("aria-pressed", i === n); });
      var box = $("[data-card]"); box.textContent = ""; box.appendChild(body(idea(n)));
    };
    var body = function (x) {
      var d = el("div", "ft-idea"), tag = el("span", "ft-tag", x.a.i + " " + x.a.n); tag.style.background = x.a.bg; d.appendChild(tag);
      d.appendChild(el("b", "ft-title", x.title));
      [["Say first", "“" + x.hook + "”"], ["Film", x.film]].forEach(function (r) { var p = el("p"); p.appendChild(el("small", "", r[0])); p.appendChild(document.createTextNode(r[1])); d.appendChild(p); });
      var row = el("div", "ft-mini"), c = el("button", "", "Copy"), h = el("a", "", "🪝 10 more hooks for this"); c.type = "button";
      c.onclick = function () { copy(c, text(x), "idea-1"); };
      h.href = "/en/free/hook-maker/"; h.onclick = function () { set("hookfor", { t: x.t, c: x.c }); };
      row.appendChild(c); row.appendChild(h); d.appendChild(row); return d;
    };
    var fourteen = function () {
      var out = [], o = (k % 8 + 8) % 8, i, r;
      for (i = 0; i < 14; i++) { r = (i + k) % 8; out.push(r * 8 + (M2[r] ^ (i < 8 ? o : (o ^ 5)))); }
      return out;
    };
    var days = function () {
      var ol = $("[data-days]"); ol.textContent = "";
      fourteen().forEach(function (n, i) { var li = el("li"); li.appendChild(el("span", "ft-day", "Day " + (i + 1))); li.appendChild(body(idea(n, i > 7))); ol.appendChild(li); });
    };
    var key = $("[data-key]"); A.forEach(function (a) { var s = el("span", "", a.i + " " + a.n); s.style.background = a.bg; key.appendChild(s); });
    $("[data-go]").onclick = function () {
      var bad = $$(".ft-sq textarea").filter(function (a) { var b = !a.value.trim(); a.classList.toggle("bad", b); return b; });
      $("[data-err]").hidden = !bad.length; if (bad.length) { bad[0].focus(); return; }
      var g = $("[data-64]"); g.textContent = "";
      for (var n = 0; n < 64; n++) (function (n) {
        var x = idea(n), b = el("button", "", x.a.i); b.type = "button"; b.style.background = x.a.bg; b.setAttribute("aria-label", x.title);
        b.onclick = function () { card(n); }; g.appendChild(b);
      })(n);
      $("[data-result]").hidden = false; card(0); days(); send("ideas-64"); go($("[data-grid-top]"));
    };
    $("[data-again]").onclick = function () { k++; days(); send("ideas-14-again"); go($("[data-14top]")); };
    $("[data-copy64]").onclick = function () { var o = []; for (var n = 0; n < 64; n++) o.push((n + 1) + ". " + text(idea(n))); copy(this, o.join("\n\n"), "ideas-64"); };
    $("[data-copy14]").onclick = function () { copy(this, fourteen().map(function (n, i) { return "Day " + (i + 1) + ": " + text(idea(n, i > 7)); }).join("\n\n"), "ideas-14"); };
    if (st) squares();
    return;
  }

  // ------------------------------------------------------------------ hook maker: 10 triggers, 2 lines each
  var H = [
    ["Loss aversion", "Losing something hurts more than gaining the same thing feels good.", "What getting {t} wrong can quietly cost {c}.", "Every week you put off {t}, you lose [time or money]."],
    ["Curiosity gap", "An unfinished thought makes people stay for the answer.", "The hardest part of {t} isn't what {c} expect.", "There's one thing about {t} that nobody tells {c}."],
    ["Social proof", "When we're unsure, we look at what other people did.", "[Number] {c} asked us about {t} this month. Here's what we said.", "Here's what our customers ask for most when it comes to {t}."],
    ["Authority", "We trust people who have clearly done it many times.", "After [number] years of {t}, this is the first thing I check.", "I've helped [number] {c} with {t}. Here's what they had in common."],
    ["Empathy", "People listen once they feel understood.", "If you're confused about {t} right now, you're not the only one.", "{C}, I know you have no energy left for {t} today."],
    ["Us vs them", "A shared frustration puts you on the same side.", "Tired of people making {t} sound complicated? Me too.", "The usual advice about {t} wasn't written for {c}."],
    ["Identity", "We pay attention to things made for people like us.", "This one is for {c} who care about getting {t} right.", "If you're picky about {t}, we're going to get along."],
    ["Cognitive ease", "Simple feels doable, so people keep watching.", "{T} in 3 simple steps, for {c}.", "{T}, explained in 30 seconds."],
    ["Pratfall effect", "Admitting a mistake makes an expert easier to trust.", "The mistake I made with {t} when I started.", "I used to get {t} wrong. Here's what changed."],
    ["Visible effort", "People value work more when they can see it.", "Here's what [number] hours of work on {t} looks like.", "You only see the finished result. This is what goes into {t}."]
  ];
  var t = $("#ft-t"), c = $("#ft-c"), v = 0, from = get("hookfor", null);
  var line = function (h) { return fill(h[2 + v], t.value.trim(), c.value.trim()); };
  var draw = function () {
    var ol = $("[data-hooks]"); ol.textContent = "";
    H.forEach(function (h) {
      var li = el("li"), b = el("button", "", "Copy"), s = line(h); b.type = "button"; b.onclick = function () { copy(b, s, "hook-1"); };
      li.appendChild(el("b", "", s)); li.appendChild(el("span", "ft-why", "🧠 " + h[0] + ": " + h[1])); li.appendChild(b); ol.appendChild(li);
    });
  };
  var make = function (quiet) {
    var bad = !t.value.trim() || !c.value.trim(); $("[data-err]").hidden = !bad; if (bad) { (t.value.trim() ? c : t).focus(); return; }
    v = 0; draw(); $("[data-result]").hidden = false; send(quiet ? "hooks-from-ideas" : "hooks"); go($("[data-result]"));
  };
  $("[data-go]").onclick = function () { make(); };
  [t, c].forEach(function (i) { i.onkeydown = function (e) { if (e.key === "Enter" && !e.isComposing) make(); }; });
  $("[data-again]").onclick = function () { v = 1 - v; draw(); send("hooks-again"); go($("[data-result]")); };
  $("[data-copyall]").onclick = function () { copy(this, H.map(function (h, i) { return (i + 1) + ". " + line(h); }).join("\n"), "hooks-10"); };
  if (from && from.t) { t.value = from.t; c.value = from.c; try { localStorage.removeItem("ft_hookfor"); } catch (e) {} make(true); }
})();
