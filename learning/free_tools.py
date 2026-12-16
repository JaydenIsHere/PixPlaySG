"""Free tools for small business owners (16 Dec 2026): /en/free/64-ideas/ and /en/free/hook-maker/.
Both are cut down from the Script System (8x8 topic grid, psychology triggers). They write a detailed prompt from the reader's answers and the
reader's own AI writes the ideas (the user rejected fill-in-the-blank sentences as useless, 16 Dec). No sign-up, no AI call from us. Logic: static/free-tools.js. English only for now."""
from html import escape as esc

TOOLS = {
    "64-ideas": ("🎯", "64 Video Topics", "8 things you sell × 8 kinds of customers = one prompt that gets you 64 video topics."),
    "hook-maker": ("🪝", "Hook Maker", "Get a prompt that writes 10 opening lines built on buyer psychology."),
}


def promo(where):
    """Both tools, for the top of the English home and Start pages."""
    cards = "".join(
        f'<a class="pop-card" href="/en/free/{k}/?from={where}" data-out="{where}-{k}"><span class="pop-i">{ic}</span>'
        f'<span><small>Free tool</small><b>{esc(name)}</b><span>{esc(desc)}</span></span><span class="btn">Try it free</span></a>'
        for k, (ic, name, desc) in TOOLS.items())
    return (f'<section class="lp-sec ft-top"><h2>Not sure what to film? Start here</h2>'
            f'<p class="muted">Free tools for small business owners. No sign-up.</p><div class="start-list">{cards}</div></section>')


def other_tool(key):
    ic, name, desc = TOOLS[key]
    return (f'<a class="next" href="/en/free/{key}/" data-out="ft-{key}"><span class="next-k">Free tool</span><b>{ic} {esc(name)}</b>'
            f'<span class="next-m">{esc(desc)}</span></a>')


AIS = (("ChatGPT", "https://chatgpt.com/"), ("Claude", "https://claude.ai/new"), ("Gemini", "https://gemini.google.com/app"),
       ("Grok", "https://grok.com/"))


def open_ai(name, label):
    """The prompt, then one tap = copied + the AI opens in a new tab; the reader only has to paste."""
    btns = "".join(f'<a class="btn" href="{u}" target="_blank" rel="noopener" data-out="ft-ai" data-ai="{name}">{n}</a>' for n, u in AIS)
    return (f'<div class="ft-p"><pre data-p="{name}" tabindex="0" aria-label="{label}"></pre></div><p class="ft-l">Copy it and open:</p><div class="ft-ai">{btns}</div>'
            f'<p class="ft-done" data-done-ai="{name}" role="status" hidden>✓ Copied. Now paste it into the chat and press send.</p>'
            f'<button class="btn btn-line ft-wide" type="button" data-copy="{name}">Just copy {label}</button>')


def prompt_box(name, label):
    return (f'<div class="ft-p"><pre data-p="{name}" tabindex="0" aria-label="{label}"></pre>'
            f'<button class="btn ft-wide" type="button" data-copy="{name}">Copy {label}</button></div>')


def field(id_, label, ph, opt=False, value="", n=160):
    o = ' <small>optional</small>' if opt else ""
    return (f'<label class="ft-l" for="{id_}">{label}{o}</label><input class="ft-in" id="{id_}" maxlength="{n}" placeholder="{esc(ph, True)}" value="{value}" autocomplete="off">')


def ideas_body():
    return f'''
<div class="ft" data-ft="ideas">
<section class="lp-hero"><span class="kicker">🎯 Free tool · No sign-up</span>
  <h1>64 video topics for your business</h1>
  <p class="lede">Fill in two squares: what you sell and who buys it. We turn them into a detailed prompt, and your AI writes 64 topics made for your customers.</p></section>
<section class="ft-sec"><h2><i>1</i> About your business</h2>
  {field("ft-biz", "What do you do?", "e.g. I bake custom cakes from home")}
  {field("ft-edge", "Why do customers pick you?", "e.g. I do egg-free cakes that still taste good", True)}
  {field("ft-where", "Where are your customers?", "e.g. Manchester, or worldwide", True)}
  {field("ft-lang", "Write the topics in", "English", False, "English", 40)}
  <p class="ft-l">Closest type of business</p>
  <p class="muted">We'll fill in the squares to get you started.</p>
  <div class="ft-chips" data-presets></div></section>
<div data-step2 hidden>
<section class="ft-sec"><h2><i>2</i> What you sell or do</h2>
  <p class="muted">Change every box that isn't really you. The more specific, the better the topics: "egg-free birthday cakes" beats "cakes".</p>
  <div class="ft-sq" data-sq="t"></div></section>
<section class="ft-sec"><h2><i>3</i> Who buys from you</h2>
  <p class="muted">"Parents planning a first birthday" beats "parents".</p>
  <div class="ft-sq" data-sq="c"></div>
  <p class="fd-err" data-err hidden>A few boxes are still empty. They're marked in red.</p>
  <button class="btn ft-wide" type="button" data-go>Make my prompt</button></section>
</div>
<div data-result hidden>
<section class="ft-sec"><h2>Get your 64 topics</h2>
  <p class="muted">Pick the AI you use. We copy the prompt for you, so you only need to paste it.</p>
  {open_ai("64", "the 64-topic prompt")}</section>
<section class="ft-sec"><h2>📅 Then turn them into 14 videos</h2>
  <p class="muted">Paste this second prompt in the same chat. It picks the best 14 and plans two weeks, with first lines and what to film.</p>
  {prompt_box("14", "the 14-video prompt")}</section>
<section class="ft-sec ft-after"><h2>Filmed a few? Schedule them in one go</h2>
  <p>We use Metricool to line up a week of posts. There's a free plan. Partner link: we may earn a commission, at no extra cost to you.</p>
  <a class="btn btn-line" href="/en/go/metricool/?from=ft-ideas" data-out="ft-metricool">See how we schedule →</a></section>
</div>
{other_tool("hook-maker")}
</div>'''


def hooks_body():
    return f'''
<div class="ft" data-ft="hooks">
<section class="lp-hero"><span class="kicker">🪝 Free tool · No sign-up</span>
  <h1>Hook Maker: 10 opening lines for your next video</h1>
  <p class="lede">Tell us about one video. We write a prompt that gets your AI to try 10 different buyer psychology triggers, not 10 versions of the same line.</p></section>
<section class="ft-sec">
  {field("ft-t", "What's the video about?", "e.g. why custom cakes need two weeks' notice")}
  {field("ft-c", "Who is it for?", "e.g. parents planning a first birthday")}
  {field("ft-fact", "One true thing it can use", "e.g. I once remade a cake at 2am", True, "", 240)}
  {field("ft-lang", "Write the hooks in", "English", False, "English", 40)}
  <p class="fd-err" data-err hidden>Fill in the boxes marked in red first.</p>
  <button class="btn ft-wide" type="button" data-go>Make my prompt</button></section>
<div data-result hidden><section class="ft-sec"><h2>Get your 10 hooks</h2>
  <p class="muted">Pick the AI you use. We copy the prompt for you, so you only need to paste it.</p>
  {open_ai("hooks", "the hook prompt")}</section></div>
<section class="ft-sec"><h2>🧠 The 10 triggers it uses</h2><ul class="ft-tr" data-triggers></ul></section>
<section class="ft-sec ft-after"><h2>Want to use them yourself?</h2>
  <p>Our free PDF explains 7 triggers, with 14 hooks and 7 ready-to-film scripts. It takes an email to get it.</p>
  <a class="btn btn-line" href="/en/free/free7/?from=ft-hooks" data-out="ft-free7">Get the free PDF →</a></section>
{other_tool("64-ideas")}
</div>'''


def pages(page, version):
    """[(rel, html)] for English. No Chinese version yet: the language button goes to the Chinese home page instead of a missing page."""
    out = []
    for key, title, desc, body in (
            ("64-ideas", "Free Video Idea Generator for Small Business: 64 Ideas", "Put in 8 things you sell and 8 kinds of customers, and get a detailed AI prompt that writes 64 video topics for your business. Free, no sign-up.", ideas_body()),
            ("hook-maker", "Free Hook Generator: 10 Video Hooks Based on Buyer Psychology", "Type a topic and who it's for, and get an AI prompt that writes 10 opening lines, each built on a different buyer psychology trigger. Free, no sign-up.", hooks_body())):
        rel = f"free/{key}/"
        h = page("en", rel, title, desc, body, "", pop=False)
        zh = f"/zh/{rel}"
        import re
        h = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*' + re.escape(zh) + '">', "", h).replace(f'href="{zh}"', 'href="/zh/"')
        assert zh not in h
        h = h.replace("</body>", f'<script src="/lp/free-tools.js?v={version}" defer></script>\n</body>')
        out.append((rel, h))
    return out
