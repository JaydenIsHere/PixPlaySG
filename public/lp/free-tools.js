/* PixPlay free tools: they write a detailed AI prompt from the reader's own answers (the AI writes the ideas, not us).
   Everything runs on the reader's phone; what they type is never sent to us. */
(function () {
  var root = document.querySelector("[data-ft]"); if (!root) return;
  var PL = window.PL || {}, send = function (l) { if (PL.send) PL.send("finder", l); };
  var TOOL = root.getAttribute("data-ft"), step = function (s) { if (PL.step) PL.step(TOOL + ":" + s); };
  step("open");
  function $(s, r) { return (r || root).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || root).querySelectorAll(s)); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function get(k, d) { try { return JSON.parse(localStorage.getItem("ft_" + k)) || d; } catch (e) { return d; } }
  function set(k, v) { try { localStorage.setItem("ft_" + k, JSON.stringify(v)); } catch (e) {} }
  function copy(btn, text, label) {
    var old = btn.getAttribute("data-l") || btn.textContent; btn.setAttribute("data-l", old);
    var ok = function () { btn.textContent = "Copied ✓"; setTimeout(function () { btn.textContent = old; }, 1600); };
    var fb = function () { var a = el("textarea"); a.value = text; a.style.cssText = "position:fixed;opacity:0"; document.body.appendChild(a); a.select(); try { document.execCommand("copy"); } catch (e) {} a.remove(); ok(); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, fb); else fb();
    if (PL.send) PL.send("copy", label);
  }
  function go(e) { window.scrollTo({ top: e.getBoundingClientRect().top + scrollY - 70, behavior: "smooth" }); }

  function val(id) { return $(id).value.trim().replace(/\s+/g, " "); }
  function prompt(name, text) { $('[data-p="' + name + '"]').textContent = text; }
  $$("[data-copy]").forEach(function (b) { b.onclick = function () { var n = b.getAttribute("data-copy"); copy(b, $('[data-p="' + n + '"]').textContent, "prompt-" + n); step(n === "14" ? "copy-plan" : "copy"); }; });
  // one tap: copy first (synchronously, before the new tab takes over), then the link opens as normal
  $$("[data-ai]").forEach(function (a) { a.addEventListener("click", function () {
    var n = a.getAttribute("data-ai"), t = $('[data-p="' + n + '"]').textContent, ta = el("textarea"), ok = false;
    ta.value = t; ta.style.cssText = "position:fixed;top:0;opacity:0;font-size:16px"; document.body.appendChild(ta);
    ta.focus({ preventScroll: true }); ta.setSelectionRange(0, t.length);
    try { ok = document.execCommand("copy"); } catch (e) {}
    ta.remove();
    if (!ok && navigator.clipboard) navigator.clipboard.writeText(t).catch(function () {});
    $('[data-done-ai="' + n + '"]').hidden = false;
    if (PL.send) PL.send("copy", "prompt-" + n + "-" + a.textContent);
    step("ai-" + a.textContent.toLowerCase());
  }); });
  // keep every text box for next time
  function keep(key, ids, changed) {
    var o = get(key, {});
    ids.forEach(function (id) { var e = $(id); if (typeof o[id] === "string") e.value = o[id]; e.addEventListener("input", function () { o[id] = e.value; set(key, o); changed(); }); });
  }
  var RULES = "Rules:\n" +
    "- Be specific. Each one must name a real situation, worry, moment or decision. If it would still make sense for a different business, rewrite it.\n" +
    "- Don't repeat a sentence pattern. Avoid filler like \"3 mistakes\", \"the ultimate guide\", \"you won't believe\" and \"here's why\".\n" +
    "- Use plain words my customers would say out loud. No marketing jargon.\n" +
    "- Never invent numbers, reviews, results or customer stories. Where I need a real fact, write [your real example].\n";

  // ------------------------------------------------------------------ 64 ideas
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

  if (root.getAttribute("data-ft") === "ideas") {
    var st = get("ideas", null);
    if (!(st && P[st.p] && Array.isArray(st.t) && Array.isArray(st.c) && st.t.length === 8 && st.c.length === 8)) st = null;
    var hide = function () { $("[data-result]").hidden = true; };
    keep("about", ["#ft-biz", "#ft-edge", "#ft-where", "#ft-lang"], hide);
    var pre = $("[data-presets]");
    P.forEach(function (p, i) {
      var b = el("button", "ft-chip", p[0] + " " + p[1]); b.type = "button";
      b.onclick = function () {
        st = { p: i, t: p[2].split("|"), c: p[3].split("|") }; while (st.t.length < 8) st.t.push("");
        set("ideas", st); squares(); hide(); send("ideas-start"); go($("[data-step2]"));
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
            var a = el("textarea"); a.value = st[key][n]; a.maxLength = 60; a.rows = 2; a.placeholder = key === "t" ? EG[n] : "Who?";
            a.setAttribute("aria-label", (key === "t" ? "Thing you sell " : "Customer type ") + (n + 1));
            a.oninput = function () { a.value = a.value.replace(/\n/g, " "); st[key][n] = a.value; a.classList.remove("bad"); set("ideas", st); hide(); };
            sq.appendChild(a);
          })(j > 4 ? j - 1 : j);
        }
      });
    };
    var about = function () {
      return "My business: " + val("#ft-biz") +
        (val("#ft-edge") ? "\nWhy customers pick me: " + val("#ft-edge") : "") +
        (val("#ft-where") ? "\nWhere my customers are: " + val("#ft-where") : "");
    };
    var list = function (a) { return a.map(function (x, i) { return (i + 1) + ". " + x.trim().replace(/\s+/g, " "); }).join("\n"); };
    $("[data-go]").onclick = function () {
      var bad = [$("#ft-biz")].concat($$(".ft-sq textarea")).filter(function (a) { var b = !a.value.trim(); a.classList.toggle("bad", b); return b; });
      $("[data-err]").hidden = !bad.length; if (bad.length) { bad[0].focus(); return; }
      var lang = val("#ft-lang") || "English";
      prompt("64", "You plan short videos for small businesses. Give me 64 video topics by pairing every item in Square 1 with every customer in Square 2 (8 x 8).\n\n" +
        about() + "\n\nSQUARE 1: what I sell or do\n" + list(st.t) + "\n\nSQUARE 2: who buys from me\n" + list(st.c) +
        "\n\nFor each pair, think first: what does THIS customer worry about, get wrong, argue about or secretly want when it comes to THIS item? Build the topic from that answer. If a pair looks odd, find the real moment when it happens.\n\n" +
        RULES +
        "- Mix the types: practical help, honest price talk, behind the scenes, opinions, answers to doubts before buying, and stories only I can tell.\n" +
        "- Every topic must be something I can film on a phone in my own workplace.\n\n" +
        "Format: 8 tables, one for each Square 1 item, 8 rows each, numbered 1 to 64 without restarting. Columns: No. | Customer | Video topic (under 15 words) | What they're really worried about (under 12 words). Give me all 64 without stopping or shortening. Write in " + lang + ".");
      prompt("14", "From those 64 topics, pick the 14 most likely to bring me customers and turn them into a two-week plan, one video a day.\n\n" +
        "- Cover at least 6 different Square 1 items and 6 different customers.\n- Start with the 3 that are easiest to film today.\n- Don't put two videos of the same type next to each other.\n\n" +
        "For each day give me: the topic and its number, the first line to say (under 12 words, spoken style), 3 shots to film on my phone, and one closing line that tells viewers what to do next.\n" +
        "Then tell me which 3 you would film first, and why. Never invent facts about my business. Write in " + lang + ".");
      $("[data-result]").hidden = false; send("ideas-prompt"); step("prompt"); go($("[data-result]"));
    };
    if (st) squares();
    return;
  }

  // ------------------------------------------------------------------ hook maker: one hook for each buyer psychology trigger
  var H = [
    ["Loss aversion", "losing something hurts more than gaining the same thing feels good", "show what doing nothing is quietly costing them"],
    ["Curiosity gap", "an unfinished thought makes people stay for the answer", "open a question that the video really does answer"],
    ["Social proof", "when people are unsure, they look at what others did", "use only the real facts I gave you"],
    ["Authority", "people trust someone who has clearly done it many times", "show experience through one sharp detail, not a job title"],
    ["Empathy", "people listen once they feel understood", "describe their exact moment of frustration"],
    ["Us vs them", "a shared frustration puts you on the same side", "call out bad advice or a bad habit in my industry, never a named person"],
    ["Identity", "people notice things made for people like them", "speak to who they are or want to be"],
    ["Cognitive ease", "simple feels doable, so people keep watching", "make the next step sound small and clear"],
    ["Pratfall effect", "admitting a mistake makes an expert easier to trust", "admit something believable"],
    ["Visible effort", "people value work more when they can see it", "point at work they never normally see"]
  ];
  var ul = $("[data-triggers]"); H.forEach(function (h) { var li = el("li"); li.appendChild(el("b", "", h[0])); li.appendChild(document.createTextNode(": " + h[1])); ul.appendChild(li); });
  keep("hooks", ["#ft-t", "#ft-c", "#ft-fact", "#ft-lang"], function () { $("[data-result]").hidden = true; });
  $("[data-go]").onclick = function () {
    var bad = [$("#ft-t"), $("#ft-c")].filter(function (a) { var b = !a.value.trim(); a.classList.toggle("bad", b); return b; });
    $("[data-err]").hidden = !bad.length; if (bad.length) { bad[0].focus(); return; }
    prompt("hooks", "You write opening lines for short videos. Write 10 hooks for my next video, one for each trigger below.\n\n" +
      "Video topic: " + val("#ft-t") + "\nWho it's for: " + val("#ft-c") + "\nTrue facts you can use: " + (val("#ft-fact") || "none yet, so put [your real example] wherever a fact is needed") +
      "\n\nBefore writing, tell me in 2 short lines what this viewer is thinking right before they see the video.\n\nTriggers:\n" +
      H.map(function (h, i) { return (i + 1) + ". " + h[0] + ": " + h[1] + ". So " + h[2] + "."; }).join("\n") + "\n\n" + RULES +
      "- Under 14 words each. They will be said out loud, so write the way people talk.\n- The video must be able to keep the promise the hook makes.\n\n" +
      "Format: a table with Trigger | Hook | What to show on screen in the first 2 seconds. Then name the 3 strongest for this viewer and say why in one line each. Write in " + (val("#ft-lang") || "English") + ".");
    $("[data-result]").hidden = false; send("hooks-prompt"); step("prompt"); go($("[data-result]"));
  };
})();
