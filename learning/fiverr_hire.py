"""Fiverr hiring guides (8 Dec 2026): what to pay, and how to hire a video editor.

Written for the "hook post -> guide -> Fiverr" path the owner asked for (8 Dec 2026).
Price figures come from Fiverr's own cost guide for video editors (dated 3 Aug 2026: basic job about $65,
social videos from $10 a minute, 1 minute of finished video = 1-2 hours of editing, high-end commercial up to $450 a minute),
Fiverr's logo cost guide (basic logo, 3 concepts + 2 revisions, about $63-$200) and live gig listings checked 8 Dec 2026
(Reels/Shorts gigs from about $20-$30, top sellers from $60-$70; thumbnails from $5, typical job about $18-$50).
They are ranges, not quotes: always check the gig. No promo code is invented: Fiverr publishes no standing buyer code.
"""
from brand_links import BRANDS
from guides import guide

FV = BRANDS["Fiverr"]["ref"]  # used exactly as given by the owner
PRICE_SLUG = "fiverr-price-guide"
EDITOR_SLUG = "hire-a-video-editor-on-fiverr"
UPDATED = "2026-12-08"

BUNDLE_EN = """Hi [name], I liked your [Reels / thumbnails / logos] for [similar client in your portfolio].

I'm planning [8 Reels a month / 10 thumbnails / a logo + social kit] for [my business, one line].
Before I order, could you send me a custom offer for the bundle?

- What I'll send: [raw clips / brief / brand colours and fonts]
- What I need back: [format, length, files]
- Timeline: [first delivery by ___, then ___ per week]

If it works well, I'd like to keep working with you monthly. Thanks!"""

BUNDLE_ZH = """[賣家名字] 你好，我很喜歡你幫 [作品集裡類似的客戶] 做的 [Reels / 縮圖 / Logo]。

我打算做 [每月 8 支 Reels / 10 張縮圖 / Logo＋社群素材]，是給 [你的生意，一句話] 用的。
下單前，可以幫我開一個打包價的客製報價（custom offer）嗎？

- 我會提供：[原始影片 / 需求說明 / 品牌顏色和字體]
- 我需要的成品：[格式、長度、檔案]
- 時程：[第一批 ___ 前交，之後每週 ___]

合作順利的話，希望可以每個月固定找你。謝謝！"""

BRIEF_EN = """Video type: [Reel / Short / TikTok / YouTube video], [length] seconds/minutes
How many: [1 test video first, then ___ a month]
Who it's for: [your audience in one line]
Style I like (links): [2-3 videos] - what I like: [pace, captions, zooms, music]
Must have: captions in [language], [logo / brand colours / font], hook in the first 3 seconds
Don't want: [e.g. heavy effects, meme sounds, fast flashing]
Music: [I'll send licensed tracks / use the music from my own Epidemic Sound account / no music]
What I'll send: raw clips in a shared folder + notes with timestamps
What I need back: MP4, 1080x1920 (9:16), plus [thumbnail / cover frame]
Deadline: [date]   Budget: [range per video]"""

BRIEF_ZH = """影片類型：[Reels / Shorts / TikTok / YouTube 影片]，長度 [__] 秒／分鐘
數量：[先做 1 支測試，之後每月 __ 支]
給誰看：[一句話描述你的觀眾]
喜歡的風格（附連結）：[2–3 支影片]，喜歡它的：[節奏、字幕、放大鏡頭、音樂]
一定要有：[語言] 字幕、[Logo / 品牌色 / 字體]、前 3 秒要有開場鉤子
不要的：[例如：太多特效、迷因音效、快速閃爍]
音樂：[我提供有授權的音樂 / 用我自己 Epidemic Sound 帳號的音樂 / 不用音樂]
我會提供：放在共用資料夾的原始影片＋標了時間點的說明
我需要的成品：MP4，1080x1920（9:16），加上 [縮圖 / 封面畫面]
截止日：[日期]　預算：[每支的價格範圍]"""

MSG_EN = """Hi! I'm looking for an editor for [type of video] for [business / channel, one line].
I've attached a short brief and 2 videos in the style I like.

A few questions before I order:
1. Could we start with one test video?
2. How many revisions are included, and how fast do you usually deliver?
3. Do you add captions yourself, and in which languages?
4. Where does the music come from? (I need it to be properly licensed.)
5. If it goes well, could you give me a monthly price for [number] videos?

Thanks!"""

MSG_ZH = """你好！我在找人幫 [你的生意／頻道，一句話] 剪 [影片類型]。
附上簡單的需求說明，和 2 支我喜歡的風格。

下單前想先問：
1. 可以先做一支測試影片嗎？
2. 包含幾次修改？通常多久交件？
3. 字幕是你自己上的嗎？可以做哪些語言？
4. 音樂從哪裡來？（我需要有正式授權的音樂）
5. 合作順利的話，每月 [數量] 支可以給我月費報價嗎？

謝謝！"""

FEEDBACK_EN = """Thanks for the first cut! Notes below:
0:00-0:03 - hook: please start on the line "[...]" instead
0:08 - cut the pause here
0:14 - caption typo: "[...]" should be "[...]"
0:20 - music a bit loud under my voice, please lower it
Ending - add my logo for the last 2 seconds
Everything else is great, especially [something specific]."""

FEEDBACK_ZH = """謝謝第一版！修改意見如下：
0:00–0:03 開場：請改從「[...]」這句開始
0:08 這裡的停頓剪掉
0:14 字幕錯字：「[...]」應該是「[...]」
0:20 音樂蓋過人聲，請調小一點
結尾：最後 2 秒加上我的 Logo
其他都很好，特別是 [具體說一個優點]。"""

PRICE_TABLE_EN = (["Job", "Budget gigs start at", "A fair range for most small businesses", "What the high end adds"],
                  [["Logo", "About $15–$30 (often PNG only)", "About $63–$200 for 3 concepts + 2 revision rounds", "Full brand identity, guide, stationery: several hundred"],
                   ["Short video edit (Reel / Short, under 60 s)", "About $20–$30 per video", "About $50–$100 per video with captions, B-roll and music", "Agencies and Top Rated sellers often start at $60–$70+ per video"],
                   ["YouTube / longer edit", "Social videos from about $10 per finished minute", "A basic editing job averages about $65", "High-end commercial work: up to about $450 per minute"],
                   ["Thumbnail", "From about $5", "About $18–$50 per thumbnail", "Packs of 10+ with A/B versions and a matching style"]])
PRICE_TABLE_ZH = (["工作", "便宜的方案大約從", "大部分小生意合理的價位", "高價位多了什麼"],
                  [["Logo", "約 15–30 美元（常常只有 PNG）", "約 63–200 美元：3 個初稿＋2 輪修改", "整套品牌識別、品牌指南、名片文具：幾百美元"],
                   ["短影音剪輯（Reels / Shorts，60 秒內）", "每支約 20–30 美元", "每支約 50–100 美元，含字幕、補充畫面、音樂", "工作室和 Top Rated 賣家常常每支 60–70 美元起"],
                   ["YouTube／較長的影片", "社群影片每分鐘成片約 10 美元起", "基本剪輯平均約 65 美元一件", "高規格商業影片：每分鐘可到約 450 美元"],
                   ["縮圖", "約 5 美元起", "每張約 18–50 美元", "10 張以上的套裝，含 A/B 版本、風格統一"]])

# ---------------------------------------------------------------------------------------------------------------
guide(PRICE_SLUG, None, 9, UPDATED, kind="workflow", mission="content",
en={
    "title": "What should you pay on Fiverr? A fair-price guide for logos, video editing and thumbnails",
    "desc": "Real price ranges for the jobs creators and small businesses hire most, what pushes the price up, how to read the 3 packages, and honest ways to pay less (with a copy-paste message).",
    "blocks": [
        ("p", "The first time you search Fiverr, the prices make no sense. One logo is $15, the next is $400. One editor wants $20 a video, another $150. So people either pick the cheapest and get burned, or get scared and do everything themselves at midnight."),
        ("p", "This guide gives you the <b>numbers</b>: what each common job usually costs, what you're actually paying for, and how to get a fair price without haggling like a market stall. Prices are in US dollars (Fiverr shows them in your local currency) and were checked in December 2026."),
        ("h2", "The short answer: price ranges for 4 common jobs"),
        ("table", PRICE_TABLE_EN[0], PRICE_TABLE_EN[1]),
        ("tip", "Sources: Fiverr's own cost guides for video editors and logos, plus live gig listings checked on 8 Dec 2026. These are ranges, not quotes. Every seller sets their own prices, so always read the gig."),
        ("p", "For most people starting out, the sweet spot is the <b>middle column</b>. The cheapest gigs are fine for a quick test, but they often leave out the things you'll need later (vector files, captions, revisions)."),
        ("h2", "Why one editor costs $20 and another $150"),
        ("p", "You're not paying for the file. You're paying for <b>hours</b> and <b>judgement</b>. Fiverr's own guide says one minute of finished video can take 1–2 hours of editing, and a polished 3-minute video can take 6–12 hours. These are the things that move the price:"),
        ("ul", ["<b>Length and complexity:</b> cuts and captions are quick; motion graphics, colour grading and sound design are slow.",
                "<b>Revisions:</b> 1 revision vs unlimited is a big difference in the seller's time.",
                "<b>Speed:</b> 24-hour delivery usually costs extra.",
                "<b>Files and rights:</b> vector logo files, project files and full commercial rights are often only in the higher packages.",
                "<b>Experience:</b> Level 2, Top Rated and Pro sellers charge more because they've proven they deliver."]),
        ("h2", "How to read the 3 packages (Basic, Standard, Premium)"),
        ("p", "Most gigs have three packages. Don't compare the price, compare <b>what's included</b>:"),
        ("table", ["Check this", "Why it matters"],
         [["Number of concepts or videos", "\"From $20\" might be one 15-second video."],
          ["Revisions", "Basic often has 1. A clear brief means you'll rarely need more than 2."],
          ["Files", "For logos you need a vector file (AI/EPS/SVG). For video, ask for the MP4 in 9:16 and 16:9 if you post on both."],
          ["Commercial use", "If you'll use it for your business, make sure it's included."],
          ["Delivery time", "Standard delivery is cheaper. Plan a few days ahead."]]),
        ("p", "A simple rule: <b>pay more for what's hard to redo</b>. A logo with proper files lasts years, so it's worth the Standard package. A single test Reel can be Basic."),
        ("h2", "Worked example: a café that wants 8 Reels a month"),
        ("p", "Just maths, not a quote. The owner films clips on a phone and wants someone else to edit."),
        ("ul", ["At the budget end: 8 × $25 = <b>$200 a month</b>. Fine for simple cuts, but captions and music may be extra.",
                "In the fair middle: 8 × $60 = <b>$480 a month</b>, with captions, a hook in the first seconds and licensed music.",
                "With a monthly bundle from one editor, the price per video often drops, and the style stays consistent."]),
        ("p", "Compare that with the alternative: if each Reel takes you 1–2 hours, that's 8–16 hours a month of your own time."),
        ("h2", "Is there a Fiverr promo code? (The honest answer)"),
        ("p", "Fiverr doesn't publish a standing discount code for new buyers, and most \"Fiverr coupon\" sites list codes that don't work. Don't waste time on them. These are the ways that actually lower the price:"),
        ("ol", ["<b>Ask for a bundle price.</b> Sellers can send you a custom offer. Ordering 8 videos or 10 thumbnails at once is the most normal reason to ask.",
                "<b>Start with one paid test.</b> A $25 test is cheaper than a $300 package you don't like.",
                "<b>Write a clear brief.</b> Fewer revisions means you stay inside the package you paid for, with no add-ons.",
                "<b>Choose standard delivery.</b> Rush delivery is one of the most common extra fees.",
                "<b>Watch for seller coupons.</b> Some sellers send coupons to clients they've worked with. They're applied at checkout, one per order."]),
        ("copy", "Message: ask for a bundle price", BUNDLE_EN),
        ("warn", "Never pay outside Fiverr, even if a seller offers a discount for it. Payments on Fiverr are held until you accept the delivery, and you lose that protection the moment you pay elsewhere."),
        ("h2", "What \"too cheap\" usually means"),
        ("ul", ["The logo is a template with your name swapped in.",
                "The \"from $5\" price is for something tiny, and everything you actually need is an extra.",
                "No vector files, no captions, or no commercial rights unless you upgrade.",
                "A portfolio that looks like other people's work."]),
        ("p", "Cheap isn't always bad. Many good sellers are new and still building reviews. Just test them with something small first."),
        ("h2", "Your fair-price checklist"),
        ("check", ["I know which job I need and roughly what it costs (table above).",
                   "I compared what's included in the packages, not just the price.",
                   "The package includes the files and rights I need.",
                   "I'm starting with one paid test, or asking for a bundle price.",
                   "I checked the total at checkout (a service fee is added) before paying.",
                   "Everything stays on Fiverr: messages and payment."]),
        ("cta", "Browse sellers on Fiverr", FV),
        ("faq", [("Do I need to tip on Fiverr?", "No. Tipping is optional. If a seller went beyond what you paid for, a tip or a detailed review is a nice thank-you, but it isn't expected."),
                 ("Why is the total at checkout higher than the gig price?", "Fiverr adds a buyer service fee at checkout. Check the final total before you pay, especially on small orders."),
                 ("Is the cheapest gig ever a good idea?", "For a quick test, yes. For something you'll use for years, like a logo, the middle packages are usually better value because they include the files you need."),
                 ("Can I negotiate on Fiverr?", "You can ask, politely. The most normal way is a custom offer for a bundle (several videos or a monthly plan). Lowballing a single small order rarely goes well."),
                 ("Which job should I hire out first?", "The one that takes you the most hours and that someone else can do well with a clear brief. For most creators, that's editing.")]),
        ("next", EDITOR_SLUG),
        ("next", "how-to-find-a-logo-designer-on-fiverr"),
    ],
},
zh={
    "title": "在 Fiverr 該付多少錢？Logo、剪片、縮圖的合理價格指南",
    "desc": "創作者和小生意最常外包的工作，實際價格範圍是多少、什麼會讓價格變高、三個方案怎麼看，以及真的能省錢的方法（附可以直接複製的訊息）。",
    "blocks": [
        ("p", "第一次逛 Fiverr，價格會讓人很困惑。一個 Logo 15 美元，下一個 400 美元；有人剪一支 20 美元，有人要 150 美元。結果很多人不是挑最便宜的然後踩雷，就是怕了，半夜自己硬剪。"),
        ("p", "這篇直接給你<b>數字</b>：常見的工作通常多少錢、你實際上在付什麼，以及怎麼拿到合理的價格，不用像菜市場殺價。價格以美元計（Fiverr 會顯示成你當地的幣值），2026 年 12 月確認。"),
        ("h2", "先給答案：4 種常見工作的價格範圍"),
        ("table", PRICE_TABLE_ZH[0], PRICE_TABLE_ZH[1]),
        ("tip", "資料來源：Fiverr 官方的剪輯師和 Logo 費用指南，以及 2026 年 12 月 8 日查看的服務頁面。這是範圍，不是報價。每位賣家價格都不同，下單前一定要看清楚。"),
        ("p", "剛開始的人，最划算的通常是<b>中間那一欄</b>。最便宜的方案拿來測試沒問題，但常常少了你之後一定會需要的東西（向量檔、字幕、修改次數）。"),
        ("h2", "為什麼有人 20 美元、有人 150 美元？"),
        ("p", "你付的不是一個檔案，而是<b>時間</b>和<b>判斷力</b>。Fiverr 官方指南說，一分鐘的成片可能要剪 1–2 小時，一支精緻的 3 分鐘影片可能要 6–12 小時。影響價格的是這些："),
        ("ul", ["<b>長度和複雜度：</b>剪接、上字幕很快；動態圖像、調色、音效設計很花時間。",
                "<b>修改次數：</b>改 1 次和無限次，對賣家來說差很多時間。",
                "<b>交件速度：</b>24 小時急件通常要加價。",
                "<b>檔案和權利：</b>Logo 向量檔、專案原始檔、完整商用權，常常只在比較貴的方案裡。",
                "<b>經驗：</b>Level 2、Top Rated、Pro 賣家比較貴，因為他們已經證明會交件。"]),
        ("h2", "三個方案（Basic、Standard、Premium）怎麼看"),
        ("p", "大部分服務都有三個方案。不要比價格，要比<b>包含了什麼</b>："),
        ("table", ["要看什麼", "為什麼重要"],
         [["初稿或影片數量", "「20 美元起」可能只是一支 15 秒的影片。"],
          ["修改次數", "Basic 常常只有 1 次。需求寫清楚，通常改 2 次內就夠。"],
          ["檔案", "Logo 一定要向量檔（AI/EPS/SVG）。影片如果兩邊都發，記得要 9:16 和 16:9 的 MP4。"],
          ["商業使用", "要用在生意上，確認有包含。"],
          ["交件時間", "一般交期比較便宜，提早幾天規劃。"]]),
        ("p", "一個簡單的原則：<b>難重做的東西，多花一點</b>。一個檔案齊全的 Logo 可以用好幾年，值得選 Standard；一支測試用的 Reels，Basic 就好。"),
        ("h2", "實際算一次：一間咖啡廳每月要 8 支 Reels"),
        ("p", "單純算數，不是報價。老闆自己用手機拍素材，想找人剪。"),
        ("ul", ["便宜的做法：8 × 25 美元 = <b>每月 200 美元</b>。簡單剪接可以，但字幕和音樂可能要另外加。",
                "合理的中間價：8 × 60 美元 = <b>每月 480 美元</b>，含字幕、前幾秒的開場鉤子、有授權的音樂。",
                "跟同一位剪輯師談月包，每支的價格常常會降，風格也會比較一致。"]),
        ("p", "換個角度比較：如果一支 Reels 你自己要剪 1–2 小時，每個月就是 8–16 小時你自己的時間。"),
        ("h2", "有沒有 Fiverr 優惠碼？（老實說）"),
        ("p", "Fiverr 沒有公開、長期給新買家的折扣碼，網路上很多「Fiverr 優惠碼」網站列的碼都不能用，不用浪費時間。真的能讓價格變低的是這些："),
        ("ol", ["<b>問打包價。</b>賣家可以開客製報價（custom offer）給你。一次要 8 支影片或 10 張縮圖，是最自然的開口理由。",
                "<b>先付費測試一支。</b>25 美元的測試，比買了 300 美元的套裝才發現不喜歡便宜很多。",
                "<b>需求寫清楚。</b>修改次數少，就不會超出你買的方案、被加價。",
                "<b>選一般交期。</b>急件是最常見的加價項目之一。",
                "<b>留意賣家折價券。</b>有些賣家會發折價券給合作過的客人，結帳時使用，一張訂單限用一張。"]),
        ("copy", "訊息範本：問打包價", BUNDLE_ZH),
        ("warn", "就算賣家說可以打折，也絕對不要在 Fiverr 以外付款。在 Fiverr 上付款，錢會先由平台保管，等你確認收件才給賣家；一旦在外面付款，這個保障就沒了。"),
        ("h2", "「太便宜」通常代表什麼"),
        ("ul", ["Logo 其實是模板，只是換上你的名字。",
                "「5 美元起」只買得到很小的東西，你真正需要的全部要加價。",
                "沒有向量檔、沒有字幕，或要升級才有商用權。",
                "作品集看起來像別人的作品。"]),
        ("p", "便宜不一定不好，很多好賣家剛加入、還在累積評價。只是記得先用小單測試。"),
        ("h2", "合理價格檢查清單"),
        ("check", ["我知道自己要外包哪一項，大概多少錢（看上面的表）。",
                   "我比較了各方案包含什麼，不只是看價格。",
                   "方案裡有我需要的檔案和使用權。",
                   "我先付費測試一支，或請賣家開打包價。",
                   "付款前確認了結帳總額（會加上服務費）。",
                   "所有對話和付款都留在 Fiverr 上。"]),
        ("cta", "到 Fiverr 看看賣家", FV),
        ("faq", [("在 Fiverr 需要給小費嗎？", "不需要，小費是自由的。如果賣家做得比你付的還多，給小費或寫一則具體的好評都是很好的感謝方式，但沒有人會期待。"),
                 ("為什麼結帳金額比服務價格高？", "Fiverr 結帳時會加上買家服務費。付款前看清楚最後的總額，小額訂單尤其要注意。"),
                 ("最便宜的方案有時候可以選嗎？", "拿來快速測試可以。要用好幾年的東西，像 Logo，中間價位通常比較划算，因為檔案比較齊全。"),
                 ("在 Fiverr 可以殺價嗎？", "可以禮貌地問。最自然的方式是請賣家開打包價（好幾支影片或月包）。單一小訂單硬砍價，通常結果不好。"),
                 ("第一個該外包的是什麼？", "最花你時間、而且別人看著清楚的需求說明就能做好的那一項。對大部分創作者來說，就是剪片。")]),
        ("next", EDITOR_SLUG),
        ("next", "how-to-find-a-logo-designer-on-fiverr"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide(EDITOR_SLUG, None, 10, UPDATED, kind="workflow", mission="content",
en={
    "title": "How to hire a video editor on Fiverr (brief, first message and fair prices)",
    "desc": "Stop editing at midnight. A step-by-step way to find a short-video editor on Fiverr: what to pay, the brief to send, the message that filters out bad sellers, and how to give feedback.",
    "blocks": [
        ("p", "Picture this: you film 4 clips on your phone on Sunday, drop them in a folder, and by Wednesday you have 4 finished Reels with captions, a strong first 3 seconds and music that won't get you muted. You spend the week replying to comments instead of fighting an editing app."),
        ("p", "That's what a good editor gives you. The hard part is finding one who gets your style on the first try. Here's the process, with the templates to copy."),
        ("tip", "If you haven't decided what to pay yet, read <a href=\"/en/guides/fiverr-price-guide/\">our Fiverr price guide</a> first. Short version: most short-video edits with captions and music land around $50–$100 per video, with budget gigs from about $20–$30."),
        ("h2", "1. Decide exactly what you're buying"),
        ("p", "\"Video editing\" is too vague. Editors price on length, style and extras, so be specific before you search:"),
        ("ul", ["<b>Format:</b> Reels / Shorts / TikTok (9:16), or YouTube (16:9)?",
                "<b>Length and quantity:</b> 30-second videos, 8 a month?",
                "<b>Style:</b> find 2–3 videos you'd love yours to look like. This one step saves more revisions than anything else.",
                "<b>Extras:</b> captions (which language?), B-roll, zooms, sound effects, a thumbnail or cover frame.",
                "<b>Music:</b> where it comes from. A trending song can get your video muted. Use tracks you're licensed for, for example from your own <a href=\"/en/guides/how-to-use-epidemic-sound/\">Epidemic Sound</a> account, and send them to the editor."]),
        ("copy", "Video editing brief template", BRIEF_EN),
        ("h2", "2. Search like a buyer who knows what they want"),
        ("ol", ["Search the result you want, not the skill: \"Instagram Reels editor captions\", \"YouTube Shorts editing talking head\", \"podcast clips editor\".",
                "Filter by budget and delivery time. Turn on seller details if language or time zone matters.",
                "Open 8–10 gigs in new tabs. You'll cut them down to 3."]),
        ("h2", "3. Judge the portfolio in 3 minutes"),
        ("p", "Watch their samples the way your audience will: on your phone, with the sound on."),
        ("table", ["Watch for", "Good sign", "Bad sign"],
         [["First 3 seconds", "Starts with the most interesting line or image", "Logo intro, slow fade-in"],
          ["Captions", "Easy to read, timed with the voice, no typos", "Tiny text, out of sync"],
          ["Pace", "Pauses and filler words removed", "Dead air, long silences"],
          ["Audio", "Voice clear, music sits underneath", "Music drowns the voice"],
          ["Relevance", "Videos like yours (talking head, product, food...)", "Only cinematic travel clips when you need talking head"]]),
        ("p", "Then check the numbers: a rating of about 4.7+ with 20+ reviews, quick replies and recent orders. Read the 3- and 4-star reviews too. They tell you what goes wrong."),
        ("h2", "4. Send one message to your top 3"),
        ("p", "Send the same message to each. How they reply is the real test: do they answer every question, and do they ask anything back about your audience?"),
        ("copy", "First message to an editor", MSG_EN),
        ("p", "A good editor replies with specifics (\"For talking head I'd cut every pause and add keyword captions...\"). A copy-paste reply that ignores your questions means move on."),
        ("h2", "5. Order one paid test video"),
        ("p", "Don't buy a monthly package first. Order one video from your best 1–2 candidates. For about the price of a lunch, you'll know who understands your style. Then ask the winner for a bundle price for the month."),
        ("h2", "6. Hand over footage the easy way"),
        ("ul", ["One shared folder (Google Drive works) per video: <b>01-raw</b>, <b>02-music</b>, <b>03-brand</b> (logo, fonts, colours).",
                "Name clips in order: 01-hook.mp4, 02-tip-one.mp4...",
                "Add a short note with timestamps: \"use the take at 0:42, not the first one\".",
                "Film in good light with clean audio. An editor can't fix a dark, echoing clip."]),
        ("h2", "7. Give feedback with timestamps"),
        ("p", "\"Make it more engaging\" is impossible to act on. Timestamped notes are fast to fix and use fewer revisions:"),
        ("copy", "Feedback template", FEEDBACK_EN),
        ("tip", "<b>The tool we use for this: <a href=\"https://frame.io\" target=\"_blank\" rel=\"noopener\">Frame.io</a>.</b> Upload the video, pause where something is wrong and type your comment. It sticks to that exact second, and your editor replies right under it, so nothing gets lost in a chat. The free plan covers 2 people, 2 projects and 2GB (checked 16 December 2026), which is enough for you and one editor. We earn nothing from this one, we just like it."),
        ("p", "Once you're happy, save the notes. After 2–3 videos, your editor knows your style and you'll barely need revisions."),
        ("h2", "Red flags"),
        ("warn", "Move on if an editor: asks to move to WhatsApp or another payment method · sends a generic reply that ignores your brief · uses trending songs without asking about licensing · shows a portfolio of styles nothing like their gig · promises unlimited revisions at a price that seems impossible."),
        ("h2", "Your hiring checklist"),
        ("check", ["I know my format, length, quantity and style references.",
                   "My brief is written (copy the template above).",
                   "Music comes from a source I'm licensed for.",
                   "I watched the portfolios on my phone with the sound on.",
                   "3 editors got the same message; I compared their replies.",
                   "I'm ordering one paid test video before any bundle.",
                   "Messages and payment stay on Fiverr."]),
        ("cta", "Find a video editor on Fiverr", FV),
        ("faq", [("How much should I pay for a Reel or Short?", "Budget gigs start around $20–$30 per video. With captions, B-roll and music, about $50–$100 per video is common. Monthly bundles from one editor are often cheaper per video. See the <a href=\"/en/guides/fiverr-price-guide/\">price guide</a>."),
                 ("Should the editor choose the music?", "Only if they can show it's licensed for your use. The safest way is to pick tracks from a service you subscribe to and send them over."),
                 ("How many revisions should I need?", "With a clear brief and style references, usually 1–2. If you need more every time, the brief or the editor isn't a good fit."),
                 ("Can I hire an editor who speaks Chinese?", "Yes. Use the seller language filter, and say in your brief which language the captions need to be in."),
                 ("What if I don't like the delivery?", "Ask for a revision with timestamped notes first. If it still isn't what was agreed, talk to the seller, then use Fiverr's Resolution Center. Don't accept the delivery until you're happy.")]),
        ("next", PRICE_SLUG),
        ("next", "wf-6-editing"),
    ],
},
zh={
    "title": "怎麼在 Fiverr 找剪輯師（需求範本、第一則訊息、合理價格）",
    "desc": "不用再半夜自己剪片。一步一步教你在 Fiverr 找短影音剪輯師：該付多少、要給什麼需求說明、哪一則訊息可以篩掉不適合的賣家，以及怎麼給修改意見。",
    "blocks": [
        ("p", "想像一下：週日用手機拍 4 段素材，丟進資料夾，週三就拿到 4 支剪好的 Reels：有字幕、前 3 秒抓得住人、配樂也不會害你被靜音。這一週你只需要回留言，不用跟剪輯軟體搏鬥。"),
        ("p", "好的剪輯師能給你的就是這個。難的是找到一位第一次就懂你風格的人。以下是完整流程，範本都可以直接複製。"),
        ("tip", "還不確定預算的話，先看<a href=\"/zh/guides/fiverr-price-guide/\">我們的 Fiverr 價格指南</a>。簡單說：含字幕和音樂的短影音，大多每支約 50–100 美元；便宜的方案約 20–30 美元起。"),
        ("h2", "1. 先想清楚你要買什麼"),
        ("p", "「剪片」太籠統了。剪輯師是看長度、風格和額外項目來報價的，搜尋前先具體一點："),
        ("ul", ["<b>格式：</b>Reels／Shorts／TikTok（9:16），還是 YouTube（16:9）？",
                "<b>長度和數量：</b>30 秒的影片，一個月 8 支？",
                "<b>風格：</b>找 2–3 支你希望做成那樣的影片。這一步省下的修改次數，比什麼都多。",
                "<b>額外項目：</b>字幕（什麼語言？）、補充畫面、鏡頭放大、音效、縮圖或封面。",
                "<b>音樂：</b>從哪裡來？用熱門歌可能被靜音。用你有授權的音樂，例如你自己 <a href=\"/zh/guides/how-to-use-epidemic-sound/\">Epidemic Sound</a> 帳號裡的，再傳給剪輯師。"]),
        ("copy", "剪輯需求說明範本", BRIEF_ZH),
        ("h2", "2. 用「知道自己要什麼」的方式搜尋"),
        ("ol", ["搜尋你要的成果，而不是技能：「Instagram Reels editor captions」、「YouTube Shorts editing talking head」、「podcast clips editor」。",
                "用預算和交件時間篩選。在意語言或時差的話，打開賣家資訊篩選。",
                "用新分頁打開 8–10 個服務，接下來縮小到 3 個。"]),
        ("h2", "3. 3 分鐘看懂作品集"),
        ("p", "用你的觀眾會看的方式看他的作品：用手機、開聲音。"),
        ("table", ["看什麼", "好的訊號", "壞的訊號"],
         [["前 3 秒", "一開始就是最有趣的一句話或畫面", "Logo 片頭、慢慢淡入"],
          ["字幕", "好讀、跟聲音對得上、沒有錯字", "字太小、對不上"],
          ["節奏", "停頓和贅詞都剪掉了", "空白、長時間沉默"],
          ["聲音", "人聲清楚，音樂在底下", "音樂蓋過人聲"],
          ["相關性", "有跟你類似的影片（說話型、產品、美食……）", "你要說話型，他只有電影感旅遊片"]]),
        ("p", "再看數字：評分大約 4.7 以上、20 則以上評價、回覆快、最近有接單。也看看 3 星和 4 星評價，它們會告訴你哪裡容易出問題。"),
        ("h2", "4. 傳一則訊息給前 3 名"),
        ("p", "每個人傳一樣的訊息。他們怎麼回才是真正的測試：有沒有回答每個問題？有沒有反問你的觀眾是誰？"),
        ("copy", "傳給剪輯師的第一則訊息", MSG_ZH),
        ("p", "好的剪輯師會具體回答（「說話型影片我會剪掉所有停頓、加關鍵字字幕……」）。如果是罐頭回覆、沒回答你的問題，就換下一位。"),
        ("h2", "5. 先付費測試一支"),
        ("p", "不要一開始就買月包。從最好的 1–2 位各下一支。大概一頓午餐的錢，就知道誰懂你的風格。再請勝出的那位開整個月的打包價。"),
        ("h2", "6. 用簡單的方式交素材"),
        ("ul", ["每支影片一個共用資料夾（Google Drive 就可以）：<b>01-原始素材</b>、<b>02-音樂</b>、<b>03-品牌</b>（Logo、字體、顏色）。",
                "素材照順序命名：01-開場.mp4、02-重點一.mp4……",
                "加一段有時間點的說明：「用 0:42 那一次，不要第一次」。",
                "拍的時候光線要夠、收音要乾淨。太暗、有回音的素材，剪輯師也救不了。"]),
        ("h2", "7. 用時間點給修改意見"),
        ("p", "「再吸引人一點」沒辦法改。標時間點的意見改得快，也比較省修改次數："),
        ("copy", "修改意見範本", FEEDBACK_ZH),
        ("tip", "<b>我們自己在用的工具：<a href=\"https://frame.io\" target=\"_blank\" rel=\"noopener\">Frame.io</a>。</b>把影片上傳，看到要改的地方就暫停、直接打字。留言會停在那一秒，剪輯師也能在下面回覆，不用再翻聊天紀錄找。免費方案是 2 個人、2 個專案、2GB（2026 年 12 月 16 日查的），你加一位剪輯師剛好夠用。這個我們沒有拿佣金，純粹覺得好用。"),
        ("p", "滿意之後把這些意見存起來。合作 2–3 支之後，剪輯師就會懂你的風格，幾乎不用再改。"),
        ("h2", "危險訊號"),
        ("warn", "遇到這些就換人：要你改用 WhatsApp 或其他方式付款 · 罐頭回覆、完全沒看你的需求 · 用熱門歌卻不提授權 · 作品集風格跟服務頁面完全不同 · 價格低到不合理還說無限次修改。"),
        ("h2", "找剪輯師檢查清單"),
        ("check", ["我知道格式、長度、數量和參考風格。",
                   "需求說明寫好了（複製上面的範本）。",
                   "音樂來自我有授權的地方。",
                   "我用手機、開聲音看過作品集。",
                   "3 位剪輯師收到一樣的訊息，我比較過他們的回覆。",
                   "買月包前，先付費測試一支。",
                   "對話和付款都留在 Fiverr 上。"]),
        ("cta", "到 Fiverr 找剪輯師", FV),
        ("faq", [("一支 Reels 或 Shorts 該付多少？", "便宜的方案每支約 20–30 美元起。含字幕、補充畫面和音樂，每支約 50–100 美元很常見。跟同一位剪輯師談月包，每支通常比較便宜。詳細看<a href=\"/zh/guides/fiverr-price-guide/\">價格指南</a>。"),
                 ("音樂可以讓剪輯師選嗎？", "只有在他能證明這首音樂你可以合法使用時才行。最安全的做法是從你有訂閱的音樂平台挑好，再傳給他。"),
                 ("通常要改幾次？", "需求清楚、有參考影片的話，通常 1–2 次。如果每次都要改很多次，可能是需求說明不夠清楚，或剪輯師不適合。"),
                 ("可以找會中文的剪輯師嗎？", "可以。用賣家語言篩選，並在需求說明裡寫清楚字幕要什麼語言（繁體中文）。"),
                 ("成品不滿意怎麼辦？", "先用標時間點的意見要求修改。如果還是不符合當初說好的內容，先跟賣家溝通，再用 Fiverr 的 Resolution Center。滿意之前不要按確認收件。")]),
        ("next", PRICE_SLUG),
        ("next", "wf-6-editing"),
    ],
})
