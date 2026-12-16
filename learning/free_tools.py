"""Free tools for small business owners (16 Dec 2026): /en/free/64-ideas/ and /en/free/hook-maker/.
Both are cut down from the Script System (8x8 topic grid, psychology triggers) but answer straight away: no sign-up, no AI call,
nothing typed leaves the phone. Logic: static/free-tools.js. English only for now."""
from html import escape as esc

TOOLS = {
    "64-ideas": ("🎯", "64 Video Ideas", "8 things you sell × 8 kinds of customers = 64 video ideas for your business."),
    "hook-maker": ("🪝", "Hook Maker", "Type a topic, get 10 opening lines built on buyer psychology."),
}


def other_tool(key):
    ic, name, desc = TOOLS[key]
    return (f'<a class="next" href="/en/free/{key}/" data-out="ft-{key}"><span class="next-k">Free tool</span><b>{ic} {esc(name)}</b>'
            f'<span class="next-m">{esc(desc)}</span></a>')


def ideas_body():
    return f'''
<div class="ft" data-ft="ideas">
<section class="lp-hero"><span class="kicker">🎯 Free tool · No sign-up</span>
  <h1>64 video ideas for your business</h1>
  <p class="lede">Put in 8 things you sell or do and 8 kinds of customers. You get 64 ideas, each with an opening line and what to film.</p></section>
<section class="ft-sec"><h2><i>1</i> What's your business?</h2>
  <p class="muted">Pick the closest one and we'll fill in the squares. You can change every box.</p>
  <div class="ft-chips" data-presets></div></section>
<div data-step2 hidden>
<section class="ft-sec"><h2><i>2</i> What you sell or do</h2>
  <p class="muted">Tap a box to make it yours. Use the words your customers use.</p>
  <div class="ft-sq" data-sq="t"></div></section>
<section class="ft-sec"><h2><i>3</i> Who buys from you</h2>
  <p class="muted">Be specific: "parents with a baby" works better than "everyone".</p>
  <div class="ft-sq" data-sq="c"></div>
  <p class="fd-err" data-err hidden>Fill in all 16 boxes first. The empty ones are marked in red.</p>
  <button class="btn ft-wide" type="button" data-go>Show my 64 ideas</button></section>
</div>
<div data-result hidden>
<section class="ft-sec" data-grid-top><h2>Your 64 ideas</h2>
  <p class="muted">Each row is something you sell, each column is a customer. Tap any square.</p>
  <div class="ft-64" data-64 role="group" aria-label="64 ideas"></div>
  <div class="ft-key" data-key></div>
  <div class="ft-card" data-card aria-live="polite"></div>
  <button class="btn btn-line ft-wide" type="button" data-copy64>Copy all 64 ideas</button></section>
<section class="ft-sec ft-14" data-14top><h2>📅 Your next 14 videos</h2>
  <p class="muted">A balanced two weeks: every topic, every customer and every type of video shows up at least once.</p>
  <ol class="ft-days" data-days></ol>
  <div class="ft-row"><button class="btn" type="button" data-copy14>Copy all 14</button><button class="btn btn-line" type="button" data-again>🔀 Pick 14 others</button></div></section>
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
  <p class="lede">Each line uses a different reason people stop and buy, and we tell you which one.</p></section>
<section class="ft-sec"><label class="ft-l" for="ft-t">What's the video about?</label>
  <input class="ft-in" id="ft-t" maxlength="60" placeholder="e.g. birthday cakes" autocomplete="off">
  <label class="ft-l" for="ft-c">Who is it for?</label>
  <input class="ft-in" id="ft-c" maxlength="60" placeholder="e.g. busy parents" autocomplete="off">
  <p class="fd-err" data-err hidden>Fill in both boxes first.</p>
  <button class="btn ft-wide" type="button" data-go>Make 10 hooks</button></section>
<div data-result hidden><section class="ft-sec"><h2>Your 10 hooks</h2>
  <p class="muted">Swap anything in [brackets] for your own real number or fact. If it isn't true for you, skip that line.</p>
  <ol class="ft-hooks" data-hooks></ol>
  <div class="ft-row"><button class="btn" type="button" data-copyall>Copy all 10</button><button class="btn btn-line" type="button" data-again>🔀 Give me 10 more</button></div></section>
<section class="ft-sec ft-after"><h2>Want to know why these work?</h2>
  <p>Our free PDF explains 7 of these triggers, with 14 hooks and 7 ready-to-film scripts. It takes an email to get it.</p>
  <a class="btn btn-line" href="/en/free/free7/?from=ft-hooks" data-out="ft-free7">Get the free PDF →</a></section></div>
{other_tool("64-ideas")}
</div>'''


def pages(page, version):
    """[(rel, html)] for English. No Chinese version yet: the language button goes to the Chinese home page instead of a missing page."""
    out = []
    for key, title, desc, body in (
            ("64-ideas", "Free Video Idea Generator for Small Business: 64 Ideas", "Put in 8 things you sell and 8 kinds of customers, and get 64 video ideas with opening lines and what to film. Free, no sign-up.", ideas_body()),
            ("hook-maker", "Free Hook Generator: 10 Video Hooks Based on Buyer Psychology", "Type a topic and who it's for, and get 10 opening lines, each built on a different buyer psychology trigger. Free, no sign-up.", hooks_body())):
        rel = f"free/{key}/"
        h = page("en", rel, title, desc, body, "", pop=False)
        zh = f"/zh/{rel}"
        import re
        h = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*' + re.escape(zh) + '">', "", h).replace(f'href="{zh}"', 'href="/zh/"')
        assert zh not in h
        h = h.replace("</body>", f'<script src="/lp/free-tools.js?v={version}" defer></script>\n</body>')
        out.append((rel, h))
    return out
