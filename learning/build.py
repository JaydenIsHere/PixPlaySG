"""Build PixPlay Learning (static, bilingual) into the React site's public/ folder.

Run:  python3 learning/build.py
Writes public/en/, public/zh/, public/lp/ (assets) and public/sitemap.xml. Vite copies public/ into dist/ on build,
and Netlify serves these static files before the React catch-all (netlify.toml sends "/" to /zh/ or /en/).
Content lives in content.py (UI text, paths, tools) and guides.py (the guides).
"""
import html
import json
import re
import datetime
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import LANGS, SITE, UI, PATHS, TOOLS, TOOL_CATS, TESTING, DISCLOSURE, TYPES, ABOUT, FREE_PDF, FREE_NOTES, POPUP_UNTIL, OWN_MAILER  # noqa: E402
from guides import GUIDES  # noqa: E402
from workflow_guides import WF_HUB, WF_STEPS, ELEMENTS  # noqa: E402
import media  # noqa: E402
from tools_data import GUIDE_TOOLS, TOOL_GROUPS, PERSONAS, DEEP
from brand_links import autolink, brand_href, reset_seen  # noqa: E402
from landing import LP  # noqa: E402

media.apply(GUIDES)

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(os.path.dirname(HERE), "public")
VERSION = "24"
TRACK_FILE = os.path.join(HERE, "stats_url.txt")
TRACK_URL = open(TRACK_FILE).read().strip() if os.path.exists(TRACK_FILE) else ""
# Newsletter form (Kit): put the form's action URL from Kit's embed code in newsletter_action.txt. Hidden until then.
NL_FILE = os.path.join(HERE, "newsletter_action.txt")
NL_ACTION = open(NL_FILE).read().strip() if os.path.exists(NL_FILE) else ""
TOOL_BY_KEY = {t["key"]: t for t in TOOLS}
PATH_BY_KEY = {p["key"]: p for p in PATHS}
GT = {t["key"]: t for t in GUIDE_TOOLS}
esc = html.escape
CUR = ' aria-current="page"'
BLANK = ' target="_blank" rel="noopener"'

ICONS = {
    "home": '<svg viewBox="0 0 24 24"><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></svg>',
    "missions": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/></svg>',
    "library": '<svg viewBox="0 0 24 24"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5zM4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/></svg>',
    "tools": '<svg viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/></svg>',
    "saved": '<svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4.5L6 21z"/></svg>',
    "share": '<svg viewBox="0 0 24 24"><path d="M12 3v13M7 8l5-5 5 5M5 14v6h14v-6"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg>',
}


# ------------------------------------------------------------------------------------------------ helpers
def url(lang, rel=""):
    return f"/{lang}/{rel}" if rel else f"/{lang}/"


def lesson_list(path):
    """[(slug, live, en_title, zh_title)] for a path."""
    out = []
    for item in path["lessons"]:
        if isinstance(item, str):
            g = GUIDES[item]
            out.append((item, True, g["en"]["title"], g["zh"]["title"]))
        else:
            slug, en, zh = item
            out.append((slug, slug in GUIDES, en, zh))
    return out


def find_lesson(slug):
    for p in PATHS:
        for s, live, en, zh in lesson_list(p):
            if s == slug:
                return p, live, {"en": en, "zh": zh}
    raise KeyError(slug)


def live_slugs(path):
    return [s for s, live, _, _ in lesson_list(path) if live]


def tool_href(t):
    return t["ref"] or t["url"]


def tool_rel(t):
    return "sponsored noopener" if t["ref"] else "noopener"


def promo_html(lang, t):
    """Promo-code box for a tool (tools_data "promo"): code with a copy button + the offer terms."""
    pr = t.get("promo") or next((x.get("promo") for x in GUIDE_TOOLS if x["key"] == t["key"]), None)
    offers = t.get("offers") or next((x.get("offers") for x in GUIDE_TOOLS if x["key"] == t["key"]), None)
    if offers:  # partner offer links (e.g. ManyChat): a box of buttons instead of a code; expired ones disappear
        today = datetime.date.today().isoformat()
        live = [o for o in offers if not o.get("until") or o["until"] >= today]
        if live:
            lab = "Exclusive offers" if lang == "en" else "專屬優惠"
            note = ("Offers are applied on ManyChat's sign-up page; ManyChat sets the terms and can change them."
                    if lang == "en" else "優惠會在 ManyChat 的註冊頁面套用；條款由 ManyChat 決定，可能會調整。")
            btns = "".join(f'<a class="offer" href="{o["url"]}" target="_blank" rel="sponsored noopener" data-out="{o["id"]}">'
                           f'<b>{esc(o[lang][0])} ↗</b><small>{esc(o[lang][1])}</small></a>' for o in live)
            return (f'<div class="promo"><span class="promo-k">🎁 {lab} · {esc(t["name"])}</span>'
                    f'<div class="offers">{btns}</div><small>{note}</small></div>')
    if not pr:
        return ""
    lab = "Promo code" if lang == "en" else "優惠碼"
    u = UI[lang]
    return (f'<div class="promo"><span class="promo-k">🎁 {lab} · {esc(t["name"])}</span>'
            f'<div class="promo-row"><code class="promo-code">{esc(pr["code"])}</code>'
            f'<button class="copy-btn promo-copy" type="button" data-code="{esc(pr["code"])}" data-copied="{u["copy_done"]}">{u["copy"]}</button></div>'
            f'<small>{esc(pr[lang])}</small></div>')


def tool_card(lang, key):
    t, u = TOOL_BY_KEY[key], UI[lang]
    what, who = t[lang]
    badge = f'<span class="badge use">{u["we_use"]}</span>'
    plan = f'<span class="badge">{u["free_plan"] if t["free"] else u["paid_only"]}</span>'
    return f'''<div class="tool">
  <div class="tool-top"><b class="tool-name">{esc(t["name"])}</b>{badge}{plan}</div>
  <p>{autolink(esc(what), set(), lang)}</p>
  <p class="who">👉 {autolink(esc(who), set(), lang)}</p>
  <a class="btn btn-line" href="{tool_href(t)}" target="_blank" rel="{tool_rel(t)}" data-out="{key}">{u["visit"]} {esc(t["name"])} ↗</a>
  {promo_html(lang, t)}
</div>'''


def next_card(lang, slug):
    live = slug in GUIDES or find_lesson(slug)[1]  # any live article, or a mission lesson (may be "coming soon")
    u = UI[lang]
    if live:
        g = GUIDES[slug]
        return f'''<a class="next" href="{url(lang, "guides/" + slug + "/")}">
  <span class="next-k">{u["next"]}</span><b>{esc(g[lang]["title"])}</b><span class="next-m">{g["minutes"]} {u["min"]}</span>{ICONS["arrow"]}</a>'''
    return ""


def mission_card(lang, key):
    p, u = PATH_BY_KEY[key], UI[lang]
    title, desc, outcome = p[lang]
    return f'''<a class="mcard" href="{url(lang, "missions/" + key + "/")}" style="--c:{p["color"]}">
  <span class="mcard-k">🎯 {u["mission_label"]}</span>
  <span class="mcard-t"><span class="path-i">{p["icon"]}</span><b>{esc(title)}</b></span>
  <span class="mcard-g"><small>{u["you_get"]}:</small> {esc(outcome)}</span>
  <span class="btn">{u["start_mission"]} →</span>
</a>'''


def wf_label(lang, n):
    w = UI[lang]["wf"]
    return f"{w['step']} {n} {w['of']}" if lang == "zh" else f"{w['step']} {n} {w['of']}"


def toolbox_html(lang, items):
    w = UI[lang]["wf"]
    rows = []
    for item in items:
        name, link, en, zh, used = item[:5]
        sponsored = len(item) > 5 and item[5]  # referral/affiliate link: mark it for search engines
        if brand_href(name):  # one central link per brand (brand_links.py)
            link, sp = brand_href(name)
            sponsored = sponsored or sp
        badge = f'<span class="badge use">{w["use"]}</span>' if used else f'<span class="badge">{w["info"]}</span>'
        rows.append(f'<a class="tb-row" href="{link}" target="_blank" rel="{"sponsored noopener" if sponsored else "noopener"}" data-out="tb-{esc(name)}">'
                    f'<span class="tb-b"><b>{esc(name)}</b>{badge}<small>{esc(en if lang == "en" else zh)}</small></span>'
                    f'<span class="tb-go">↗</span></a>')
    return f'<div class="toolbox"><div class="tb-h">🧰 {w["tools"]}</div>{"".join(rows)}</div>'


PERSON = '<span class="ed-p"><i class="ed-head"></i><i class="ed-body"></i></span>'


def demo_html(lang, el):
    k, dm = el["key"], el["demo"][lang]
    if k == "sub":
        words = "".join(f'<span class="w" style="animation-delay:{i * 0.35:.2f}s">{esc(w)}</span>' for i, w in enumerate(dm.split()))
        inner = PERSON + f'<span class="ed-sub">{words}</span>'
    elif k == "card":
        inner = PERSON + f'<span class="ed-card"><b>{esc(dm[0])}</b><i>{esc(dm[1])}</i></span>'
    elif k == "broll":
        inner = (f'<span class="ed-scene s1">{PERSON}</span>'
                 f'<span class="ed-scene s2"><span class="ed-prop">☕️</span><span class="ed-tag">{esc(dm)}</span></span>')
    elif k == "tr":
        inner = (f'<span class="ed-track"><span class="ed-pane a"><i class="ed-bg office"></i>{PERSON}</span>'
                 f'<span class="ed-pane b"><i class="ed-bg outdoor"></i>{PERSON}</span></span>')
    elif k == "sfx":
        bars = "".join(f'<i style="animation-delay:{i * 0.12:.2f}s"></i>' for i in range(7))
        inner = PERSON + f'<span class="ed-ding">{esc(dm)}</span><span class="ed-wave">{bars}</span>'
    elif k == "bgm":
        notes = "".join(f'<i style="animation-delay:{i * 0.6:.1f}s;left:{18 + i * 24}%">{n}</i>' for i, n in enumerate("♪♫♪♬"))
        inner = PERSON + f'<span class="ed-notes">{notes}</span><span class="ed-vol"><b></b></span>'
    elif k == "vfx":
        inner = f'<span class="ed-zoom">{PERSON}</span>'
    else:
        rows = "".join(f'<span class="ed-li" style="animation-delay:{0.4 + i * 0.5:.1f}s"><b>✓</b>{esc(x)}</span>' for i, x in enumerate(dm))
        inner = PERSON + f'<span class="ed-list">{rows}</span>'
    return f'<div class="ed ed--{k}" role="img" aria-label="{esc(el[lang][0])}">{inner}</div>'


def kit_demo(k, d):
    """Small animated demo for one brand-kit item (key k, demo labels d)."""
    if k == "logo":
        vs = "".join(f'<span class="kd-v v{i}"><span class="kd-mark">P</span><small>{esc(x)}</small></span>' for i, x in enumerate(d))
        return f'<div class="kd kd--logo">{vs}</div>'
    if k == "color":
        sw = "".join(f'<span class="kd-sw" style="--c:{c};animation-delay:{i * 0.3:.1f}s"><i></i><b>{esc(n)}</b><small>{c}</small></span>'
                     for i, (n, c) in enumerate(d))
        return f'<div class="kd kd--color">{sw}</div>'
    if k == "font":
        return (f'<div class="kd kd--font"><span class="kd-h">{esc(d[0])}</span><span class="kd-b">{esc(d[1])}</span>'
                f'<span class="kd-lab"><small>{esc(d[2])}</small><small>{esc(d[3])}</small></span></div>')
    if k == "sub":
        words = "".join(f'<span class="w{" hl" if i == len(d[0].split()) - 1 else ""}">{esc(w)}</span>' for i, w in enumerate(d[0].split()))
        return (f'<div class="kd kd--sub"><div class="ed ed--sub kd-phone">{PERSON}<span class="ed-sub">{words}</span></div>'
                f'<small class="kd-note">{esc(d[1])}</small></div>')
    ts = "".join(f'<b class="kd-t t{i}">{esc(t)}</b>' for i, t in enumerate(d))
    return f'<div class="kd kd--thumb"><div class="kd-frame">{PERSON}<span class="kd-titles">{ts}</span><span class="kd-logo">P</span></div></div>'


def kit_html(items, lang):
    cards = []
    for n, (k, title, desc, demo) in enumerate(items, 1):
        cards.append(f'''<div class="kit-card">
  <h3><span class="el-n">{n}</span>{esc(title)}</h3>
  <div role="img" aria-label="{esc(title)}">{kit_demo(k, demo)}</div>
  <p>{autolink(desc, set(), lang)}</p>
</div>''')
    return f'<div class="kit-cards">{"".join(cards)}</div>'


def deliver_top(L, m):
    """Top-down setup: camera on tripod, tablet next to it (A), light, presenter. m = 'a' or 'b'."""
    head_rot = "rotate(12 100 150)" if m == "a" else ""
    target = (128, 36) if m == "a" else (100, 34)
    tablet = (f'<g transform="rotate(-10 128 31)"><rect x="115" y="26" width="26" height="9" rx="2" class="dl-tab"/></g>'
              f'<text x="146" y="22" class="dl-lab" text-anchor="start">{esc(L["tablet"])}</text>') if m == "a" else ""
    return f'''<svg viewBox="0 0 200 200" class="dl-svg" aria-hidden="true">
<rect x="1" y="1" width="198" height="198" rx="14" class="dl-floor"/>
<polygon points="100,34 52,176 148,176" class="dl-fov"/>
<circle cx="34" cy="62" r="11" class="dl-light"/><text x="34" y="86" class="dl-lab" text-anchor="middle">{esc(L["light"])}</text>
<rect x="88" y="26" width="24" height="9" rx="2" class="dl-cam"/><circle cx="100" cy="30.5" r="2.2" class="dl-lens"/>
<text x="100" y="18" class="dl-lab" text-anchor="middle">{esc(L["camera"])}</text>
{tablet}
<g class="dl-who dl-who--{m}">
  <line x1="100" y1="146" x2="{target[0]}" y2="{target[1]}" class="dl-sight"/>
  <ellipse cx="100" cy="158" rx="30" ry="11" class="dl-body"/>
  <g transform="{head_rot}"><circle cx="100" cy="150" r="13" class="dl-head"/><path d="M95 138 L100 131 L105 138 Z" class="dl-nose"/></g>
  <text x="100" y="186" class="dl-lab dl-you" text-anchor="middle">{esc(L["you"])}</text>
</g>
<text x="182" y="116" class="dl-lab dl-dist" text-anchor="end">{esc(L["dist"])}</text>
</svg>'''


def deliver_cam(L, m):
    """What the camera sees: vertical frame with the presenter; A reads a tablet beside the lens, B looks into the lens."""
    px, py = (1.1, -0.6) if m == "a" else (0, 0)
    side = ""
    if m == "a":
        lines = "".join(f'<rect x="122" y="{10 + i * 8}" width="{26 - (i % 3) * 6}" height="3" rx="1.5" class="dl-line"/>' for i in range(10))
        side = (f'<rect x="116" y="2" width="38" height="56" rx="5" class="dl-tabv"/>'
                f'<clipPath id="dlclip"><rect x="118" y="6" width="34" height="48"/></clipPath>'
                f'<g clip-path="url(#dlclip)"><g class="dl-scroll">{lines}</g></g>')
    hand = '<g class="dl-hand"><circle cx="82" cy="150" r="7" class="dl-skin"/></g>' if m == "b" else ""
    return f'''<svg viewBox="0 0 160 200" class="dl-svg" aria-hidden="true">
<rect x="2" y="2" width="108" height="192" rx="14" class="dl-frame"/>
<circle cx="56" cy="10" r="2" class="dl-lensv"/>
<g class="dl-rec"><circle cx="16" cy="20" r="3.5"/><text x="23" y="23" class="dl-reclab">REC</text></g>
<g class="dl-pres dl-pres--{m}">
  <path d="M18 194 Q20 140 56 134 Q92 140 94 194 Z" class="dl-shirt"/>
  <g class="{"dl-tilt" if m == "a" else ""}">
    <circle cx="56" cy="96" r="24" class="dl-skin"/>
    <path d="M32 92 Q34 66 56 68 Q80 66 80 92 Q72 78 56 80 Q40 78 32 92 Z" class="dl-hair"/>
    <circle cx="47" cy="98" r="3.6" class="dl-eye"/><circle cx="65" cy="98" r="3.6" class="dl-eye"/>
    <circle cx="{47 + px}" cy="{98 + py}" r="1.9" class="dl-pupil"/><circle cx="{65 + px}" cy="{98 + py}" r="1.9" class="dl-pupil"/>
    <ellipse cx="56" cy="110" rx="5" ry="2.4" class="dl-mouth"/>
  </g>
  {hand}
</g>
{side}
</svg>'''


def deliver_html(L):
    cards = []
    for m in ("a", "b"):
        cards.append(f'''<div class="dl-card">
  <h3><span class="el-n">{m.upper()}</span>{esc(L[m])}</h3>
  <div class="dl-pair">
    <figure><figcaption>{esc(L["top"])}</figcaption>{deliver_top(L, m)}</figure>
    <figure><figcaption>{esc(L["cam"])}</figcaption>{deliver_cam(L, m)}</figure>
  </div>
  <p>{L[m + "_cap"]}</p>
</div>''')
    return f'<div class="dl-cards" role="img" aria-label="{esc(L["a"])} / {esc(L["b"])}">{"".join(cards)}</div>'


def elements_html(lang):
    w = UI[lang]["wf"]
    cards = []
    for n, el in enumerate(ELEMENTS, 1):
        title, desc, tip = el[lang]
        cards.append(f'''<div class="el-card">
  <h3><span class="el-n">{n}</span>{esc(title)}</h3>
  {demo_html(lang, el)}
  <p>{autolink(esc(desc), set(), lang)}</p>
  <p class="el-tip">💡 <b>{w["tip"]}：</b>{autolink(esc(tip), set(), lang)}</p>
</div>''')
    return f'<p class="muted el-note">{esc(w["demo"])}</p><div class="el-cards">{"".join(cards)}</div>'


def steps_html(lang):
    w = UI[lang]["wf"]
    cards = []
    for n, slug in enumerate(WF_STEPS, 1):
        g = GUIDES[slug]
        title = g[lang]["title"].split("：", 1)[-1].split(": ", 1)[-1]
        cards.append(f'<a class="wf-card" href="{url(lang, "guides/" + slug + "/")}" data-row="{slug}">'
                     f'<span class="wf-n">{n}</span><span class="wf-b"><b>{esc(title)}</b><small>{esc(g[lang]["desc"])}</small>'
                     f'<span class="wf-go">{w["read"]} →</span></span><span class="row-done">✓</span></a>')
    return f'<div class="wf-cards">{"".join(cards)}</div>'


def stepnav_html(lang, slug):
    w = UI[lang]["wf"]
    i = WF_STEPS.index(slug)
    if i + 1 < len(WF_STEPS):
        nx = GUIDES[WF_STEPS[i + 1]]
        return (f'<a class="next" href="{url(lang, "guides/" + nx["slug"] + "/")}"><span class="next-k">{w["next"]} · {wf_label(lang, i + 2)}</span>'
                f'<b>{esc(nx[lang]["title"])}</b><span class="next-m">{nx["minutes"]} {UI[lang]["min"]}</span>{ICONS["arrow"]}</a>')
    return (f'<a class="next" href="{url(lang, "guides/" + WF_HUB + "/")}"><span class="next-k">🎉</span>'
            f'<b>{esc(w["done"])}</b>{ICONS["arrow"]}</a>')


def render_blocks(lang, slug, blocks):
    u, out, chk = UI[lang], [], 0
    L = lambda t: autolink(t, set(), lang)  # noqa: E731  every brand mention becomes a link
    for b in blocks:
        kind = b[0]
        if kind == "p":
            out.append(f"<p>{L(b[1])}</p>")
        elif kind == "h2":
            out.append(f"<h2>{esc(b[1])}</h2>")
        elif kind == "h3":
            out.append(f'<h3 class="sub">{esc(b[1])}</h3>')
        elif kind in ("ul", "ol"):
            out.append(f"<{kind}>" + "".join(f"<li>{L(x)}</li>" for x in b[1]) + f"</{kind}>")
        elif kind == "tip":
            out.append(f'<div class="note tip">💡 <div>{L(b[1])}</div></div>')
        elif kind == "warn":
            out.append(f'<div class="note warn">⚠️ <div>{L(b[1])}</div></div>')
        elif kind == "copy":
            out.append(f'''<div class="copybox"><div class="copy-head"><span>{L(esc(b[1]))}</span>
<button class="copy-btn" type="button" data-copied="{u["copy_done"]}">{u["copy"]}</button></div><pre>{esc(b[2])}</pre></div>''')
        elif kind == "check":
            items = []
            for x in b[1]:
                items.append(f'<label class="chk"><input type="checkbox" data-chk="{slug}:{chk}"><span>{L(esc(x))}</span></label>')
                chk += 1
            out.append(f'<div class="checklist"><div class="checklist-h">✅ {u["checklist"]}</div>{"".join(items)}</div>')
        elif kind == "table":
            head = "".join(f"<th>{L(esc(h))}</th>" for h in b[1])
            rows = "".join("<tr>" + "".join(f"<td>{L(esc(c))}</td>" for c in r) + "</tr>" for r in b[2])
            out.append(f'<div class="tbl"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
        elif kind == "tool":
            out.append(tool_card(lang, b[1]))
        elif kind == "next":
            out.append(next_card(lang, b[1]))
        elif kind == "freenote":  # free Payhip note box (content.FREE_NOTES); hidden until the note has a url
            n = next((x for x in FREE_NOTES if x["id"] == b[1]), None)
            if n and n["url"]:
                k = "🎁 免費下載" if lang == "zh" else "🎁 Free download"
                cta = "免費下載" if lang == "zh" else "Get it free"
                out.append(f'<section class="free" style="margin:28px 0"><span class="kicker">{k} · {esc(n[lang][0])}</span>'
                           f'<h2>{esc(n[lang][1])}</h2><p>{esc(n[lang][2])}</p>'
                           f'<a class="btn" href="{note_url(n, lang)}"{note_tgt()} data-out="free-{n["id"]}">{cta} ↗</a></section>')
        elif kind == "img":
            out.append(media.photo(lang, b[1]))
        elif kind == "fig":
            out.append(media.fig(lang, b[1]))
        elif kind == "cta":
            out.append(f'<p class="cta-wrap"><a class="btn cta-big" href="{b[2]}" target="_blank" rel="sponsored noopener" '
                       f'data-out="cta-{slug}">{esc(b[1])} ↗</a></p>')
        elif kind == "pic":
            out.append(f'<figure class="shot"><img src="{b[1]}" alt="{esc(b[2])}" loading="lazy" decoding="async">'
                       f'<figcaption>{esc(b[2])}</figcaption></figure>')
        elif kind == "btsone":
            img = media.local_img(lang, b[1], "(min-width: 800px) 420px, 100vw", 'class="tall" loading="lazy"')
            out.append(f'<figure class="shot">{img}<figcaption>{esc(b[2])}</figcaption></figure>')
        elif kind == "bts":
            imgs = "".join("<figure>" + media.local_img(lang, k, "(min-width: 800px) 250px, 33vw", 'loading="lazy"') + "</figure>"
                           for k in b[1])
            out.append(f'<div class="bts">{imgs}</div><p class="bts-cap">{esc(b[2])}</p>')
        elif kind == "embed":
            out.append(f'<figure class="yt"><div class="yt-box"><iframe src="https://www.youtube-nocookie.com/embed/{b[1]}" '
                       f'title="{esc(b[2])}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" '
                       f'allowfullscreen></iframe></div><figcaption>{esc(b[2])}</figcaption></figure>')
        elif kind == "toolbox":
            out.append(toolbox_html(lang, b[1]))
        elif kind == "media":
            pass  # filled in later; listed in learning/PRODUCTION.md
        elif kind == "promo":
            out.append(promo_html(lang, TOOL_BY_KEY[b[1]]))
        elif kind == "deliver":
            out.append(deliver_html(b[1]))
        elif kind == "kit":
            out.append(kit_html(b[1], lang))
        elif kind == "elements":
            out.append(elements_html(lang))
        elif kind == "steps":
            out.append(steps_html(lang))
        elif kind == "mission":
            pass
        elif kind == "faq":  # [(question, answer html)], shown as plain Q&A and sent to Google as FAQPage data
            out.append(f'<h2>{"FAQ" if lang == "en" else "常見問答"}</h2><div class="faq">' + "".join(f'<h3 class="sub">{esc(q)}</h3><p>{L(a)}</p>' for q, a in b[1]) + "</div>")
        else:
            raise ValueError(kind)
    return "\n".join(out)


def guide_index(lang):
    return [{"slug": s, "title": g[lang]["title"], "min": g["minutes"], "url": url(lang, f"guides/{s}/")}
            for s, g in GUIDES.items()]


# ------------------------------------------------------------------------------------------------ page shell
TABS = (("home", ""), ("workflow", "library/?type=workflow"), ("affiliate", "library/?type=affiliate"), ("tools", "tools/"), ("about", "about/"), ("saved", "saved/"))


def popup(lang):
    """Leave-page / end-of-page pop-up offering the free notes (shown by app.js once, from the third visit)."""
    notes = [n for n in FREE_NOTES if n["url"]]
    if not notes or (POPUP_UNTIL and POPUP_UNTIL < datetime.date.today().isoformat()):
        return ""
    zh = lang == "zh"
    d = datetime.date.fromisoformat(POPUP_UNTIL) if POPUP_UNTIL else None
    until = ("免費" if zh else "Free") if not d else f"{d.month} 月 {d.day} 日前免費" if zh else f"Free until {d.day} {d.strftime('%b')}"
    cards = "".join(
        f'<a class="pop-card" href="{note_url(n, lang)}"{note_tgt()} data-out="pop-{n["id"]}">'
        f'<span class="pop-i">{n["icon"]}</span><span><small>{esc(n[lang][0])}</small><b>{esc(n[lang][1])}</b>'
        f'<span>{esc(n[lang][2])}</span></span><span class="btn">{"免費下載" if zh else "Get it free"} ↗</span></a>' for n in notes)
    head = "等等，先帶走一份免費資料" if zh else "Before you go: grab a free playbook"
    sub = ("對內容策略或聯盟行銷有興趣？選一份，留下 email 就能下載。" if zh else
           "Into content strategy or affiliate marketing? Pick one. Enter your email " + ("" if OWN_MAILER else "on Payhip ") + "and it's yours.")
    return (f'<div class="pop" data-pop data-until="{POPUP_UNTIL}" hidden><div class="pop-bg" data-pop-close></div>'
            f'<div class="pop-box" role="dialog" aria-modal="true" aria-label="{esc(head)}">'
            f'<button class="pop-x" type="button" data-pop-close aria-label="{"關閉" if zh else "Close"}">×</button>'
            f'<span class="kicker">🎁 {until}</span><h2>{esc(head)}</h2><p>{esc(sub)}</p>{cards}'
            f'<button class="pop-no" type="button" data-pop-close>{"不用了，謝謝" if zh else "No thanks"}</button></div></div>')


def page(lang, rel, title, desc, body, tab, extra_head="", og=None, og_type="website", pop=True):
    reset_seen()  # body is already built: the next page starts linking brands afresh
    u = UI[lang]
    other = "zh" if lang == "en" else "en"
    full_title = title if title.startswith("PixPlay") else f"{title} · PixPlay Learning"
    links = "".join(
        f'<a href="{url(lang, r)}" class="nlink{" on" if tab == k else ""}"{CUR if tab == k else ""}'
        f'{" data-saved-link" if k == "saved" else ""}>{u["tab_" + k]}</a>' for k, r in TABS)
    alts = "".join(f'<link rel="alternate" hreflang="{UI[l]["html_lang"]}" href="{SITE}{url(l, rel)}">' for l in LANGS)
    tjson = json.dumps({k: u[k] for k in ("save", "saved", "copied", "done_of")}, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="{u["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{url(lang, rel)}">
{alts}<link rel="alternate" hreflang="x-default" href="{SITE}/en/{rel}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="PixPlay Learning">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE}{url(lang, rel)}">
<meta property="og:image" content="{og or SITE + "/lp/og.png"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="PixPlay">
<link rel="manifest" href="/lp/manifest.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="/lp/icon-32.png">
<link rel="apple-touch-icon" href="/lp/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/lp/app.css?v={VERSION}">
{extra_head}</head>
<body data-lang="{lang}">
<header class="top">
  <a class="logo" href="{url(lang)}" aria-label="PixPlay Learning"><img src="/lp/logo.png" alt="PixPlay" width="120" height="25"><span>Learning</span></a>
  <nav class="nav" aria-label="PixPlay Learning">{links}</nav>
  <div class="top-r">
    <a class="lang" href="{url(other, rel)}" hreflang="{UI[other]["html_lang"]}" aria-label="{u["other_lang_label"]}" data-lang-switch="{other}">{u["other_lang"]}</a>
    <details class="menu"><summary aria-label="{u["menu"]}"><i></i><i></i><i></i></summary><nav class="menu-p">{links}</nav></details>
  </div>
</header>
<main class="wrap">
{body}
<footer class="foot">
  <p>{u["footer_note"]}</p>
  <p><a href="{url(lang, "about/")}">{u["about"]}</a> · <a href="{url(lang, "disclosure/")}">{u["disclosure_link"]}</a> · <a href="/services">{u["services"]}</a> · <a href="/privacy-policy">{u["privacy"]}</a></p>
</footer>
</main>
<div class="toast" role="status" aria-live="polite"></div>
{popup(lang) if pop else ""}
<script>window.PL={{lang:"{lang}",track:"{TRACK_URL}",t:{tjson}}};</script>
<script src="/lp/app.js?v={VERSION}" defer></script>
</body>
</html>
'''


# ------------------------------------------------------------------------------------------------ pieces
def progress(slugs, total=None, ring=False):
    total = total if total is not None else len(slugs)
    if ring:
        return f'<span class="ring" data-progress="{",".join(slugs)}" data-total="{total}"><span class="prog-t"></span></span>'
    return (f'<div class="prog" data-progress="{",".join(slugs)}" data-total="{total}">'
            f'<div class="bar"><i></i></div><span class="prog-t"></span></div>')


def type_tag(lang, kind):
    t = TYPES[kind]
    return f'<span class="tag" style="--c:{t["color"]}">{esc(t[lang])}</span>'


def article_card(lang, g):
    u = UI[lang]
    img = media.thumb(g["cover"]) if g.get("cover") else ""
    return (f'<a class="acard" href="{url(lang, "guides/" + g["slug"] + "/")}" data-row="{g["slug"]}" data-type="{g["kind"]}">{img}'
            f'<span class="acard-top">{type_tag(lang, g["kind"])}<span class="row-done">✓</span></span>'
            f'<b>{esc(g[lang]["title"])}</b><small>{esc(g[lang]["desc"])}</small>'
            f'<span class="acard-m">{g["minutes"]} {u["min"]}</span></a>')


def by_date():
    return sorted(GUIDES.values(), key=lambda g: (g["date"], g["kind"] != "guide"), reverse=True)


# ------------------------------------------------------------------------------------------------ trust: dates, author, schema (7 Dec 2026)
AUTHOR = {
    "name": "PixPlaySG",
    "photo": "/lp/bts-crew-600.jpg",
    "en": {"by": "Written by", "role": "Content studio, Singapore",
           "bio": "We script, film and edit videos for businesses, and build our own AI tools for that work. "
                  "These guides cover what we use in our own work. Prices and plan limits are checked against "
                  "each tool's official pages on the date shown.",
           "more": "About us and how we pick tools", "pub": "Published", "upd": "Updated"},
    "zh": {"by": "作者", "role": "新加坡內容製作團隊",
           "bio": "我們幫企業寫腳本、拍片、剪片，也自己開發做內容用的 AI 工具。這裡的教學都是我們工作中實際在用的方法。"
                  "價格和方案限制以標示日期當天的官方頁面為準。",
           "more": "關於我們、我們怎麼挑工具", "pub": "發布", "upd": "更新"},
}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def fmt_date(lang, d):
    y, m, day = (int(x) for x in d.split("-"))
    return f"{y}年{m}月{day}日" if lang == "zh" else f"{day} {MONTHS[m - 1]} {y}"


def dates_html(lang, g):
    a = AUTHOR[lang]
    pub = f'{a["pub"]} <time datetime="{g["date"]}">{fmt_date(lang, g["date"])}</time>'
    up = g.get("updated")
    if up and up != g["date"]:
        pub += f' · {a["upd"]} <time datetime="{up}">{fmt_date(lang, up)}</time>'
    return pub


def author_box(lang):
    a = AUTHOR[lang]
    return f'''<aside class="author">
  <img src="{AUTHOR["photo"]}" alt="" width="64" height="64" loading="lazy">
  <div><span class="author-k">{a["by"]}</span><b>{AUTHOR["name"]}</b> <span class="author-r">· {a["role"]}</span>
  <p>{esc(a["bio"])}</p><a href="{url(lang, "about/")}">{a["more"]} →</a></div>
</aside>'''


def article_schema(lang, g, og):
    G = g[lang]
    data = {"@context": "https://schema.org", "@type": "Article", "headline": G["title"], "description": G["desc"],
            "inLanguage": UI[lang]["html_lang"], "datePublished": g["date"], "dateModified": g.get("updated") or g["date"],
            "mainEntityOfPage": f"{SITE}{url(lang, 'guides/' + g['slug'] + '/')}",
            "author": {"@type": "Organization", "name": "PixPlaySG", "url": f"{SITE}{url(lang, 'about/')}"},
            "publisher": {"@type": "Organization", "name": "PixPlaySG", "logo": {"@type": "ImageObject", "url": f"{SITE}/lp/logo.png"}}}
    if og:
        data["image"] = og
    faq = [qa for b in G["blocks"] if b[0] == "faq" for qa in b[1]]
    faq_ld = ""
    if faq:
        fd = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": UI[lang]["html_lang"],
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faq]}
        faq_ld = f'<script type="application/ld+json">{json.dumps(fd, ensure_ascii=False)}</script>\n'
    return (f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n{faq_ld}'
            f'<meta property="article:published_time" content="{g["date"]}">\n')


def word_minutes():
    """Reading time from the real English word count (about 220 words a minute), not a hand-typed guess."""
    for s, g in GUIDES.items():
        h = render_blocks("en", s, g["en"]["blocks"]) + " " + g["en"]["desc"]
        text = re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S))
        g["words"] = len(text.split())
        g["minutes"] = max(2, round(g["words"] / 220))
    reset_seen()


# ------------------------------------------------------------------------------------------------ pages
import free_tools  # noqa: E402  (64 topics + hook maker, English only for now)


# Home (19 Dec 2026, owner: too many blogs on one page): 3 hand-picked guides + one tile per topic, not all 82 cards.
START_HERE = ["wf-1-brand-positioning", "hire-a-video-editor-on-fiverr", "what-is-metricool"]
HOME_UI = {
    "en": {"start_k": "Start here", "start_h": "Three guides worth your first 15 minutes",
           "start_p": "Our most complete, practical guides. If you only read three, read these.",
           "topics_h": "Browse by topic", "topics_p": "Pick what you're working on. Each topic opens its own page.",
           "n": "guides", "tools_n": "tools compared"},
    "zh": {"start_k": "從這裡開始", "start_h": "先花 15 分鐘看這三篇",
           "start_p": "我們最完整、最實用的指南。只看三篇的話，就看這三篇。",
           "topics_h": "依主題瀏覽", "topics_p": "選你現在在做的事，每個主題都有自己的頁面。",
           "n": "篇", "tools_n": "個工具比較"},
}


def home(lang):
    u, h = UI[lang], HOME_UI[lang]
    start = "".join(article_card(lang, GUIDES[x]) for x in START_HERE)
    tiles = []
    for k, t in TYPES.items():
        n = sum(1 for g in GUIDES.values() if g["kind"] == k)
        if not n:
            continue
        href = url(lang, "tools/") if k == "tools" else f'{url(lang, "library/")}?type={k}'
        count = f'{len(GUIDE_TOOLS)} {h["tools_n"]}' if k == "tools" else f'{n} {h["n"]}'
        tiles.append(f'<a class="topic" href="{href}" style="--c:{t["color"]}"><span class="topic-i">{t["icon"]}</span>'
                     f'<b>{esc(t[lang])}</b><small>{esc(t["d" + lang])}</small><span class="topic-n">{count} →</span></a>')
    cats = [f'''<section class="start">
  <span class="kicker">{h["start_k"]}</span><h2>{esc(h["start_h"])}</h2><p class="muted">{esc(h["start_p"])}</p>
  <div class="start-grid">{start}</div>
</section>
<section class="topics">
  <h2>{esc(h["topics_h"])}</h2><p class="muted">{esc(h["topics_p"])}</p>
  <div class="topic-grid">{"".join(tiles)}</div>
</section>''']
    work = "".join(
        f'<a class="work" href="{href}"{BLANK if href.startswith("http") else ""}>'
        f'<b>{esc(t)}</b><small>{esc(d)}</small></a>' for t, d, href in u["work_items"])
    body = f'''
<section class="hero">
  <div class="hero-txt">
    <h1>{esc(u["hero_h1a"])} <em>{esc(u["hero_h1b"])}</em></h1>
    <p class="lede">{esc(u["hero_lede"])}</p>
    <div class="cta">
      <a class="btn" href="{url(lang, "library/")}?type=workflow">✍️ {u["cta_mission"]}</a>
      <a class="btn btn-line" href="{url(lang, "tools/")}">🧰 {u["cta_library"]}</a>
    </div>
  </div>
  <div class="hero-pic">{media.hero(lang, "bts_script")}</div>
</section>
{free_tools.promo("home") if lang == "en" else ""}
<section class="cont" data-continue hidden>
  <h2 class="sec">{u["continue_h"]}</h2>
  <a class="cont-card" href="#"><span class="cont-t"></span>{ICONS["arrow"]}</a>
</section>
{"".join(cats)}
{newsletter(lang)}
<section class="svc">
  <div class="svc-txt">
    <span class="kicker">{u["svc_k"]}</span>
    <h2>{esc(u["svc_h"])}</h2>
    <p>{esc(u["svc_p"])}</p>
    <ul>{"".join(f"<li>{esc(x)}</li>" for x in u["svc_pts"])}</ul>
    <a class="btn" href="/services" data-out="services">{u["svc_cta"]} →</a>
  </div>
  {media.slideshow(lang)}
</section>
<section class="about-s">
  <h2>{esc(u["about_h"])}</h2>
  <p>{esc(u["about_short"])}</p>
  <a href="{url(lang, "about/")}">{u["about_more"]} →</a>
</section>
<section class="free">
  <span class="kicker">{u["free_h"]}</span>
  <h2>{esc(u["free_title"])}</h2>
  <p>{esc(u["free_body"])}</p>
  <a class="btn" href="{FREE_PDF}" target="_blank" rel="noopener" data-out="free-pdf">{u["free_cta"]} ↗</a>
</section>
<section>
  <h2 class="sec">{u["work_h"]}</h2>
  <div class="works">{work}</div>
</section>
<script type="application/json" id="pl-index">{json.dumps(guide_index(lang), ensure_ascii=False)}</script>
'''
    return page(lang, "", u["home_title"], u["home_desc"], body, "home")


def missions(lang):
    u = UI[lang]
    cards = []
    for p in PATHS:
        lessons, live = lesson_list(p), live_slugs(p)
        title, desc, outcome = p[lang]
        cards.append(
            f'<a class="path" href="{url(lang, "missions/" + p["key"] + "/")}" style="--c:{p["color"]}">'
            f'<span class="path-i">{p["icon"]}</span><span class="path-b"><b>{esc(title)}</b>'
            f'<small>{esc(desc)}</small><span class="path-g">🎯 {esc(outcome)}</span>'
            f'<span class="path-m">{len(lessons)} {u["steps"]}</span></span>{progress(live, len(lessons), ring=True)}</a>')
    body = f'''
<section class="page-h"><h1>{u["missions_h"]}</h1><p class="lede">{esc(u["missions_lede"])}</p></section>
<div class="paths">{"".join(cards)}</div>'''
    return page(lang, "missions/", u["missions_h"], u["missions_lede"], body, "missions")


def mission_page(lang, p):
    u = UI[lang]
    title, desc, outcome = p[lang]
    items = []
    for i, (slug, live, en, zh) in enumerate(lesson_list(p), 1):
        t = {"en": en, "zh": zh}[lang]
        if live:
            g = GUIDES[slug]
            items.append(f'<li><a class="lesson" href="{url(lang, "guides/" + slug + "/")}" data-row="{slug}">'
                         f'<span class="num">{i}</span><span class="lesson-b"><b>{esc(t)}</b>'
                         f'<small>{g["minutes"]} {u["min"]}</small></span>{ICONS["arrow"]}</a></li>')
        else:
            items.append(f'<li><div class="lesson soon"><span class="num">{i}</span><span class="lesson-b">'
                         f'<b>{esc(t)}</b><small>{u["coming"]}</small></span></div></li>')
    body = f'''
<a class="crumb" href="{url(lang, "missions/")}">← {u["missions_h"]}</a>
<section class="path-h" style="--c:{p["color"]}"><span class="path-i big">{p["icon"]}</span>
<span class="mcard-k">🎯 {u["mission_label"]}</span>
<h1>{esc(title)}</h1><p class="lede">{esc(desc)}</p>
<div class="goal"><b>{u["you_get"]}</b><p>{esc(outcome)}</p></div>
{progress(live_slugs(p), len(lesson_list(p)))}</section>
<ol class="lessons">{"".join(items)}</ol>'''
    return page(lang, f"missions/{p['key']}/", title, desc, body, "missions")


def library(lang):
    u = UI[lang]
    kinds = [k for k in TYPES if any(g["kind"] == k for g in GUIDES.values())]
    chips = f'<button class="fchip on" type="button" data-filter="all">{u["all"]}</button>' + "".join(
        f'<button class="fchip" type="button" data-filter="{k}" style="--c:{TYPES[k]["color"]}">{esc(TYPES[k][lang])}</button>' for k in kinds)
    cards = "".join(article_card(lang, g) for g in by_date())
    body = f'''
<section class="page-h"><h1>{u["library_h"]}</h1><p class="lede">{esc(u["library_lede"])}</p></section>
<div class="fchips" role="toolbar">{chips}</div>
<div class="acards" data-filtered>{cards}</div>'''
    return page(lang, "library/", u["library_h"], u["library_lede"], body, "library")


def guide_page(lang, g):
    u, G = UI[lang], g[lang]
    intro_html = autolink(esc(G["desc"]), set(), lang)  # intro first, so its brand mention gets the one link
    body_html = render_blocks(lang, g["slug"], G["blocks"])
    has_tools = 'rel="sponsored' in body_html or 'class="promo"' in body_html or any(b[0] in ("tool", "cta") for b in G["blocks"])
    disc = (f'<p class="disc">{esc(u["disclosure_short"])} <a href="{url(lang, "disclosure/")}">{u["disclosure_link"]}</a></p>'
            if has_tools else "")
    T = TYPES[g["kind"]]
    crumb = f'<a class="crumb" href="{url(lang, "library/")}?type={g["kind"]}">← {T["icon"]} {esc(T[lang])}</a>'
    related = [x for x in by_date() if x["kind"] == g["kind"] and x["slug"] != g["slug"]][:3]
    end_next = ""
    if related:
        end_next = (f'<h2 class="ready">{u["more_pillar"]}「{esc(T[lang])}」</h2><div class="acards">'
                    + "".join(article_card(lang, x) for x in related) + '</div>')
    done_l, done_d, tab = u["mark_read"], u["is_read"], g["kind"]
    if g["slug"] in WF_STEPS:
        n = WF_STEPS.index(g["slug"]) + 1
        crumb = (f'<a class="crumb" href="{url(lang, "guides/" + WF_HUB + "/")}">← {u["wf"]["hub"]}</a>'
                 f'<span class="wf-pill">{wf_label(lang, n)}</span>')
        end_next = stepnav_html(lang, g["slug"]) + end_next
    body = f'''
{crumb}
<article class="guide" data-guide="{g["slug"]}">
  {type_tag(lang, g["kind"])}
  <h1>{esc(G["title"])}</h1>
  <p class="meta">{dates_html(lang, g)} · {g["minutes"]} {u["min"]}</p>
  <div class="actions">
    <button class="act" type="button" data-save="{g["slug"]}">{ICONS["saved"]}<span>{u["save"]}</span></button>
    <button class="act" type="button" data-share>{ICONS["share"]}<span>{u["share"]}</span></button>
  </div>
  {media.photo(lang, g["cover"], cover=True) if g.get("cover") else ""}
  <p class="intro">{intro_html}</p>
  {disc}
  {body_html}
  <div class="end">
    <button class="btn done-btn" type="button" data-done="{g["slug"]}" data-label="{done_l}" data-donelabel="{done_d}">{done_l}</button>
    {end_next}
    <button class="btn btn-line share-end" type="button" data-share>{ICONS["share"]} {u["share"]}</button>
  </div>
  {author_box(lang)}
  {newsletter(lang)}
</article>'''
    og = (f"https://images.unsplash.com/photo-{media.PHOTOS[g['cover']]['id']}?w=1200&h=630&fit=crop&auto=format&q=75"
          if g.get("cover") else None)
    return page(lang, f"guides/{g['slug']}/", G["title"], G["desc"], body, tab, og=og, og_type="article",
                extra_head=article_schema(lang, g, og))


def plan_badge(lang, t):
    txt = t[lang]["plan"].lower()
    g = UI[lang]["tg"]
    if lang == "en":
        kind = "free" if txt.startswith("free plan") or txt.startswith("free if") or "limited free" in txt else ("trial" if "trial" in txt else "paid")
    else:
        kind = "free" if ("免費方案" in txt and "沒有免費方案" not in txt) or "免費；" in txt or "架設免費" in txt else ("trial" if "試用" in txt else "paid")
    return f'<span class="badge">{g[kind]}</span>'


def logo(t, size=40):
    return (f'<img class="logo-img" src="/lp/logo-{t["key"]}.png" width="{size}" height="{size}" '
            f'alt="{esc(t["name"])} logo" loading="lazy" decoding="async">')


def tool_tile(lang, t):
    grp = TOOL_GROUPS[t["group"]]
    return (f'<a class="tt" href="{url(lang, "tools/" + t["key"] + "/")}"><span class="tt-i">{logo(t)}</span>'
            f'<b>{esc(t["name"])}</b><small>{esc(grp[0] if lang == "en" else grp[1])}</small></a>')


def tool_btn(lang, t, cls="btn"):
    href = t["ref"] or t["url"]
    rel = "sponsored noopener" if t["ref"] else "noopener"
    return (f'<a class="{cls}" href="{href}" target="_blank" rel="{rel}" data-out="{t["key"]}">'
            f'{UI[lang]["tg"]["try"]} {esc(t["name"])} ↗</a>')


def newsletter(lang):
    if not NL_ACTION:
        return ""
    n = UI[lang]["nl"]
    return f'''<section class="nl" id="newsletter">
  <span class="kicker">✉️ {n["k"]}</span>
  <h2>{esc(n["h"])}</h2>
  <p>{esc(n["p"])}</p>
  <form class="nl-form" action="{esc(NL_ACTION)}" method="post" target="_blank" data-nl>
    <input type="email" name="email_address" required placeholder="{esc(n["ph"])}" aria-label="{esc(n["ph"])}">
    <button class="btn" type="submit">{n["btn"]}</button>
  </form>
  <p class="nl-ok" hidden>{esc(n["ok"])}</p>
</section>'''


def finder_promo(lang):
    f = UI[lang]["fd"]
    return (f'<a class="fd-promo" href="{url(lang, "finder/")}"><span class="fd-promo-i">🧭</span>'
            f'<span><small>{f["k"]}</small><b>{esc(f["h"])}</b><span>{esc(f["p"])}</span></span>'
            f'<span class="btn">{f["cta"]} →</span></a>')


# goal -> tools, in priority order (first = best fit)
FINDER_MAP = {"automate": ["make", "n8n"], "schedule": ["metricool", "buffer"], "dm": ["manychat"],
              "clips": ["opusclip"], "talk": ["captions"], "avatar": ["heygen"], "voice": ["elevenlabs"],
              "design": ["adobeexpress"], "email": ["kit", "systemeio"], "sell": ["payhip", "systemeio"], "web": ["hostinger"]}


def finder_page(lang):
    u, f = UI[lang], UI[lang]["fd"]
    goals = "".join(f'<label class="fd-opt"><input type="checkbox" name="goal" value="{k}"><span>{esc(v)}</span></label>' for k, v in f["goals"])
    tools = {t["key"]: {"name": t["name"], "tag": t[lang]["tagline"], "who": [PERSONAS[w][0 if lang == "en" else 1] for w in t["who"]],
                        "plan": t[lang]["plan"], "url": url(lang, "tools/" + t["key"] + "/"), "logo": f"/lp/logo-{t['key']}.png",
                        "paid": t["key"] in ("hostinger", "captions"), "tech": t["key"] == "n8n", "use": t["use"]}
             for t in GUIDE_TOOLS}
    goal_names = {k: v for k, v in f["goals"]}
    body = f'''
<section class="page-h"><span class="kicker">🧭 {f["k"]}</span><h1 style="margin-top:12px">{esc(f["h"])}</h1><p class="lede">{esc(f["p"])}</p></section>
<div class="finder" data-finder>
  <div class="fd-step" data-step="1">
    <div class="fd-bar"><i style="width:33%"></i></div>
    <h2>{esc(f["q1"])}</h2><div class="fd-opts">{goals}</div>
    <p class="fd-err" hidden>{esc(f["none"])}</p>
    <div class="fd-nav"><button class="btn" type="button" data-next>{f["next"]} →</button></div>
  </div>
  <div class="fd-step" data-step="2" hidden>
    <div class="fd-bar"><i style="width:66%"></i></div>
    <h2>{esc(f["q2"])}</h2>
    <div class="fd-opts one"><label class="fd-opt"><input type="radio" name="tech" value="beg" checked><span>🌱 {f["beg"]}</span></label>
    <label class="fd-opt"><input type="radio" name="tech" value="tech"><span>🛠️ {f["tech"]}</span></label></div>
    <div class="fd-nav"><button class="btn btn-line" type="button" data-back>← {f["back"]}</button><button class="btn" type="button" data-next>{f["next"]} →</button></div>
  </div>
  <div class="fd-step" data-step="3" hidden>
    <div class="fd-bar"><i style="width:100%"></i></div>
    <h2>{esc(f["q3"])}</h2>
    <div class="fd-opts one"><label class="fd-opt"><input type="radio" name="budget" value="free" checked><span>🆓 {f["free"]}</span></label>
    <label class="fd-opt"><input type="radio" name="budget" value="pay"><span>💳 {f["pay"]}</span></label></div>
    <div class="fd-nav"><button class="btn btn-line" type="button" data-back>← {f["back"]}</button><button class="btn" type="button" data-results>{f["res"]} ✨</button></div>
  </div>
  <div class="fd-result" hidden>
    <h2>{f["res"]}</h2>
    <div class="fd-list"></div>
    <button class="btn btn-line" type="button" data-again>↺ {f["again"]}</button>
  </div>
</div>
{newsletter(lang)}
<script type="application/json" id="fd-data">{json.dumps({"map": FINDER_MAP, "tools": tools, "goals": goal_names,
    "t": {"why": f["why"], "read": f["read"], "we_use": u["we_use"]}}, ensure_ascii=False)}</script>'''
    return page(lang, "finder/", f["h"], f["p"], body, "finder")


def tools_page(lang):
    u = UI[lang]
    g = u["tg"]
    groups = []
    for gk, (en_name, zh_name, icon) in TOOL_GROUPS.items():
        items = [t for t in GUIDE_TOOLS if t["group"] == gk]
        if not items:
            continue
        cards = "".join(
            f'<a class="tcard" href="{url(lang, "tools/" + t["key"] + "/")}"><span class="tcard-top">{logo(t, 36)}<b>{esc(t["name"])}</b>'
            f'{plan_badge(lang, t)}{f"""<span class="badge use">{u["we_use"]}</span>""" if t["use"] else ""}</span>'
            f'<small>{esc(t[lang]["tagline"])}</small><span class="tcard-who">'
            + "".join(f'<i>{esc(PERSONAS[w][0 if lang == "en" else 1])}</i>' for w in t["who"][:3])
            + '</span></a>' for t in items)
        groups.append(f'<h2 class="sec">{icon} {esc(en_name if lang == "en" else zh_name)}</h2><div class="tcards">{cards}</div>')
    also = "".join(tool_card(lang, t["key"]) for t in TOOLS if t["key"] in ("claude", "chatgpt", "claudecode", "canva"))
    body = f'''
<section class="page-h"><h1>{u["tools_h"]}</h1><p class="lede">{esc(u["tools_lede"])}</p>
<p class="disc">{esc(u["disclosure_short"])} <a href="{url(lang, "disclosure/")}">{u["disclosure_link"]}</a></p></section>
<div class="tools-wrap">{finder_promo(lang)}{"".join(groups)}
<h2 class="sec">{g["also_h"]}</h2><div class="tools">{also}</div></div>'''
    return page(lang, "tools/", u["tools_h"], u["tools_lede"], body, "tools")


DEEP_L = {"en": ("Example", "The situation", "Steps", "Result", "Tip"), "zh": ("範例", "情境", "步驟", "結果", "小技巧")}


def deep_html(lang, t):
    items = DEEP.get(t["key"], {}).get(lang)
    if not items:
        return ""
    k, why, st, res, tip = DEEP_L[lang]
    out = []
    for n, w in enumerate(items, 1):
        flow = '<span class="wf-arrow">→</span>'.join(
            f'<span class="wf-node{" me" if x == t["name"] else ""}">{esc(x)}</span>' for x in w["flow"])
        steps = "".join(f"<li>{autolink(esc(x), set(), lang)}</li>" for x in w["steps"])
        out.append(f'''<div class="walk">
  <span class="walk-k">{k} {n}</span>
  <h3>{esc(w["t"])}</h3>
  <p class="walk-why"><b>{why}：</b>{autolink(esc(w["why"]), set(), lang)}</p>
  <div class="wf" aria-label="flow">{flow}</div>
  <p class="walk-st">{st}</p><ol class="walk-steps">{steps}</ol>
  <div class="walk-res">✅ <b>{res}：</b>{autolink(esc(w["result"]), set(), lang)}</div>
  <p class="walk-tip">💡 <b>{tip}：</b>{autolink(esc(w["tip"]), set(), lang)}</p>
</div>''')
    return "".join(out)


def tool_guides_html(lang, t):
    """Our how-to articles for this tool (any guide whose slug contains the tool key)."""
    gs = [x for x in by_date() if t["key"] in x["slug"]]
    if not gs:
        return ""
    h = f"Our {t['name']} guides" if lang == "en" else f"我們的 {t['name']} 教學"
    return f'<h2>{esc(h)}</h2><div class="acards">' + "".join(article_card(lang, x) for x in gs) + "</div>"


def tool_guide_page(lang, t):
    u, g, T = UI[lang], UI[lang]["tg"], t[lang]
    grp = TOOL_GROUPS[t["group"]]
    who = "".join(f'<span class="who-chip">{esc(PERSONAS[w][0 if lang == "en" else 1])}</span>' for w in t["who"])
    A = lambda x: autolink(esc(x), set(), lang, force={t["name"]})  # noqa: E731  every brand mention becomes a link
    li = lambda xs: "<ul>" + "".join(f"<li>{A(x)}</li>" for x in xs) + "</ul>"
    steps = "<ol class=\"steps3\">" + "".join(f"<li>{A(x)}</li>" for x in T["start"]) + "</ol>"
    note = g["used"] if t["use"] else g["info"]
    same = [x for x in GUIDE_TOOLS if x["group"] == t["group"] and x["key"] != t["key"]]
    others = (same + [x for x in GUIDE_TOOLS if x["key"] != t["key"] and x not in same])[:4]
    more = "".join(tool_tile(lang, x) for x in others)
    body = f'''
<a class="crumb" href="{url(lang, "tools/")}">← 🧰 {u["tools_h"]}</a>
<article class="guide tool-guide" data-guide="tool-{t["key"]}">
  <span class="tag" style="--c:#0B8A86">{grp[2]} {esc(grp[0] if lang == "en" else grp[1])}</span>
  <div class="tg-head">{logo(t, 64)}<h1>{esc(t["name"])}</h1></div>
  <p class="intro">{A(T["tagline"])}</p>
  <div class="tg-badges">{plan_badge(lang, t)}{f"""<span class="badge use">{u["we_use"]}</span>""" if t["use"] else ""}</div>
  <div class="actions">
    <button class="act" type="button" data-save="tool-{t["key"]}">{ICONS["saved"]}<span>{u["save"]}</span></button>
    <button class="act" type="button" data-share>{ICONS["share"]}<span>{u["share"]}</span></button>
  </div>
  <div class="tg-cta-top">{tool_btn(lang, t)}</div>
  {promo_html(lang, t)}
  <p class="disc">{esc(note)} {esc(u["disclosure_short"])} <a href="{url(lang, "disclosure/")}">{u["disclosure_link"]}</a></p>
  <h2>{g["overview"]}</h2><p>{A(T["overview"])}</p>
  <h2>{g["uses"]}</h2>{deep_html(lang, t) or li(T["uses"])}
  <h2>{g["who"]}</h2><div class="who-chips">{who}</div>
  <h2>{g["content"]}</h2>{li(T["content"])}
  <h2>{g["know"]}</h2><div class="note warn">⚠️ <div>{li(T["know"])}</div></div>
  <h2>{g["plan"]}</h2><p>{A(T["plan"])} <span class="muted">{esc(g["check"])}</span></p>
  <h2>{g["start"]}</h2>{steps}
  {tool_guides_html(lang, t)}
  <div class="tg-cta">{tool_btn(lang, t)}</div>
  {promo_html(lang, t)}
  <div class="end">
    <button class="btn btn-line share-end" type="button" data-share>{ICONS["share"]} {u["share"]}</button>
  </div>
  {newsletter(lang)}
  <h2 class="ready">{g["more"]}</h2>
  <div class="tgrid">{more}</div>
</article>'''
    return page(lang, f"tools/{t['key']}/", f"{t['name']}: {T['tagline']}", T["overview"][:155], body, "tools")


def saved_page(lang):
    u = UI[lang]
    body = f'''
<section class="page-h"><h1>{u["saved_h"]}</h1></section>
<section class="mine"><h2 class="sec">{u["progress_h"]}</h2>{progress(list(GUIDES))}</section>
<div class="acards" data-saved-list></div>
<div class="empty" data-saved-empty hidden><p>{esc(u["saved_empty"])}</p><a class="btn" href="{url(lang, "library/")}">{u["browse"]}</a></div>
<template id="row-tpl">{"".join(article_card(lang, g) for g in GUIDES.values())}{"".join(tool_tile(lang, t).replace("<a class=", "<a data-row=" + chr(34) + "tool-" + t["key"] + chr(34) + " class=", 1) for t in GUIDE_TOOLS)}</template>'''
    return page(lang, "saved/", u["saved_h"], u["saved_h"], body, "saved")


def prose(blocks):
    out = []
    for kind, val in blocks:
        if kind == "p":
            out.append(f"<p>{val}</p>")
        elif kind == "h2":
            out.append(f"<h2>{esc(val)}</h2>")
        else:
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in val) + "</ul>")
    return "".join(out)


def disclosure_page(lang):
    u = UI[lang]
    body = f'<section class="page-h"><h1>{u["disc_h"]}</h1></section><article class="guide plain">{prose(DISCLOSURE[lang])}</article>'
    return page(lang, "disclosure/", u["disc_h"], u["disclosure_short"], body, "")


def about_page(lang):
    u = UI[lang]
    body = f'''<section class="page-h"><span class="kicker">PixPlay Learning</span><h1 style="margin-top:12px">{u["about"]}</h1>
<p class="lede">{esc(u["about_short"])}</p></section>
<article class="guide plain">{prose(ABOUT[lang])}</article>
<div class="cta" style="margin-top:22px"><a class="btn" href="{url(lang, "library/")}?type=workflow">✍️ {u["cta_mission"]}</a>
<a class="btn btn-line" href="{url(lang, "library/")}">📚 {u["cta_library"]}</a></div>'''
    return page(lang, "about/", u["about"], u["about_short"], body, "")


# /start/: the ONE link in the Threads bio (owner, 10 Dec 2026: keep the bio clean, send people to one landing page).
# Order: free notes first (they feed the email list), then one card per tool page, framed as the problem it fixes.
START_TOOLS = [
    ("manychat", "💬", ("\"Link pls\" comments you answer hours later", "留言「求連結」，你隔好幾小時才回"),
     ("Send the link by DM automatically, in seconds.", "對方留言關鍵字，連結幾秒內自動私訊過去。")),
    ("fiverr", "🎬", ("Footage stuck in your camera roll", "影片拍好了，卻一直卡在手機裡"),
     ("Hand the editing to a freelancer, pay per video.", "把剪輯交給接案剪輯師，一支一支算。")),
    ("epidemic", "🎵", ("Videos muted over music", "影片因為配樂被靜音"),
     ("Music that's licensed for your channels.", "用有授權、可商用的音樂。")),
    ("systemeio", "✉️", ("Followers you can't reach directly", "粉絲很多，卻沒辦法直接聯絡他們"),
     ("Start a free email list, no website needed.", "免費開始經營 email 名單，不需要網站。")),
    ("metricool", "📅", ("Posting by hand at the wrong time", "每天手動發文，時間還不對"),
     ("Write once, schedule the week, see your best hours.", "一次寫好、排程一週，看出你的最佳發文時段。")),
]


def start_page(lang):
    zh = lang == "zh"
    i = 1 if zh else 0
    notes = "".join(
        f'<a class="pop-card" href="{note_url(n, lang)}"{note_tgt()} data-out="start-{n["id"]}">'
        f'<span class="pop-i">{n["icon"]}</span><span><small>{esc(n[lang][0])}</small><b>{esc(n[lang][1])}</b>'
        f'<span>{esc(n[lang][2])}</span></span><span class="btn">{"免費下載" if zh else "Get it free"} ↗</span></a>'
        for n in FREE_NOTES if n["url"])
    tools = "".join(
        f'<a class="pop-card" href="{url(lang, "go/" + k + "/")}?from=start" data-out="start-go-{k}">'
        f'<span class="pop-i">{ic}</span><span><small>{esc(LP[k]["name"])}</small><b>{esc(prob[i])}</b>'
        f'<span>{esc(fix[i])}</span></span></a>' for k, ic, prob, fix in START_TOOLS)
    L = (lambda en, z: z if zh else en)
    body = f'''
<section class="lp-hero">
  <span class="kicker">👋 {L("Start here", "從這裡開始")}</span>
  <h1>{L("Content that brings customers,<br>explained free.", "會帶來客人的內容，<br>免費教你。")}</h1>
  <p class="lede">{L("For small business owners and creators. Grab a free note, or jump to the problem you want fixed today.",
                     "給小老闆和創作者。先拿一份免費資料，或直接跳到你今天想解決的問題。")}</p>
</section>
{free_tools.promo("start") if lang == "en" else ""}
<section class="lp-sec"><h2>🎁 {L("Free notes", "免費資料")}</h2>
  <p class="muted">{L("Enter your email and it's yours. No payment.", "留下 email 就能下載，不用付款。") if OWN_MAILER else L("Enter your email on Payhip and it's yours. No payment.", "在 Payhip 留下 email 就能下載，不用付款。")}</p>
  <div class="start-list">{notes}</div></section>
<section class="lp-sec"><h2>🛠️ {L("Fix one problem today", "今天先解決一個問題")}</h2>
  <div class="start-list">{tools}</div></section>
<a class="next" href="{url(lang, "library/")}"><span class="next-k">{L("Want to learn more?", "想學更多？")}</span>
  <b>{L("All free guides", "所有免費指南")}</b><span class="next-m">{L("Content, email, affiliate, AI", "內容、Email、聯盟行銷、AI")}</span>{ICONS["arrow"]}</a>
<p class="disc">{esc(UI[lang]["disclosure_short"])} <a href="{url(lang, "disclosure/")}">{UI[lang]["disclosure_link"]}</a></p>'''
    return page(lang, "start/", L("Start here", "從這裡開始"),
                L("Free notes and one-problem fixes for small business content.", "免費資料，和小生意內容的單一問題解法。"),
                body, "", pop=False)


def landing_page(lang, key):
    """/go/<key>/: one tool, one pain, one button (landing.py). The end of the journey for posts and emails."""
    d, u = LP[key], UI[lang]
    c = d[lang]
    zh = lang == "zh"
    mark = (f'<img class="lp-logo" src="/lp/logo-{key}.png" width="56" height="56" alt="{esc(d["name"])} logo">' if d["logo"]
            else f'<span class="lp-logo lp-mark">{esc(d["mark"])}</span>')

    def btn(where):
        return (f'<a class="btn lp-btn" href="{d["ref"]}" target="_blank" rel="sponsored noopener" data-out="cta-lp-{key}-{where}">'
                f'{esc(c["btn"])} ↗</a>')
    h1 = "<br>".join(esc(x) for x in c["h1"].split("\n"))
    li = lambda xs, cls: f'<ul class="{cls}">' + "".join(f"<li>{esc(x)}</li>" for x in xs) + "</ul>"
    steps = "".join(f'<li><b>{esc(a)}</b><span>{esc(b)}</span></li>' for a, b in c["steps"])
    head = c.get("plans_head") or ("", "免費" if zh else "Free", "付費" if zh else "Paid")
    three = any(r[2] for r in c["plans"])
    cols = 3 if three else 2
    th = "".join(f"<th>{esc(x)}</th>" for x in head[:cols])
    rows = "".join("<tr>" + "".join(f"<td>{esc(x)}</td>" for x in r[:cols]) + "</tr>" for r in c["plans"])
    promo = promo_html(lang, {"key": d["promo_key"], "name": d["name"]}) if d.get("promo_key") else ""
    faq = "".join(f'<h3 class="sub">{esc(q)}</h3><p>{esc(a)}</p>' for q, a in c["faq"])
    g = GUIDES.get(d["guide"])
    guide = (f'<a class="next" href="{url(lang, "guides/" + d["guide"] + "/")}"><span class="next-k">{"想看完整步驟？" if zh else "Want every step?"}</span>'
             f'<b>{esc(g[lang]["title"])}</b><span class="next-m">{g["minutes"]} {u["min"]}</span>{ICONS["arrow"]}</a>') if g else ""
    L = (lambda en, z: z if zh else en)
    body = f'''
<section class="lp-hero">
  {mark}
  <h1>{h1}</h1>
  <p class="lede">{esc(c["sub"])}</p>
  <div class="lp-cta">{btn("top")}<small>{esc(c["under"])}</small></div>
</section>
<section class="lp-sec"><h2>{L("Sound familiar?", "是不是很熟悉？")}</h2>{li(c["pains"], "lp-pains")}</section>
<section class="lp-sec"><h2>{L("Now picture this", "想像一下")}</h2>{li(c["result"], "lp-result")}</section>
<section class="lp-sec"><h2>{L("How it works", "怎麼開始")}</h2><ol class="lp-steps">{steps}</ol></section>
<section class="lp-sec"><h2>{L("Free vs paid, honestly", "免費 vs 付費，老實說")}</h2>
  <div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>
  <p class="muted">{esc(c["plans_note"])}</p>{promo}</section>
<section class="lp-sec"><h2>{L("Who it's not for", "不適合誰")}</h2>{li(c["notfor"], "lp-not")}</section>
<section class="lp-sec"><h2>{L("Questions", "常見問題")}</h2><div class="faq">{faq}</div></section>
<section class="lp-final"><h2>{esc(c["final"])}</h2>{btn("end")}</section>
{guide}
<p class="disc">{esc(u["disclosure_short"])} <a href="{url(lang, "disclosure/")}">{u["disclosure_link"]}</a></p>'''
    return page(lang, f"go/{key}/", c["title"], c["sub"], body, "")


# ------------------------------------------------------------------------------------------------ write

# ------------------------------------------------------------------------------------------------ free notes + own mailer
MAILER_FORM = "/api/mail/subscribe"  # proxied to jls-mailer.netlify.app (netlify.toml)


def note_url(n, lang):
    return url(lang, f"free/{n['id']}/") if OWN_MAILER else n["url"]


def note_tgt():
    return "" if OWN_MAILER else ' target="_blank" rel="noopener"'


# Content diagnosis (13 Dec 2026, English first): the answers pick which email series they get (Mailroom list pixplay-content-en,
# ~/threads-automation/mailer/pixplay_stages.py). Keys must match STAGES / PURPOSES there.
DX_STAGES = [("start", "I haven't started posting"), ("views", "I post, but few people see it"), ("clicks", "People see it, but nobody clicks"),
             ("sales", "People click, but nobody buys"), ("systems", "I'm making sales, I want to save time")]
DX_PURPOSES = [("aff", "Affiliate side income"), ("biz", "My own business or service"), ("brand", "Personal brand")]
DX_STAGES_ZH = ["還沒開始發文", "有發文，但沒什麼人看", "有人看，但沒人點", "有人點，但沒成交", "有成交了，想省時間"]
DX_PURPOSES_ZH = ["聯盟行銷副業", "自己的生意或服務", "個人品牌"]
DX_DEFAULT_PURPOSE = {"aff-roadmap": "aff"}  # pre-picked from the note they came for


def diagnosis_fields(n, lang="en"):
    zh = lang == "zh"
    pre = DX_DEFAULT_PURPOSE.get(n["id"])
    stages = [(k, z if zh else t) for (k, t), z in zip(DX_STAGES, DX_STAGES_ZH)]
    purposes = [(k, z if zh else t) for (k, t), z in zip(DX_PURPOSES, DX_PURPOSES_ZH)]
    st = "".join(f'<label><input type="radio" name="stage" value="{k}" required><span>{esc(t)}</span></label>' for k, t in stages)
    pu = "".join(f'<label><input type="radio" name="purpose" value="{k}" required{" checked" if k == pre else ""}><span>{esc(t)}</span></label>'
                 for k, t in purposes)
    q1, h1, q2, h2 = (("1. 你的內容現在卡在哪裡？", "接下來的信會先專心解決這一個問題。", "2. 你做內容是為了？", "這樣信裡的例子才會跟你做的事對得上。") if zh else
                      ("1. Where is your content stuck right now?", "Your emails will focus on this one problem first.", "2. What's your content for?", "So the examples fit what you do."))
    return f"""
    <fieldset class="dx"><legend>{q1}</legend><div class="chips">{st}</div>
      <p class="hint">{h1}</p></fieldset>
    <fieldset class="dx"><legend>{q2}</legend><div class="chips">{pu}</div>
      <p class="hint">{h2}</p></fieldset>"""


def free_signup_page(lang, n):
    """/xx/free/<id>/: one note, one email field. Posts to our mailer, which emails the PDF and redirects to /xx/free/thanks/."""
    zh = lang == "zh"
    L = (lambda en, z: z if zh else en)
    small, title, what = n[lang]
    body = f'''
<section class="lp-hero">
  <span class="kicker">{n["icon"]} {L("Free notes", "免費資料")} · {esc(small)}</span>
  <h1>{esc(title)}</h1>
  <p class="lede">{esc(what)}</p>
  <form class="mail-form" method="post" action="{MAILER_FORM}" data-out="signup-{n["id"]}">
    <input type="hidden" name="list" value="pixplay-content-{lang}">
    <input type="hidden" name="note" value="{n["id"]}">{diagnosis_fields(n, lang)}
    <input type="hidden" name="from" value="">
    <label class="mail-hp" aria-hidden="true">Website <input name="website" tabindex="-1" autocomplete="off"></label>
    <input class="mail-in" type="email" name="email" required autocomplete="email" placeholder="{L("Your email", "你的 email")}" aria-label="Email">
    <button class="btn" type="submit">{L("Send it to me", "免費寄給我")} →</button>
  </form>
  <p class="muted" style="font-size:14px">{L("By entering your email you agree to receive your free notes, a short email series for the stage you picked, and occasional tips from PixPlay Learning. Unsubscribe any time.",
                                             "留下 email 即同意收到這份免費資料、你選的那一步的系列信，以及 PixPlay Learning 的實用技巧電子報，可隨時取消訂閱。")}</p>
</section>
<style>.dx{{flex:1 1 100%;border:0;margin:0 0 6px;padding:0}}.dx legend{{font-weight:800;font-size:17px;margin:0 0 8px;padding:0}}.dx .chips{{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}}
.dx label{{position:relative}}.dx input{{position:absolute;opacity:0;pointer-events:none}}.dx span{{display:block;border:2px solid #1f2433;border-radius:999px;padding:8px 14px;font-size:15px;font-weight:700;background:#fff;cursor:pointer;line-height:1.3}}
.dx input:checked+span{{background:#1f2433;color:#fff}}.dx input:focus-visible+span{{outline:3px solid #42E9E3}}.dx .hint{{font-size:13px;opacity:.75;margin:6px 0 0}}
.mail-form{{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 8px}}.mail-in{{flex:1 1 220px;min-width:0;font:inherit;font-size:17px;padding:13px 14px;border:2px solid currentColor;border-radius:12px;background:#fff;color:#1f2433}}.mail-form .btn{{flex:0 0 auto;font-size:17px;cursor:pointer}}.mail-hp{{position:absolute;left:-9999px}}</style>
<script>(function(){{var f=document.querySelector(".mail-form");var q=new URLSearchParams(location.search).get("from");if(q)f.elements["from"].value=q.slice(0,60);}})();</script>'''
    return page(lang, f"free/{n['id']}/", title, what, body, "", pop=False)


def free_thanks_page(lang):
    zh = lang == "zh"
    L = (lambda en, z: z if zh else en)
    pdfs = json.dumps({n["id"]: "/free/" + n["pdf"] for n in FREE_NOTES})
    body = f'''
<section class="lp-hero" style="text-align:center">
  <span class="kicker">📬 {L("Check your inbox", "去收信吧")}</span>
  <h1>{L("Your free notes are on the way", "免費資料已經寄出")}</h1>
  <p class="lede">{L("It should arrive within a minute. Not there? Check Promotions or Spam, or download it right here:",
                     "一分鐘內會寄到。沒看到的話，看看「促銷內容」或垃圾郵件，或直接在這裡下載：")}</p>
  <p><a class="btn" id="dl" href="/free/{FREE_NOTES[0]["pdf"]}" data-out="thanks-pdf">⬇️ {L("Download the PDF", "下載 PDF")}</a></p>
</section>
<a class="next" href="{url(lang, "start/")}?from=thanks"><span class="next-k">{L("While you're here", "順便看看")}</span>
  <b>{L("Fix one problem today", "今天先解決一個問題")}</b><span class="next-m">{L("Free tools and guides", "免費工具和指南")}</span>{ICONS["arrow"]}</a>
<script>(function(){{var m={pdfs};var k=new URLSearchParams(location.search).get("note");if(m[k])document.getElementById("dl").href=m[k];}})();</script>'''
    return page(lang, "free/thanks/", L("Check your inbox", "去收信吧"), "", body, "", pop=False)


def write(rel_file, text):
    if OWN_MAILER:  # any leftover Payhip free-note link (home button, guide tool lists) -> our own sign-up page
        lang = rel_file.split("/")[0]
        if lang in LANGS:
            for n in FREE_NOTES:
                text = text.replace(n["url"], url(lang, f"free/{n['id']}/"))
    path = os.path.join(PUBLIC, rel_file)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    for s, g in GUIDES.items():
        assert g["kind"] in TYPES, s
        if g["path"]:
            assert s in live_slugs(PATH_BY_KEY[g["path"]]), f"{s} not listed in mission {g['path']}"
        assert g["mission"] in PATH_BY_KEY, s
        for lang in LANGS:
            for b in g[lang]["blocks"]:
                if b[0] == "tool":
                    assert b[1] in TOOL_BY_KEY, b
                if b[0] == "next" and b[1] not in GUIDES:
                    find_lesson(b[1])
                if b[0] == "mission":
                    assert b[1] in PATH_BY_KEY, b
                if b[0] == "table":
                    assert all(len(r) == len(b[1]) for r in b[2]), (s, b[1])
        assert [b[0] for b in g["en"]["blocks"]] == [b[0] for b in g["zh"]["blocks"]], f"{s}: en/zh structure differs"
    for p in PATHS:
        for lang in LANGS:
            assert len(p[lang]) == 3, p["key"]

    word_minutes()
    for d in ("en", "zh", "lp"):
        shutil.rmtree(os.path.join(PUBLIC, d), ignore_errors=True)
    pages = []
    for lang in LANGS:
        out = [("", home(lang)), ("library/", library(lang)), ("tools/", tools_page(lang)),
               ("saved/", saved_page(lang)), ("disclosure/", disclosure_page(lang)), ("about/", about_page(lang))]
        out += [(f"guides/{s}/", guide_page(lang, g)) for s, g in GUIDES.items()]
        out += [(f"tools/{t['key']}/", tool_guide_page(lang, t)) for t in GUIDE_TOOLS]
        out += [("finder/", finder_page(lang))]
        out += [(f"go/{k}/", landing_page(lang, k)) for k in LP]
        out += [("start/", start_page(lang))]
        if OWN_MAILER:
            out += [(f"free/{n['id']}/", free_signup_page(lang, n)) for n in FREE_NOTES] + [("free/thanks/", free_thanks_page(lang))]
        for rel, text in out:
            write(f"{lang}/{rel}index.html", text)
            pages.append(url(lang, rel))
    for rel, text in free_tools.pages(page, VERSION):
        write(f"en/{rel}index.html", text)
        pages.append(url("en", rel))

    os.makedirs(os.path.join(PUBLIC, "lp"), exist_ok=True)
    for f in os.listdir(os.path.join(HERE, "static")):
        shutil.copy(os.path.join(HERE, "static", f), os.path.join(PUBLIC, "lp", f))
    write("lp/manifest.webmanifest", json.dumps({
        "name": "PixPlay Learning", "short_name": "PixPlay", "start_url": "/", "scope": "/",
        "display": "standalone", "background_color": "#ffffff", "theme_color": "#ffffff",
        "icons": [{"src": "/lp/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/lp/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}],
    }, indent=1))

    # production checklist: every video / screenshot still to add
    lines = ["# PixPlay Learning: videos and screenshots to add", "",
             "Generated by build.py. Each item is hidden on the site until you add it (send the file or YouTube link to Claude).", ""]
    for slug in [WF_HUB] + WF_STEPS + [x for x in GUIDES if x not in WF_STEPS and x != WF_HUB]:
        items = [b for b in GUIDES[slug]["en"]["blocks"] if b[0] == "media"]
        if not items:
            continue
        lines.append(f"## {GUIDES[slug]['en']['title']}")
        lines.append(f"`{slug}` · https://pixplaysg.com/zh/guides/{slug}/")
        for b in items:
            lines.append(f"- [ ] {'🎥 VIDEO' if b[1] == 'video' else '📸 SCREENSHOT'}: {b[2]}")
        lines.append("")
    open(os.path.join(HERE, "PRODUCTION.md"), "w", encoding="utf-8").write("\n".join(lines))

    urls = pages + ["/services", "/privacy-policy"]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print(f"{len(pages)} pages ({len(GUIDES)} articles x {len(LANGS)} languages) -> {PUBLIC}")


if __name__ == "__main__":
    main()
