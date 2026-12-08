"""How to find the right logo designer on Fiverr (workflow pillar), written 3 Dec 2026.

Rewritten in our own words from three references: Fiverr's own guide to finding a graphic designer
(brief, scope, budget, portfolio, interview questions, paid test), Telaora's guide to choosing a Fiverr freelancer
(profile metrics as rules of thumb, reading reviews, first-message test, red flags, buyer protection)
and a Quora thread on logo hiring (style keywords, file deliverables, budget and timeline).
Linked from step 2 of the short-video workflow (wf-2-brand-look).
"""
from guides import guide

FV_SLUG = "how-to-find-a-logo-designer-on-fiverr"

BRIEF_EN = """Brand name: ____
What I do, in one sentence: ____ (from my positioning statement)
Who it's for: ____
3 words for how it should feel: ____ (e.g. calm, friendly, premium)
Logos I like (links) and what I like about each: ____
Things I don't want: ____ (colours, styles, symbols)
Where it will be used: video watermark, profile picture, thumbnails, website
Files I need: vector (AI/EPS/SVG), PNG with transparent background, one-colour version
Budget: ____   Deadline: ____"""

BRIEF_ZH = """品牌名稱：____
我在做什麼（一句話）：____（直接用第 1 步的定位句）
給誰看：____
希望給人的 3 個感覺：____（例如：安心、親切、高級）
我喜歡的 Logo（附連結），以及喜歡它哪裡：____
我不要的東西：____（顏色、風格、圖案）
會用在哪裡：影片浮水印、大頭貼、封面、網站
需要的檔案：向量檔（AI/EPS/SVG）、透明背景 PNG、單色版本
預算：____   截止日：____"""

MSG_EN = """Hi! I'm looking for a logo for [brand], a [what you do] for [who it's for]. I've attached a short brief and 3 logos I like.

Before I order, a few quick questions:
1. Will you design it yourself from scratch?
2. How many first concepts do I get, and how many revisions?
3. Which files are included (vector, transparent PNG, one-colour)?
4. Can I use the logo commercially, with full rights?
5. When could you deliver?

Thanks!"""

MSG_ZH = """你好！我想幫 [品牌名] 做一個 Logo，我在做的是 [你做什麼]，對象是 [給誰看]。附上簡單的需求說明和 3 個我喜歡的 Logo。

下單前想先問幾個問題：
1. Logo 是你本人從零開始設計的嗎？
2. 一開始會給幾個初稿？可以修改幾次？
3. 會提供哪些檔案（向量檔、透明背景 PNG、單色版）？
4. 我可以把 Logo 用在商業用途、擁有完整使用權嗎？
5. 大概什麼時候可以交稿？

謝謝！"""

guide(FV_SLUG, None, 9, "2026-12-03", kind="workflow", mission="content",
en={
    "title": "How to find the right logo designer on Fiverr (without getting burned)",
    "desc": "A practical checklist: write a clear brief, filter sellers, read their numbers and reviews properly, test them with one message, start small, and use Fiverr's buyer protection.",
    "blocks": [
        ("p", "Fiverr has thousands of logo designers, from a few dollars to several hundred. The hard part isn't finding one, it's finding the <b>right</b> one: someone who understands your brand, delivers on time and gives you files you can actually use. This guide walks you through it, step by step."),
        ("tip", "This guide goes with <a href=\"/en/guides/wf-2-brand-look/\">step 2 of our short-video workflow (brand look)</a>. If you haven't written your positioning yet, do <a href=\"/en/guides/wf-1-brand-positioning/\">step 1</a> first: it makes your brief ten times easier."),
        ("h2", "1. Know what you want before you search"),
        ("p", "Designers can only be as clear as your brief. Spend 15 minutes on this and you'll save days of back-and-forth. Copy this template and fill it in:"),
        ("copy", "Logo brief template", BRIEF_EN),
        ("h3", "The files you should ask for"),
        ("ul", ["<b>Vector file (AI, EPS or SVG):</b> can be resized to any size without going blurry. This is the most important one.",
                "<b>PNG with a transparent background:</b> for videos, thumbnails and your profile picture.",
                "<b>One-colour version</b> (all white or all black): for watermarks on top of video.",
                "<b>The font names used,</b> so your videos and thumbnails can match.",
                "Optional: a square icon version and a simple one-page brand guide (colours with codes, fonts)."]),
        ("h3", "Set a realistic budget"),
        ("p", "Prices vary a lot. A basic logo from a newer seller can cost tens of dollars; an experienced designer delivering a full brand identity with a guide can cost hundreds. For a creator or small business just starting out, a mid-range package with vector files is usually the sweet spot. Decide your range before you browse, so a flashy profile doesn't push you over."),
        ("tip", "Want actual numbers? Our <a href=\"/en/guides/fiverr-price-guide/\">Fiverr price guide</a> lists fair ranges for logos, editing and thumbnails, plus how to ask for a bundle price."),
        ("h2", "2. Search and filter"),
        ("ol", ["Search for something specific, like \"minimalist logo\" or \"logo for fitness coach\", rather than just \"logo\".",
                "Use the filters: budget, delivery time, and seller details (level, language, country if it matters for time zones).",
                "Open 8–10 profiles in new tabs. You'll narrow them down to 3 in the next steps."]),
        ("tip", "Seller levels (and badges like Top Rated or Pro) are a useful first filter, not a final answer. Many great designers are new to the platform and charge less because they're still building reviews."),
        ("h2", "3. Read the profile numbers"),
        ("p", "Every seller profile shows a few numbers. Here are the rules of thumb we use (guidelines, not hard rules):"),
        ("table", ["What to check", "Good sign", "Why it matters"],
         [["Rating", "4.7+ with at least 20 reviews", "A 5.0 from 3 reviews tells you very little."],
          ["Response time / rate", "Replies within a day, high response rate", "Slow replies before you pay usually mean slower replies after."],
          ["On-time delivery", "High percentage", "Shows they plan their workload."],
          ["Recent orders", "Steady activity in the last months", "Shows they're active and still doing the work."]]),
        ("h2", "4. Check the portfolio properly"),
        ("ul", ["<b>Relevance:</b> have they designed for brands like yours, or in the style you want?",
                "<b>Consistency:</b> is the quality steady across the portfolio, or is there one great piece and the rest weak?",
                "<b>Originality:</b> do the logos look custom, or like the same template with different names? If one looks familiar, a quick reverse image search can tell you if it's copied.",
                "<b>Real use:</b> do they show the logo on a business card, sign or social post? It shows they think about how it will actually be used."]),
        ("h2", "5. Read reviews like a detective"),
        ("ul", ["Skip the 5-star \"great work!\" ones. Look for reviews that mention <b>communication, revisions and deadlines</b>.",
                "Read the 3- and 4-star reviews. They're often the most honest about what went wrong.",
                "See how the seller replies to criticism. Calm and helpful is a good sign; defensive is not.",
                "Be careful if many reviews arrived in a short burst, or all sound very similar."]),
        ("h2", "6. Send one message before you order"),
        ("p", "Shortlist 2–3 designers and send each the same message. Their reply is your best test: how fast they answer, whether they actually read your brief, and whether they ask good questions back."),
        ("copy", "First message to a designer", MSG_EN),
        ("p", "A good designer replies with specifics (\"I'd suggest a simple icon plus wordmark because...\"). A generic copy-paste reply, or one that ignores your questions, is a sign to move on."),
        ("h2", "7. Start small"),
        ("p", "If you're unsure, order the basic package first, or a single concept, as a paid test. If you love the result, upgrade or order the rest. It's much cheaper than paying for the premium package and being disappointed."),
        ("h2", "8. Protect yourself"),
        ("check", ["Keep all messages and payments on Fiverr. Your payment is held by Fiverr until you accept the delivery.",
                   "Never pay outside the platform, even if they offer a discount.",
                   "Check the delivery carefully before you click Accept. Ask for revisions first, if needed.",
                   "Make sure you got every file you were promised (vector, PNG, one-colour).",
                   "If something goes wrong, talk to the seller first, then use Fiverr's Resolution Center or support."]),
        ("h2", "Red flags"),
        ("warn", "Move on if a seller: asks you to pay or chat outside Fiverr · replies with a generic message that ignores your brief · has a portfolio that looks like templates or other people's work · promises unlimited revisions in an impossibly short time for a very low price · gets defensive about simple questions."),
        ("h2", "Your pre-hire checklist"),
        ("check", ["My brief is written (positioning, feelings, references, files, budget, deadline).",
                   "The seller has relevant work in a style I like.",
                   "Their numbers and reviews look healthy.",
                   "They replied quickly and answered my questions specifically.",
                   "I know how many concepts and revisions I get, and which files.",
                   "I'm starting with a small order or the basic package."]),
        ("toolbox", [("Fiverr", "https://www.fiverr.com", "Marketplace to hire a freelance designer for your logo or brand kit.", "可以找自由接案設計師做 Logo 或品牌組合的平台。", False),
                     ("Fiverr Logo Maker", "https://www.fiverr.com/logo-maker", "Not ready to brief a designer? Generate logo options first; free to try, pay only to download.", "還沒準備好找設計師？先生成幾款 Logo 看看，免費試用，下載才付費。", False),
                     ("Canva", "https://www.canva.com", "Prefer to do it yourself first? Start from a free logo template.", "想先自己試試？從免費的 Logo 模板開始。", True)]),
        ("p", "Got your logo? Go back to <a href=\"/en/guides/wf-2-brand-look/\">step 2</a> and turn it into a simple brand kit for your videos."),
    ],
},
zh={
    "title": "怎麼在 Fiverr 找到對的 Logo 設計師（不踩雷）",
    "desc": "一份實用清單：寫清楚需求、篩選賣家、看懂數字和評價、先傳一則訊息測試、從小單開始，再用好 Fiverr 的買家保障。",
    "blocks": [
        ("p", "Fiverr 上有成千上萬的 Logo 設計師，價格從幾塊美金到幾百美金都有。難的不是找到設計師，而是找到<b>對的</b>那一位：懂你的品牌、準時交稿、給你真的能用的檔案。這篇一步一步帶你做。"),
        ("tip", "這篇是<a href=\"/zh/guides/wf-2-brand-look/\">短影音流程第 2 步（品牌視覺）</a>的延伸。如果還沒寫好品牌定位，先做<a href=\"/zh/guides/wf-1-brand-positioning/\">第 1 步</a>，需求說明會好寫很多。"),
        ("h2", "1. 搜尋之前，先想清楚你要什麼"),
        ("p", "你的需求寫得多清楚，設計師就能做得多準。花 15 分鐘寫好，可以省下好幾天的來回修改。複製這個範本填一填："),
        ("copy", "Logo 需求說明範本", BRIEF_ZH),
        ("h3", "記得要這些檔案"),
        ("ul", ["<b>向量檔（AI、EPS 或 SVG）：</b>放多大都不會糊掉，這是最重要的一個。",
                "<b>透明背景的 PNG：</b>放在影片、封面和大頭貼上。",
                "<b>單色版本</b>（全白或全黑）：當影片浮水印用。",
                "<b>用到的字體名稱，</b>讓你的影片和封面可以搭配。",
                "加分項目：正方形的圖示版本，和一頁簡單的品牌指南（色碼、字體）。"]),
        ("h3", "設定合理的預算"),
        ("p", "價格差很多。新賣家的基本款 Logo 可能幾十美金；經驗豐富的設計師做整套品牌識別加指南，可能要幾百美金。剛開始的創作者或小生意，通常選有附向量檔的中間價位方案最划算。逛之前先決定預算範圍，才不會被很炫的頁面帶著跑。"),
        ("tip", "想看實際數字？<a href=\"/zh/guides/fiverr-price-guide/\">Fiverr 價格指南</a>列出了 Logo、剪片、縮圖的合理價格範圍，還有怎麼請賣家開打包價。"),
        ("h2", "2. 搜尋和篩選"),
        ("ol", ["搜尋具體一點，例如「minimalist logo」或「logo for fitness coach」，不要只打「logo」。",
                "用篩選功能：預算、交稿時間、賣家資訊（等級、語言；如果在意時差，也可以看國家）。",
                "用新分頁打開 8–10 個賣家頁面，接下來幾步會縮小到 3 個。"]),
        ("tip", "賣家等級（和 Top Rated、Pro 這類標章）適合當第一層篩選，但不是最終答案。很多很棒的設計師剛加入平台，因為還在累積評價，價格反而比較實惠。"),
        ("h2", "3. 看懂賣家頁面的數字"),
        ("p", "每個賣家頁面都會顯示幾個數字。以下是我們自己的參考標準（是原則，不是死規定）："),
        ("table", ["要看什麼", "好的訊號", "為什麼重要"],
         [["評分", "4.7 分以上，至少 20 則評價", "3 則評價的 5.0 分，其實說明不了什麼。"],
          ["回覆時間 / 回覆率", "一天內回覆，回覆率高", "付款前就回得慢，付款後通常更慢。"],
          ["準時交件率", "百分比高", "代表他會安排工作量。"],
          ["近期訂單", "最近幾個月持續有接單", "代表他還活躍，而且還在親自做。"]]),
        ("h2", "4. 仔細看作品集"),
        ("ul", ["<b>相關性：</b>他有沒有做過跟你類似的品牌，或你想要的風格？",
                "<b>穩定度：</b>整個作品集的品質穩不穩？還是只有一件很強、其他都普通？",
                "<b>原創性：</b>Logo 看起來是量身訂做的，還是同一個模板換名字？如果覺得眼熟，用以圖搜圖查一下是不是抄來的。",
                "<b>實際應用：</b>有沒有把 Logo 放在名片、招牌或社群貼文上展示？代表他有在想 Logo 實際會怎麼用。"]),
        ("h2", "5. 像偵探一樣看評價"),
        ("ul", ["跳過「做得很好！」這種五星評價，找有提到<b>溝通、修改、交期</b>的評價。",
                "看 3 星和 4 星的評價，通常最誠實地寫出哪裡出了問題。",
                "看賣家怎麼回應批評。冷靜、願意幫忙是好訊號；急著辯解就不是。",
                "如果很多評價在短時間內一起出現，或每則都寫得很像，要小心。"]),
        ("h2", "6. 下單前，先傳一則訊息"),
        ("p", "挑出 2–3 位設計師，傳一樣的訊息給他們。他們的回覆就是最好的測試：回得快不快、有沒有真的看你的需求、會不會反問好問題。"),
        ("copy", "傳給設計師的第一則訊息", MSG_ZH),
        ("p", "好的設計師會給具體的回答（「我建議做簡單的圖示加文字，因為……」）。如果是罐頭回覆，或直接忽略你的問題，就換下一位。"),
        ("h2", "7. 從小單開始"),
        ("p", "不確定的話，先下最基本的方案，或只做一個初稿，當作付費測試。喜歡的話再升級或加購。這比直接買最貴的方案、結果失望，便宜很多。"),
        ("h2", "8. 保護自己"),
        ("check", ["所有對話和付款都留在 Fiverr 上。你確認收件之前，款項由 Fiverr 保管。",
                   "就算對方說可以打折，也不要在平台外付款。",
                   "按下確認收件（Accept）之前仔細檢查。需要的話先要求修改。",
                   "確認答應給你的檔案都有收到（向量檔、PNG、單色版）。",
                   "出問題時先跟賣家溝通，再用 Fiverr 的 Resolution Center 或聯絡客服。"]),
        ("h2", "危險訊號"),
        ("warn", "遇到這些就換人：要你在 Fiverr 以外付款或聊天 · 用罐頭訊息回覆、完全沒看你的需求 · 作品集看起來像模板或別人的作品 · 超低價、超短時間還說無限次修改 · 簡單的問題也回得很防衛。"),
        ("h2", "下單前檢查清單"),
        ("check", ["需求說明寫好了（定位、感覺、參考、檔案、預算、截止日）。",
                   "賣家有相關作品，風格是我喜歡的。",
                   "數字和評價看起來健康。",
                   "回覆很快，而且具體回答了我的問題。",
                   "我知道會有幾個初稿、可以改幾次、會拿到哪些檔案。",
                   "我先從小單或基本方案開始。"]),
        ("toolbox", [("Fiverr", "https://www.fiverr.com", "Marketplace to hire a freelance designer for your logo or brand kit.", "可以找自由接案設計師做 Logo 或品牌組合的平台。", False),
                     ("Fiverr Logo Maker", "https://www.fiverr.com/logo-maker", "Not ready to brief a designer? Generate logo options first; free to try, pay only to download.", "還沒準備好找設計師？先生成幾款 Logo 看看，免費試用，下載才付費。", False),
                     ("Canva", "https://www.canva.com", "Prefer to do it yourself first? Start from a free logo template.", "想先自己試試？從免費的 Logo 模板開始。", True)]),
        ("p", "拿到 Logo 了嗎？回到<a href=\"/zh/guides/wf-2-brand-look/\">第 2 步</a>，把它變成影片用的簡單品牌組合。"),
    ],
})
