"""One place for every brand link on the site.

Every brand name in an article's text (paragraphs, lists, tips, warnings, tables) becomes a link
(every mention; names inside headings, copy-paste prompts and illustrations stay plain).
To switch a brand to a referral/affiliate link: paste the link EXACTLY as given into "ref" (never edit its
parameters). Referral links are marked rel="sponsored" and the article shows the disclosure line.
The same link is also used by any "tools used in this step" box that lists the brand.

"skip": languages where the name is too ambiguous to auto-link (e.g. "Make" is an ordinary English word).
"""
import re

from tools_data import GUIDE_TOOLS

BRANDS = {
    # Fiverr affiliate links from the owner (5 Dec 2026), used exactly as given
    "Fiverr": {"url": "https://www.fiverr.com", "ref": "https://go.fiverr.com/visit/?bta=1179999&brand=fiverrmarketplace"},
    "Fiverr Logo Maker": {"url": "https://www.fiverr.com/logo-maker", "ref": "https://go.fiverr.com/visit/?bta=1179999&brand=logomaker"},
    "Fiverr Affiliates": {"url": "https://affiliates.fiverr.com", "ref": "https://go.fiverr.com/visit/?bta=1179999&brand=fiverraffiliates"},
    "Canva": {"url": "https://www.canva.com", "ref": None},
    "CapCut": {"url": "https://www.capcut.com", "ref": None},
    "Epidemic Sound": {"url": "https://www.epidemicsound.com", "ref": "https://share.epidemicsound.com/9ampwy"},
    "Claude Code": {"url": "https://claude.com/product/claude-code", "ref": None},
    "ChatGPT": {"url": "https://chatgpt.com", "ref": None},
    "Notion": {"url": "https://www.notion.com", "ref": None},
    "Google Sheets": {"url": "https://sheets.google.com", "ref": None},
    "Claude": {"url": "https://claude.ai", "ref": None},
    "Threads": {"url": "https://www.threads.com", "ref": None},
    "Instagram": {"url": "https://www.instagram.com", "ref": None},
    "TikTok": {"url": "https://www.tiktok.com", "ref": None},
    "YouTube": {"url": "https://www.youtube.com", "ref": None},
    "Facebook": {"url": "https://www.facebook.com", "ref": None},
    "Reddit": {"url": "https://www.reddit.com", "ref": None},
    "Google": {"url": "https://www.google.com", "ref": None},
    "Google Drive": {"url": "https://drive.google.com", "ref": None},
    "Google Forms": {"url": "https://forms.google.com", "ref": None},
    "Gmail": {"url": "https://mail.google.com", "ref": None},
    "Slack": {"url": "https://slack.com", "ref": None},
    "LinkedIn": {"url": "https://www.linkedin.com", "ref": None},
    "Telegram": {"url": "https://telegram.org", "ref": None},
    "WhatsApp": {"url": "https://www.whatsapp.com", "ref": None},
    "WordPress": {"url": "https://wordpress.org", "ref": None},
    "After Effects": {"url": "https://www.adobe.com/products/aftereffects.html", "ref": None},
}
for _t in GUIDE_TOOLS:
    BRANDS.setdefault(_t["name"], {"url": _t["url"], "ref": _t["ref"]})
# "Make" is also an English verb: link it only when it's clearly the tool ("Make:", "learn Make.", "Make vs").
BRANDS["Make"]["after"] = r"(?=[:.,)]|\s+vs\b|\s*$)"
BRANDS["Captions"]["after"] = r"(?=[:.,)]|\s*$)"
BRANDS["Buffer"]["after"] = r"(?=[:.,)]|\s+vs\b|\s*$)"
BRANDS["Kit"]["skip"] = ("en", "zh")  # "Brand Kit" etc.; link the email tool by hand if needed


# Big platforms everyone already knows: linking them only sends readers away, so they stay plain text (7 Dec 2026).
PLAIN = {"Threads", "Instagram", "TikTok", "YouTube", "Facebook", "Reddit", "Google", "Google Drive", "Google Forms",
         "Google Sheets", "Gmail", "Slack", "LinkedIn", "Telegram", "WhatsApp", "WordPress"}
_SEEN = set()  # brands already linked on the page being built: only the first mention becomes a link


def reset_seen():
    _SEEN.clear()


def brand_href(name):
    """(href, sponsored) for a brand, or None if unknown."""
    b = BRANDS.get(name)
    if not b:
        return None
    return (b["ref"], True) if b["ref"] else (b["url"], False)


_ORDER = sorted(BRANDS, key=len, reverse=True)  # longest first: "Claude Code" before shorter names
_SPLIT = re.compile(r"(<a\b.*?</a>|<[^>]+>)", re.S)


def autolink(html, skip, lang, force=()):
    """Turn every brand mention in this text into a link. `skip`: names not to link here.
    `force`: names that are unambiguous here (e.g. "Make" on Make's own page), so the ambiguity rules don't apply."""
    for name in _ORDER:
        if name in skip or name in PLAIN or name in _SEEN or name not in html \
                or (lang in BRANDS[name].get("skip", ()) and name not in force):
            continue
        after = BRANDS[name].get("after", "") if lang == "en" and name not in force else ""
        pat = re.compile(r"(?<![A-Za-z0-9_.@/'-])" + re.escape(name) + r"(?![A-Za-z0-9_-])" + after)
        href, sp = brand_href(name)
        a = (f'<a class="brand" href="{href}" target="_blank" rel="{"sponsored noopener" if sp else "noopener"}" '
             f'data-out="brand-{name}">{name}</a>')
        parts = _SPLIT.split(html)  # even indexes: plain text; odd: tags or existing links (never touched)
        for i in range(0, len(parts), 2):
            if name in _SEEN:
                break
            parts[i], n = pat.subn(lambda m: a, parts[i], count=1)
            if n:
                _SEEN.add(name)
        html = "".join(parts)
    return html
