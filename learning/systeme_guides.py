"""Batch 1 of the articles inspired by the Systeme.io blog (6 Dec 2026).

The owner asked to cover the same topics as systeme.io/blog (affiliate marketing, email marketing, sales funnels,
online courses, AI for business) with PixPlay's own structure, voice and photos, never the same layout or images.
Each article merges several of their posts and updates them for 2026 (AI writing help, MCP connections, current
prices). Systeme.io facts come from its official pricing and affiliate pages, read 6 Dec 2026. We have not run our
own business on Systeme.io, so it is described from official information, not as a tool we use.
No promised income amounts; examples are labelled as simple maths. Region-neutral wording.
"""
from guides import guide

SIO = "https://systeme.io/?sa=sa0288205816a00d0b9029fed9bcbc1ea4490eec72"  # owner's affiliate link, used verbatim
TOOL_EN = '<a href="/en/tools/systemeio/">our Systeme.io tool guide</a>'
TOOL_ZH = '<a href="/zh/tools/systemeio/">Systeme.io 工具介紹</a>'

# ---------------------------------------------------------------------------------------------------------------
# 1. Affiliate marketing, step by step (affiliate)
guide("affiliate-marketing-step-by-step", None, 8, "2026-12-06", kind="affiliate", mission="start",
en={
    "title": "Affiliate marketing for beginners: a 6-step plan you can start this week",
    "desc": "From picking a topic to your first helpful post with a link: the order to do things in, what to skip, and how to tell if it's working after 90 days.",
    "blocks": [
        ("p", "If you've read <a href=\"/en/guides/what-is-affiliate-marketing/\">what affiliate marketing is</a>, the next question is: what do I actually do on Monday? This is the plan we'd give a friend. It's built for people starting with no audience and no budget, and it takes the slow, honest route."),
        ("h2", "The plan at a glance"),
        ("table", ["Step", "What you do", "Time"], [
            ["1", "Pick one topic and one type of reader", "1 evening"],
            ["2", "Choose a home for your content", "1 evening"],
            ["3", "List the tools and products you already use", "30 minutes"],
            ["4", "Join 2–3 programmes that fit", "1 week (approval)"],
            ["5", "Publish helpful posts, links in some of them", "Ongoing"],
            ["6", "Check what works after 90 days", "1 hour a month"],
        ]),
        ("h2", "Step 1 · Pick a topic you can talk about for a year"),
        ("p", "A good topic sits where three things overlap: something you know or are learning, a problem people already pay to solve, and products with affiliate programmes. \"AI tools for tutors\" works. \"Technology\" is too wide."),
        ("ul", [
            "<b>Narrow the reader, not just the topic.</b> \"Email tools\" is crowded; \"email tools for yoga teachers\" is a place you can win.",
            "<b>Check that people ask about it.</b> Search the topic on Threads, Reddit or YouTube. Lots of questions = good sign.",
            "<b>Check that money changes hands.</b> Search \"[topic] software\" or \"[topic] course\". If nobody sells anything, there's nothing to recommend.",
        ]),
        ("h2", "Step 2 · Choose a home for your content"),
        ("p", "You don't need a website on day one, but you need one place people can find your helpful posts. Pick one main channel and stay with it for at least three months."),
        ("table", ["Home", "Good for", "Watch out for"], [
            ["Threads / Instagram", "Quick tips, conversations, finding your voice", "Some platforms limit link posts; keep links to a few posts a week"],
            ["YouTube / TikTok", "Showing a tool on screen", "More work per post"],
            ["A simple website or blog", "Guides people find on Google months later", "Slow to start; pays off over time"],
            ["Email newsletter", "The audience you own, whatever the algorithms do", "Needs a sign-up page and a reason to join"],
        ]),
        ("tip", "Most people end up with two: one social channel to be found, and an email list to keep in touch. See <a href=\"/en/guides/build-an-email-list/\">how to build an email list from zero</a>."),
        ("h2", "Step 3 · Start with what you already use"),
        ("p", "The easiest products to recommend honestly are the ones on your phone and laptop right now. Write them down, with one line each: what problem it solves for you. This list becomes your first content ideas."),
        ("h2", "Step 4 · Join 2–3 programmes that fit"),
        ("p", "Search \"[product] affiliate program\". Some approve instantly, others review your channel first. Start small: two or three programmes you can talk about naturally beat twenty you never mention."),
        ("p", "Affiliate <b>programmes</b> are run by the company itself (for example, Systeme.io runs its own). Affiliate <b>networks</b> group many brands in one dashboard, which is handy once you promote several. Our guide to <a href=\"/en/guides/how-to-choose-affiliate-programs/\">choosing affiliate programmes</a> has a checklist."),
        ("h2", "Step 5 · Publish helpful posts, and put links in only some of them"),
        ("p", "People click links from someone who already helped them. A simple rhythm that works for most beginners:"),
        ("ol", [
            "<b>Two help posts:</b> answer one question or fix one problem, no link.",
            "<b>One recommendation post:</b> how you solve that problem with a specific tool, with your link and a clear disclosure.",
        ]),
        ("copy", "Prompt: turn your tool list into post ideas", "I help [type of reader] with [problem].\nHere are tools I use and the problem each one solves for me:\n[tool 1]: [problem]\n[tool 2]: [problem]\n\nGive me 10 post ideas. For each: a hook under 15 words, the one problem it solves, and whether it should include a tool recommendation (max 3 of the 10). No hype, no income claims."),
        ("warn", "Always say it's an affiliate link, near the link and in the same language as the post. \"I earn a commission if you buy through this link, at no extra cost to you\" is a good default."),
        ("h2", "Step 6 · Check what works after 90 days"),
        ("p", "Affiliate results lag. Judge your first 90 days on activity and signals, not income:"),
        ("check", [
            "I published at least 3 posts a week for 12 weeks.",
            "I know which 3 posts got the most saves, replies or clicks.",
            "I can see clicks in each affiliate dashboard (even if no sales yet).",
            "I wrote down what those top posts have in common: same reader? same problem?",
            "My next month's ideas are built around that pattern.",
        ]),
        ("h2", "What makes most beginners stop"),
        ("ul", [
            "<b>Too many topics.</b> Readers can't tell what you're for.",
            "<b>Links in every post.</b> It reads like ads, and reach drops.",
            "<b>Quitting at month two.</b> Helpful content compounds; the first months are the slowest.",
        ]),
        ("next", "how-to-choose-affiliate-programs"),
    ],
},
zh={
    "title": "聯盟行銷新手：這週就能開始的 6 步驟計畫",
    "desc": "從選主題到發出第一篇附連結的教學文：先做什麼、什麼可以先跳過，以及 90 天後怎麼判斷有沒有效。",
    "blocks": [
        ("p", "如果你已經看過<a href=\"/zh/guides/what-is-affiliate-marketing/\">聯盟行銷是什麼</a>，下一個問題通常是：那我星期一到底要做什麼？這是我們會給朋友的計畫，適合沒有粉絲、沒有預算的人，走的是慢但誠實的路。"),
        ("h2", "計畫一覽"),
        ("table", ["步驟", "要做什麼", "時間"], [
            ["1", "選一個主題、一種讀者", "一個晚上"],
            ["2", "決定內容放在哪裡", "一個晚上"],
            ["3", "列出你已經在用的工具和產品", "30 分鐘"],
            ["4", "加入 2–3 個適合的聯盟計畫", "一週（等審核）"],
            ["5", "發有幫助的內容，部分附連結", "持續"],
            ["6", "90 天後檢查什麼有效", "每月 1 小時"],
        ]),
        ("h2", "第 1 步 · 選一個你能聊一整年的主題"),
        ("p", "好主題是三件事的交集：你懂（或正在學）的東西、大家本來就願意花錢解決的問題、有聯盟計畫的產品。「家教老師的 AI 工具」可以；「科技」太大了。"),
        ("ul", [
            "<b>縮小讀者，不只縮小主題。</b>「email 工具」很擠；「瑜伽老師用的 email 工具」才有機會。",
            "<b>確認大家真的在問。</b>在 Threads、Reddit、YouTube 搜尋這個主題，問題很多就是好訊號。",
            "<b>確認有人在花錢。</b>搜尋「主題＋軟體」或「主題＋課程」，如果沒人在賣東西，就沒東西可以推薦。",
        ]),
        ("h2", "第 2 步 · 決定內容放在哪裡"),
        ("p", "第一天不需要網站，但你需要一個讓人找得到你教學內容的地方。選一個主要平台，至少經營三個月。"),
        ("table", ["地方", "適合", "要注意"], [
            ["Threads / Instagram", "短技巧、互動、找到自己的說話方式", "有些平台會限制連結貼文，一週只放幾篇"],
            ["YouTube / TikTok", "在畫面上示範工具", "每篇比較花時間"],
            ["簡單的網站或部落格", "幾個月後還會被 Google 搜到的教學", "起步慢，但會累積"],
            ["電子報", "真正屬於你的讀者，演算法怎麼變都不怕", "需要訂閱頁和一個訂閱的理由"],
        ]),
        ("tip", "大部分人最後會有兩個：一個社群平台讓人發現你，一份 email 名單保持聯絡。看<a href=\"/zh/guides/build-an-email-list/\">怎麼從零開始建立 email 名單</a>。"),
        ("h2", "第 3 步 · 從你已經在用的東西開始"),
        ("p", "最容易誠實推薦的，就是你手機和電腦裡現在就有的東西。把它們寫下來，每個寫一句：它幫你解決了什麼問題。這份清單就是你最早的內容點子。"),
        ("h2", "第 4 步 · 加入 2–3 個適合的計畫"),
        ("p", "搜尋「產品名稱 affiliate program」。有些馬上通過，有些會先看你的頻道。從少開始：兩三個你能自然聊到的計畫，勝過二十個你從來不提的。"),
        ("p", "聯盟<b>計畫</b>是廠商自己經營的（例如 Systeme.io 就有自己的計畫）；聯盟<b>網路</b>則是把很多品牌放在同一個後台，推薦的品牌變多之後很方便。<a href=\"/zh/guides/how-to-choose-affiliate-programs/\">怎麼挑聯盟計畫</a>這篇有一份檢查清單。"),
        ("h2", "第 5 步 · 發有幫助的內容，只有部分放連結"),
        ("p", "大家會點的，是已經幫過他的人給的連結。一個適合大部分新手的節奏："),
        ("ol", [
            "<b>兩篇幫忙的內容：</b>回答一個問題或解決一個麻煩，不放連結。",
            "<b>一篇推薦：</b>你用哪個工具解決這個麻煩，附上連結和清楚的揭露。",
        ]),
        ("copy", "提示詞：把工具清單變成貼文點子", "我幫助〔哪種讀者〕解決〔什麼問題〕。\n這些是我在用的工具，以及各自幫我解決的問題：\n〔工具 1〕：〔問題〕\n〔工具 2〕：〔問題〕\n\n給我 10 個貼文點子。每個包含：15 字以內的開頭、它解決的那一個問題、要不要推薦工具（10 個裡最多 3 個）。不要誇大，不要提收入。"),
        ("warn", "一定要說這是聯盟連結，放在連結旁邊、用跟貼文一樣的語言。「透過這個連結購買，我會獲得佣金，你不用多付任何費用」是很好的預設寫法。"),
        ("h2", "第 6 步 · 90 天後檢查什麼有效"),
        ("p", "聯盟成果會延遲出現。前 90 天看的是行動和訊號，不是收入："),
        ("check", [
            "12 週裡，每週至少發 3 篇。",
            "我知道收藏、留言或點擊最多的是哪 3 篇。",
            "我在每個聯盟後台都看得到點擊（就算還沒成交）。",
            "我寫下這幾篇的共同點：同一種讀者？同一個問題？",
            "下個月的點子都圍繞這個共同點來寫。",
        ]),
        ("h2", "大部分新手放棄的原因"),
        ("ul", [
            "<b>主題太多。</b>讀者不知道你是做什麼的。",
            "<b>每篇都放連結。</b>看起來像廣告，觸及也會掉。",
            "<b>第二個月就放棄。</b>有幫助的內容會累積，前幾個月是最慢的。",
        ]),
        ("next", "how-to-choose-affiliate-programs"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
# 2. How to choose affiliate programmes (affiliate)
guide("how-to-choose-affiliate-programs", None, 8, "2026-12-06", kind="affiliate", mission="start",
en={
    "title": "How to choose affiliate programmes (and which kinds are worth joining first)",
    "desc": "Commission isn't everything. A checklist for comparing programmes, the difference between one-time and recurring pay, and the categories that suit beginners.",
    "blocks": [
        ("p", "Lists of \"the best affiliate programmes\" usually rank by commission rate. That's the least useful number on its own. A 60% commission on something your readers don't need earns nothing; a smaller one on a tool they already want can keep paying for years."),
        ("h2", "The 7 questions to ask before you join"),
        ("table", ["Question", "Why it matters"], [
            ["Would I recommend it without a commission?", "If not, your readers will feel it. Trust is the asset."],
            ["Does it fit my readers' problem?", "Relevance beats rate. One fitting tool outsells five random ones."],
            ["One-time or recurring commission?", "Recurring pays every month the customer stays; one-time pays once."],
            ["How long is the cookie / tracking window?", "Hours vs months: it decides whether you get credit when someone buys later."],
            ["Is there a free plan or trial?", "\"Try it free\" is far easier to recommend than \"pay first\"."],
            ["What's the payout threshold and method?", "Some pay from small amounts; some need a minimum and a specific payment account."],
            ["What are the promotion rules?", "Many ban bidding on their brand name in ads, coupon sites, or certain claims."],
        ]),
        ("h2", "One-time vs recurring: why software is popular"),
        ("p", "With one-time commissions (common for physical products, travel bookings, hosting), you're paid once per sale. With recurring commissions (common for software), you're paid a share of every payment while the customer stays subscribed."),
        ("tip", "<b>Simple maths, not a promise:</b> a $17/month plan with a 60% recurring commission is about $10 a month per customer who stays. The same sale with a one-time $20 bounty pays $20 once. Over a year, the recurring one is worth more, if the customer stays."),
        ("h2", "Programme types that suit beginners"),
        ("table", ["Type", "Examples", "Good for"], [
            ["All-in-one business software", "Systeme.io (funnels, email, courses)", "Topics about starting an online business; often recurring"],
            ["Social media and content tools", "Metricool, Canva, CapCut", "Creators, small shops, social media managers"],
            ["Creative services marketplaces", "Fiverr (via Fiverr Affiliates)", "Almost any business topic: logos, editing, websites"],
            ["Creator assets", "Epidemic Sound (music for videos)", "Video creators and editors"],
            ["Big retail marketplaces", "Amazon Associates", "Product reviews; low rates and short tracking windows"],
        ]),
        ("p", "Example from one of the programmes above: <a href=\"https://systeme.io/affiliate-program\" target=\"_blank\" rel=\"noopener\">Systeme.io's affiliate page</a> (December 2026) says its programme is free to join with no application, pays 60% recurring for as long as the customer stays subscribed, and tags referrals to you for life. Rates and rules change, so always read the current terms before you write about them."),
        ("h2", "Programmes vs networks"),
        ("ul", [
            "<b>In-house programmes</b> are run by the brand (you sign up on their site). Often the best rates and direct support.",
            "<b>Affiliate networks</b> host many brands in one dashboard with one payout. Handy once you promote several brands, and some brands only work through a network.",
        ]),
        ("h2", "Red flags"),
        ("ul", [
            "You must buy something expensive before you can promote it.",
            "The programme mainly pays you to recruit other affiliates rather than to sell a real product.",
            "Commission terms are vague or missing.",
            "The product has many complaints about refunds or cancellations: those complaints will land on you.",
        ]),
        ("h2", "Your shortlist"),
        ("check", [
            "I listed 5 products my readers already use or ask about.",
            "I checked each one for an affiliate programme and its current terms.",
            "I noted commission type, tracking window and free trial for each.",
            "I picked the 2–3 that fit best, not the 2–3 that pay most.",
        ]),
        ("next", "affiliate-marketing-step-by-step"),
    ],
},
zh={
    "title": "怎麼挑聯盟計畫（還有哪些類型適合先加入）",
    "desc": "佣金不是全部。比較計畫的檢查清單、一次性和月月分潤的差別，以及適合新手的類別。",
    "blocks": [
        ("p", "「最好的聯盟計畫」排行榜通常是照佣金比例排。單看這個數字其實最沒用：讀者用不到的東西，佣金 60% 也賺不到錢；讀者本來就想要的工具，佣金低一點也可能一直分好幾年。"),
        ("h2", "加入之前問自己 7 個問題"),
        ("table", ["問題", "為什麼重要"], [
            ["沒有佣金我也會推薦嗎？", "不會的話，讀者感覺得出來。信任才是資產。"],
            ["它解決得了我讀者的問題嗎？", "相關性比佣金重要。一個對的工具，勝過五個不相干的。"],
            ["一次性還是月月分潤？", "月月分潤是客人續訂一個月就分一個月；一次性只分一次。"],
            ["追蹤期（cookie）多久？", "幾小時還是幾個月，決定了對方晚點才買時，佣金算不算你的。"],
            ["有免費方案或試用嗎？", "「先免費試」比「先付錢」好推薦太多了。"],
            ["多少錢才能提領？怎麼付款？", "有些小額就付，有些要達到門檻、還要特定的收款帳戶。"],
            ["推廣規則是什麼？", "很多計畫禁止用品牌名稱下廣告、上優惠碼網站，或某些說法。"],
        ]),
        ("h2", "一次性 vs 月月分潤：為什麼大家愛推軟體"),
        ("p", "一次性佣金（實體商品、旅遊訂房、主機常見）是每成交一筆付一次。月月分潤（軟體常見）是客人每付一次月費，你就分一份，只要他一直訂閱。"),
        ("tip", "<b>單純算數，不是保證：</b>月費 17 美元的方案、60% 月月分潤，一個持續訂閱的客人大約每月 10 美元。同一筆如果是一次性 20 美元獎金，就只拿一次 20 美元。一年下來，月月分潤比較多，前提是客人一直留著。"),
        ("h2", "適合新手的計畫類型"),
        ("table", ["類型", "例子", "適合"], [
            ["一站式經營軟體", "Systeme.io（銷售漏斗、email、線上課程）", "「開始做線上生意」相關主題，通常是月月分潤"],
            ["社群和內容工具", "Metricool、Canva、CapCut", "創作者、小店家、小編"],
            ["創意服務平台", "Fiverr（透過 Fiverr Affiliates）", "幾乎所有生意主題：Logo、剪片、網站"],
            ["創作素材", "Epidemic Sound（影片音樂）", "影片創作者和剪輯師"],
            ["大型購物平台", "Amazon Associates", "產品評測；佣金低、追蹤期短"],
        ]),
        ("p", "以上面其中一個為例：<a href=\"https://systeme.io/affiliate-program\" target=\"_blank\" rel=\"noopener\">Systeme.io 聯盟計畫頁</a>（2026 年 12 月）寫著，免費加入、不用審核，只要客人持續訂閱就分 60%，而且你推薦的人會永久標記在你名下。佣金和規則會變，寫之前一定要看最新條款。"),
        ("h2", "自營計畫 vs 聯盟網路"),
        ("ul", [
            "<b>自營計畫</b>是品牌自己經營的（在他們網站上註冊），佣金通常最好，也能直接找他們幫忙。",
            "<b>聯盟網路</b>把很多品牌放在同一個後台、一起付款。推薦的品牌變多之後很方便，而且有些品牌只透過網路合作。",
        ]),
        ("h2", "危險訊號"),
        ("ul", [
            "你要先買很貴的東西，才能推廣它。",
            "主要是付你錢去「拉人當推廣者」，而不是賣真的產品。",
            "佣金條款寫得很模糊，或根本找不到。",
            "產品有很多退款、取消的抱怨：這些抱怨最後都會算到你頭上。",
        ]),
        ("h2", "你的候選名單"),
        ("check", [
            "我列出 5 個讀者已經在用、或常問的產品。",
            "我查了每一個有沒有聯盟計畫，以及最新條款。",
            "我記下每個的佣金類型、追蹤期、有沒有免費試用。",
            "我挑出最適合的 2–3 個，而不是佣金最高的 2–3 個。",
        ]),
        ("next", "affiliate-marketing-step-by-step"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
# 3. Realistic ways to earn online from home (affiliate)
guide("realistic-ways-to-earn-online", None, 9, "2026-12-06", kind="affiliate", mission="start",
en={
    "title": "Realistic ways to earn online from home: what each one really takes",
    "desc": "Freelancing, digital products, courses, affiliate marketing, tutoring and more, compared honestly: how fast money comes in, what you need, and the catch.",
    "blocks": [
        ("p", "\"Make money from home\" articles love big numbers. We won't give you any, because the honest answer is: it depends on your skills, your time and how long you keep going. What we can do is show what each path actually involves, so you pick one that fits your life."),
        ("h2", "Two kinds of online income"),
        ("ul", [
            "<b>Trading time for money:</b> freelancing, tutoring, virtual assistance. Money can come in within weeks, but it stops when you stop.",
            "<b>Building assets:</b> digital products, courses, affiliate content, a channel. Slow to start, but one piece of work can keep earning.",
        ]),
        ("tip", "A common, sensible route: start with a time-for-money option to earn and learn what people need, then build assets around the questions you keep getting."),
        ("h2", "The options, compared"),
        ("table", ["Path", "First income · you need", "The catch"], [
            ["Path", "First income · You need", "The catch"],
            ["Freelancing (design, editing, writing)", "Weeks · A skill and 3–5 samples", "Competitive; you set your own prices and find clients"],
            ["Online tutoring / coaching", "Weeks · Knowledge, a camera, patience", "Income capped by your hours"],
            ["Virtual assistant", "Weeks · Organisation, reliability", "Lower rates at first"],
            ["Digital products (templates, e-books)", "Months · One problem you can solve well", "Needs an audience to sell to"],
            ["Online courses", "Months · Expertise + time to record", "Marketing takes longer than making"],
            ["Affiliate marketing", "Months · A topic and helpful content", "Slow start; depends on trust"],
            ["YouTube / social media creator", "Months to years · Consistency, on-camera comfort", "Very uneven; platforms change rules"],
            ["Selling things you no longer use", "Days · Stuff and photos", "Not repeatable"],
        ]),
        ("h2", "Freelancing: the fastest start"),
        ("p", "If you can design, edit video, write, translate or manage social media, marketplaces like Fiverr let you list a service and get found without your own audience. Start with a narrow offer (\"Reels editing for cafés\" beats \"video editing\"), a small portfolio, and a fair starter price you raise as reviews come in."),
        ("h2", "Digital products and courses: earn while you sleep, eventually"),
        ("p", "A template, a short e-book or a mini-course solves one problem once and sells many times. The hard part isn't making it, it's having people who want it. Build a small email list first, ask what they're stuck on, then make that. Tools like Payhip (we use it) or an all-in-one platform like Systeme.io handle checkout and delivery."),
        ("p", "Ready to make one? See <a href=\"/en/guides/create-an-online-course/\">how to create an online course people finish</a>."),
        ("h2", "Affiliate marketing: recommend what you use"),
        ("p", "You earn a commission when someone buys through your link. It suits people who enjoy explaining tools and are happy to build slowly. Start with <a href=\"/en/guides/affiliate-marketing-step-by-step/\">our 6-step plan</a>."),
        ("h2", "How to choose (answer honestly)"),
        ("check", [
            "I need money in the next 1–2 months → start with freelancing, tutoring or VA work.",
            "I have 5+ hours a week for at least 6 months → add one asset (content, product or course).",
            "I'm comfortable on camera → video-led paths. If not → writing, design, templates.",
            "I have a skill people already ask me for → that's my first offer.",
        ]),
        ("h2", "Scams and traps to avoid"),
        ("ul", [
            "Anyone who shows income screenshots to sell you a course on making income.",
            "\"Done-for-you\" stores or systems that cost a lot up front and promise passive income.",
            "Jobs that ask you to pay a fee to start, or to receive and forward money or parcels.",
            "Schemes where you earn mainly by recruiting people rather than selling a real product.",
        ]),
        ("warn", "Check your local rules on side income and tax before you start earning. Most places expect you to declare it, even small amounts."),
        ("next", "affiliate-marketing-step-by-step"),
    ],
},
zh={
    "title": "在家賺線上收入的實際選擇：每一種真正要付出什麼",
    "desc": "接案、數位商品、線上課程、聯盟行銷、線上家教等等，誠實比較：多快有收入、需要什麼，還有代價是什麼。",
    "blocks": [
        ("p", "「在家賺錢」的文章很愛放大數字。我們不放，因為誠實的答案是：要看你的技能、時間，還有你撐多久。我們能做的，是讓你看清楚每條路實際上要做什麼，挑一條適合你生活的。"),
        ("h2", "兩種線上收入"),
        ("ul", [
            "<b>用時間換錢：</b>接案、家教、虛擬助理。幾週內就可能有收入，但你停下來，收入也停。",
            "<b>累積資產：</b>數位商品、線上課程、聯盟內容、經營頻道。起步慢，但做一次可以一直賺。",
        ]),
        ("tip", "一條常見又合理的路：先用「時間換錢」賺錢、同時了解大家需要什麼，再把你一直被問的問題做成資產。"),
        ("h2", "選項比較"),
        ("table", ["方式", "第一筆收入・需要", "代價"], [
            ["方式", "第一筆收入・需要", "代價"],
            ["接案（設計、剪片、寫作）", "幾週・一項技能和 3–5 個作品", "競爭多，要自己定價、自己找客戶"],
            ["線上家教／教練", "幾週・專業、鏡頭、耐心", "收入被你的時數限制"],
            ["虛擬助理", "幾週・有條理、可靠", "一開始費率較低"],
            ["數位商品（模板、電子書）", "幾個月・一個你很會解決的問題", "要有人可以賣"],
            ["線上課程", "幾個月・專業＋錄製時間", "行銷比製作還花時間"],
            ["聯盟行銷", "幾個月・一個主題和有幫助的內容", "起步慢，靠信任"],
            ["YouTube／社群創作者", "幾個月到幾年・穩定更新、敢上鏡", "非常不穩定，平台規則會變"],
            ["賣掉用不到的東西", "幾天・東西和照片", "沒辦法一直做"],
        ]),
        ("h2", "接案：起步最快"),
        ("p", "如果你會設計、剪片、寫作、翻譯或管社群，像 Fiverr 這樣的平台可以讓你上架服務，不用自己有粉絲也能被找到。從很具體的服務開始（「幫咖啡廳剪 Reels」勝過「剪影片」）、準備一個小作品集，用合理的起步價，評價多了再調漲。"),
        ("h2", "數位商品和課程：最後可以「睡覺也在賺」"),
        ("p", "一份模板、一本短電子書或一堂迷你課，解決一個問題一次，可以賣很多次。難的不是做出來，而是有人想要。先建立一份小小的 email 名單，問他們卡在哪裡，再做那個。Payhip（我們在用）或 Systeme.io 這類一站式平台，可以處理收款和交付。"),
        ("p", "準備動手了？看<a href=\"/zh/guides/create-an-online-course/\">怎麼做一堂大家會上完的線上課程</a>。"),
        ("h2", "聯盟行銷：推薦你在用的東西"),
        ("p", "有人透過你的連結購買，你就拿佣金。適合喜歡解釋工具、願意慢慢累積的人。從<a href=\"/zh/guides/affiliate-marketing-step-by-step/\">我們的 6 步驟計畫</a>開始。"),
        ("h2", "怎麼選（誠實回答）"),
        ("check", [
            "我 1–2 個月內就需要收入 → 先從接案、家教或虛擬助理開始。",
            "我每週有 5 小時以上、至少半年 → 再加一項資產（內容、商品或課程）。",
            "我敢上鏡 → 走影片路線；不敢 → 寫作、設計、模板。",
            "我有別人常來問我的技能 → 那就是我的第一個服務。",
        ]),
        ("h2", "要避開的詐騙和陷阱"),
        ("ul", [
            "拿收入截圖來賣你「教你賺錢」課程的人。",
            "要先付一大筆錢、保證被動收入的「代營運」商店或系統。",
            "要你先付費才能開始，或要你代收代轉錢、包裹的工作。",
            "主要靠拉人頭賺錢、而不是賣真正產品的方案。",
        ]),
        ("warn", "開始有收入之前，先確認你所在地區對副業收入和報稅的規定。大部分地方就算金額很小，也要申報。"),
        ("next", "affiliate-marketing-step-by-step"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
# 4. Email marketing basics (email)
guide("email-marketing-basics", None, 7, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "Email marketing basics: why it still works in 2026, and how to start small",
    "desc": "What email marketing is, the 5 kinds of emails worth sending, what you need to start, and the rules that keep you out of the spam folder.",
    "blocks": [
        ("p", "Social platforms decide who sees your posts. Email doesn't: when someone joins your list, your message lands in their inbox whether an algorithm likes it or not. That's why creators and small businesses who've been around a while almost all keep an email list."),
        ("h2", "Email vs social media"),
        ("table", ["", "Social media", "Email list"], [
            ["Who owns the audience", "The platform", "You (you can export it)"],
            ["Who sees your message", "A share of followers, decided by the algorithm", "Everyone who subscribed (minus spam filters)"],
            ["Best for", "Being discovered", "Building trust and selling"],
            ["Risk", "Account bans, reach drops, rule changes", "Low, if you follow email rules"],
        ]),
        ("h2", "The 5 kinds of emails worth sending"),
        ("ol", [
            "<b>Welcome emails:</b> sent automatically when someone joins. Your most-opened emails; use them to say who you are and deliver what you promised.",
            "<b>Newsletters:</b> regular helpful content (weekly or every two weeks).",
            "<b>Promotional emails:</b> a launch, an offer, a recommendation with your affiliate link.",
            "<b>Automated sequences:</b> a series that runs by itself, like a 5-day mini-course.",
            "<b>Transactional emails:</b> receipts, download links, password resets. Usually sent by your shop or platform.",
        ]),
        ("h2", "What you need to start"),
        ("ul", [
            "<b>An email tool</b> (also called an email service provider). Don't send bulk mail from your personal Gmail: you'll hit sending limits and spam filters.",
            "<b>A sign-up form or page</b>, linked from your bio and posts.",
            "<b>A reason to join</b>, like a free checklist, template or mini-course (a \"lead magnet\").",
            "<b>A welcome email</b> that delivers it.",
        ]),
        ("table", ["Tool type", "Examples", "Good if you…"], [
            ["Creator newsletter tools", "Kit", "mainly send a newsletter and sell a few products"],
            ["All-in-one platforms", "Systeme.io", "also want sales pages, a course and checkout in one place"],
            ["Free starter options", "The free plans of most tools", "are just testing with a small list"],
        ]),
        ("p", "For example, Systeme.io's free plan (checked December 2026) includes up to 2,000 contacts with unlimited emails, plus a sign-up page builder. More in " + TOOL_EN + "."),
        ("h2", "The rules (don't skip these)"),
        ("ul", [
            "<b>Only email people who signed up.</b> Never buy lists or add business cards without permission.",
            "<b>Every marketing email needs an unsubscribe link</b> and your business contact details. Most tools add these automatically.",
            "<b>Say what they'll get</b> on the sign-up form, and send that, not something else.",
        ]),
        ("warn", "Laws differ by country (for example GDPR in Europe, CAN-SPAM in the US, and anti-spam laws in many Asian countries), and they apply based on where your subscribers are. The safe habit everywhere: clear consent, clear sender, easy unsubscribe."),
        ("h2", "Your first month"),
        ("check", [
            "Pick an email tool and create a free account.",
            "Make one simple freebie your readers would want.",
            "Build a sign-up page and put the link in your bio.",
            "Write a welcome email that delivers the freebie and says what's coming next.",
            "Send one helpful email a week to whoever has joined, even if it's 5 people.",
        ]),
        ("next", "build-an-email-list"),
    ],
},
zh={
    "title": "Email 行銷入門：為什麼 2026 年還有用，以及怎麼從小開始",
    "desc": "Email 行銷是什麼、值得寄的 5 種信、開始需要什麼，還有不被丟進垃圾信件匣的規則。",
    "blocks": [
        ("p", "社群平台決定誰看得到你的貼文；email 不是。有人訂閱之後，你的信就會進到他的收件匣，演算法喜不喜歡都一樣。所以經營比較久的創作者和小生意，幾乎都有自己的 email 名單。"),
        ("h2", "Email vs 社群"),
        ("table", ["", "社群平台", "Email 名單"], [
            ["讀者是誰的", "平台的", "你的（可以匯出）"],
            ["誰看得到", "一部分粉絲，演算法決定", "所有訂閱的人（扣掉垃圾信過濾）"],
            ["最適合", "被發現", "建立信任、銷售"],
            ["風險", "帳號被停、觸及下降、規則改變", "低，只要遵守 email 規範"],
        ]),
        ("h2", "值得寄的 5 種信"),
        ("ol", [
            "<b>歡迎信：</b>有人訂閱就自動寄出。開信率最高的信，用來介紹你是誰、送上你承諾的東西。",
            "<b>電子報：</b>固定寄出的有用內容（每週或每兩週）。",
            "<b>推廣信：</b>新品上市、優惠，或附上聯盟連結的推薦。",
            "<b>自動化序列：</b>自己跑的一系列信，例如 5 天迷你課程。",
            "<b>交易通知信：</b>收據、下載連結、重設密碼。通常由你的商店或平台寄出。",
        ]),
        ("h2", "開始需要什麼"),
        ("ul", [
            "<b>一個 email 工具</b>（也叫 email 服務商）。不要用個人 Gmail 大量寄信，會碰到寄送上限和垃圾信過濾。",
            "<b>一個訂閱表單或頁面</b>，放在個人簡介和貼文裡。",
            "<b>一個訂閱的理由</b>，例如免費檢查清單、模板或迷你課（也叫「名單磁鐵」）。",
            "<b>一封歡迎信</b>，把它送出去。",
        ]),
        ("table", ["工具類型", "例子", "適合你如果…"], [
            ["創作者電子報工具", "Kit", "主要寄電子報、賣少量商品"],
            ["一站式平台", "Systeme.io", "也想要銷售頁、課程、結帳都在同一個地方"],
            ["免費起步", "大部分工具的免費方案", "只是想先用小名單試試看"],
        ]),
        ("p", "舉例：Systeme.io 的免費方案（2026 年 12 月查詢）可以有 2,000 個聯絡人、寄信不限次數，還有訂閱頁製作工具。詳情看" + TOOL_ZH + "。"),
        ("h2", "規則（不要跳過）"),
        ("ul", [
            "<b>只寄給自己訂閱的人。</b>不要買名單，也不要沒經過同意就把名片加進去。",
            "<b>每封行銷信都要有取消訂閱連結</b>和你的聯絡資訊。大部分工具會自動加上。",
            "<b>在訂閱表單寫清楚會收到什麼</b>，然後就寄那個，不要寄別的。",
        ]),
        ("warn", "各國法規不同（例如歐洲的 GDPR、美國的 CAN-SPAM，亞洲很多國家也有反垃圾郵件法），而且是看訂閱者在哪裡。到哪裡都安全的習慣：清楚的同意、清楚的寄件人、容易取消訂閱。"),
        ("h2", "第一個月"),
        ("check", [
            "選一個 email 工具，建立免費帳號。",
            "做一份讀者會想要的簡單免費資源。",
            "做一個訂閱頁，把連結放進個人簡介。",
            "寫一封歡迎信：送上免費資源，並告訴他接下來會收到什麼。",
            "每週寄一封有用的信給已經訂閱的人，就算只有 5 個人。",
        ]),
        ("next", "build-an-email-list"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
# 5. Build an email list from zero (email)
guide("build-an-email-list", None, 8, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "How to build an email list from zero (without a website or ad budget)",
    "desc": "A freebie people actually want, a one-screen sign-up page, and 8 places to share it. Plus how to keep the list healthy as it grows.",
    "blocks": [
        ("p", "Nobody joins a \"newsletter\". People join to get something specific: a checklist that saves them an hour, a template, a 5-day challenge. Get that one thing right and the rest of list building is just putting the link in front of the right people."),
        ("h2", "Step 1 · Make a freebie that solves one small problem"),
        ("p", "The best freebies (lead magnets) are quick to use and point toward what you'll recommend or sell later."),
        ("table", ["Freebie", "Example", "Why it works"], [
            ["Checklist", "\"Before you post: a 10-point Reels checklist\"", "Used in minutes, useful every time"],
            ["Template", "\"30-day content calendar (Google Sheets)\"", "Saves real work"],
            ["Prompt pack", "\"12 AI prompts for café owners\"", "Instant result, very 2026"],
            ["Mini-course by email", "\"5 days to your first sales page\"", "Builds a habit of opening your emails"],
            ["Swipe file", "\"20 subject lines that get opened\"", "Concrete, easy to say yes to"],
        ]),
        ("copy", "Prompt: brainstorm freebie ideas", "I help [type of reader] with [problem]. Later I want to recommend/sell [product or service].\nGive me 10 freebie ideas that:\n- solve one small, specific problem in under 15 minutes\n- naturally lead to [product or service]\n- can be made in one afternoon\nFor each: a title, the format (checklist, template, prompts, mini-course) and one line on why someone would want it now."),
        ("h2", "Step 2 · Build a one-screen sign-up page"),
        ("p", "A sign-up page (also called a squeeze or opt-in page) has one job. Keep it to:"),
        ("ol", [
            "<b>A headline</b> that names the result: \"Plan a month of posts in one afternoon.\"",
            "<b>2–3 bullets</b> on what's inside.",
            "<b>One form:</b> first name and email. Every extra field lowers sign-ups.",
            "<b>One button</b> that repeats the result: \"Send me the calendar.\"",
            "<b>A line on what happens next</b> and that they can unsubscribe anytime.",
        ]),
        ("p", "You don't need a website for this. Most email tools and all-in-one platforms (like Systeme.io, whose free plan includes sign-up pages) host the page for you. Our guide to <a href=\"/en/guides/landing-page-with-ai/\">building a landing page with AI</a> walks through the copy."),
        ("h2", "Step 3 · Put the link where people already are"),
        ("ol", [
            "Your bio on every platform.",
            "A pinned post explaining the freebie.",
            "One post a week that solves part of the problem and offers the rest via the freebie.",
            "The end of your videos: \"The full checklist is in my bio.\"",
            "Your email signature.",
            "Replies: when someone asks a question your freebie answers, share it (where the platform allows).",
            "Guest content and collaborations with creators who serve the same readers.",
            "Your website or link-in-bio page, if you have one.",
        ]),
        ("tip", "Use double opt-in (subscribers confirm by clicking a link) if you want a cleaner list and fewer spam complaints. It lowers numbers a bit but raises quality."),
        ("h2", "Step 4 · Keep the list healthy"),
        ("ul", [
            "<b>Send regularly.</b> A list that hears nothing for three months forgets who you are and marks you as spam.",
            "<b>Tag people by interest</b> (what they downloaded), so you can send relevant emails later.",
            "<b>Clean it every few months:</b> remove addresses that bounce and people who haven't opened in a long time. Smaller and engaged beats big and silent.",
        ]),
        ("h2", "Checklist"),
        ("check", [
            "I chose one freebie that solves one small problem.",
            "I built a sign-up page with one form and one button.",
            "I wrote the welcome email that delivers it.",
            "The link is in my bio and a pinned post.",
            "I've scheduled one freebie post a week for the next month.",
        ]),
        ("next", "welcome-email-sequence-with-ai"),
    ],
},
zh={
    "title": "從零開始建立 email 名單（不用網站、不用廣告預算）",
    "desc": "一份大家真的想要的免費資源、一頁式訂閱頁，還有 8 個分享的地方。另外，名單變大之後怎麼保持健康。",
    "blocks": [
        ("p", "沒有人會為了「電子報」訂閱。大家訂閱，是為了一個具體的東西：一份幫他省一小時的檢查清單、一個模板、一個 5 天挑戰。把這一樣做好，剩下的就只是把連結放到對的人面前。"),
        ("h2", "第 1 步 · 做一份解決一個小問題的免費資源"),
        ("p", "最好的免費資源（名單磁鐵）是很快就能用，而且跟你之後要推薦或賣的東西有關。"),
        ("table", ["免費資源", "例子", "為什麼有效"], [
            ["檢查清單", "「發文前必看：Reels 10 點檢查清單」", "幾分鐘就能用，每次都用得到"],
            ["模板", "「30 天內容行事曆（Google Sheets）」", "省下真的工作"],
            ["提示詞包", "「咖啡廳老闆的 12 個 AI 提示詞」", "馬上有結果，很 2026"],
            ["Email 迷你課", "「5 天做出你的第一個銷售頁」", "讓人養成開你信的習慣"],
            ["範例集", "「20 個會被打開的信件標題」", "具體，很容易說好"],
        ]),
        ("copy", "提示詞：發想免費資源", "我幫助〔哪種讀者〕解決〔什麼問題〕。之後我想推薦／販售〔產品或服務〕。\n給我 10 個免費資源點子，條件是：\n- 15 分鐘內解決一個很小、很具體的問題\n- 自然地帶到〔產品或服務〕\n- 一個下午做得完\n每個寫：標題、形式（檢查清單、模板、提示詞、迷你課），以及一句話說明為什麼現在就會想要。"),
        ("h2", "第 2 步 · 做一個一頁式訂閱頁"),
        ("p", "訂閱頁（也叫名單收集頁、opt-in 頁）只有一個任務。只放這些："),
        ("ol", [
            "<b>一個標題</b>，直接說出結果：「一個下午排好一整個月的貼文。」",
            "<b>2–3 點</b>說明裡面有什麼。",
            "<b>一個表單：</b>名字和 email。每多一個欄位，訂閱的人就會變少。",
            "<b>一個按鈕</b>，再說一次結果：「寄行事曆給我」。",
            "<b>一句話說明接下來會發生什麼</b>，以及隨時可以取消訂閱。",
        ]),
        ("p", "這個不需要網站。大部分 email 工具和一站式平台都能幫你架這個頁面（例如 Systeme.io，免費方案就有訂閱頁）。文案可以看<a href=\"/zh/guides/landing-page-with-ai/\">用 AI 做登陸頁</a>。"),
        ("h2", "第 3 步 · 把連結放在大家已經在的地方"),
        ("ol", [
            "每個平台的個人簡介。",
            "一篇置頂貼文，介紹這份免費資源。",
            "每週一篇貼文：解決問題的一部分，剩下的用免費資源補完。",
            "影片結尾：「完整清單在我的簡介。」",
            "你的 email 簽名檔。",
            "留言回覆：有人問的問題剛好是免費資源能回答的，就分享給他（平台允許的話）。",
            "跟服務同一群讀者的創作者合作、客座內容。",
            "你的網站或 link-in-bio 頁面（如果有的話）。",
        ]),
        ("tip", "想要名單更乾淨、垃圾信檢舉更少，就用雙重確認（訂閱者要點信裡的連結確認）。人數會少一點，但品質比較好。"),
        ("h2", "第 4 步 · 保持名單健康"),
        ("ul", [
            "<b>固定寄信。</b>三個月沒收到你的信，對方會忘記你是誰，然後把你標成垃圾信。",
            "<b>依興趣幫訂閱者貼標籤</b>（他下載了什麼），之後才能寄相關的信。",
            "<b>每幾個月清一次：</b>移除退信的地址，和很久沒開信的人。小而有互動，勝過大而安靜。",
        ]),
        ("h2", "檢查清單"),
        ("check", [
            "我選好一份解決一個小問題的免費資源。",
            "我做好只有一個表單、一個按鈕的訂閱頁。",
            "我寫好送出免費資源的歡迎信。",
            "連結放進了個人簡介和置頂貼文。",
            "接下來一個月，每週排好一篇介紹免費資源的貼文。",
        ]),
        ("next", "welcome-email-sequence-with-ai"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
# 6. Welcome email sequence with AI (email)
PROMPT_WELCOME_EN = """You are helping me write a 5-email welcome sequence.

About me: [who you are, in 2 sentences]
My readers: [who they are and their main problem]
They joined to get: [the freebie]
Later I'd like to recommend: [product, service or affiliate tool] (only in email 4, softly)
My tone: [e.g. friendly, direct, no hype]

Write 5 short emails (under 200 words each):
1. Day 0 - deliver the freebie, say who I am, one thing to do now
2. Day 1 - a quick win related to the freebie
3. Day 3 - a common mistake and how to avoid it
4. Day 5 - how I solve this problem, mentioning [product] with a clear disclosure if it's an affiliate link
5. Day 7 - ask them to reply with what they're stuck on

For each: 3 subject line options, preview text, the email. No income claims, no fake urgency."""

PROMPT_WELCOME_ZH = """請幫我寫一組 5 封的歡迎信序列。

關於我：〔你是誰，2 句話〕
我的讀者：〔他們是誰、主要的問題〕
他們訂閱是為了：〔免費資源〕
之後我想推薦：〔產品、服務或聯盟工具〕（只在第 4 封輕輕帶到）
語氣：〔例如：親切、直接、不誇大〕

寫 5 封短信（每封 200 字以內）：
1. 第 0 天：送上免費資源、介紹我是誰、現在可以做的一件事
2. 第 1 天：跟免費資源有關的一個小成果
3. 第 3 天：一個常見錯誤和怎麼避免
4. 第 5 天：我怎麼解決這個問題，提到〔產品〕；如果是聯盟連結要清楚揭露
5. 第 7 天：請他回信說說卡在哪裡

每封附上：3 個標題選項、預覽文字、內文。不要提收入，不要假的急迫感。"""

guide("welcome-email-sequence-with-ai", None, 8, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "Write a 5-email welcome sequence with AI (and set it to send itself)",
    "desc": "The welcome emails new subscribers actually open: what each one should do, a copy-paste prompt for Claude or ChatGPT, how to make it sound like you, and how to automate it.",
    "blocks": [
        ("p", "Your welcome emails are the most-opened emails you'll ever send: people just asked to hear from you. A short automatic sequence turns that attention into trust, and it's the perfect job for AI, as long as you edit the result."),
        ("h2", "The sequence at a glance"),
        ("table", ["Email", "When", "Its one job"], [
            ["1 · Welcome", "Right away", "Deliver the freebie and say who you are"],
            ["2 · Quick win", "Day 1", "Help them get a small result"],
            ["3 · Common mistake", "Day 3", "Show you understand their problem"],
            ["4 · Your solution", "Day 5", "Share how you solve it (product or recommendation)"],
            ["5 · Conversation", "Day 7", "Ask what they're stuck on; replies help deliverability too"],
        ]),
        ("h2", "Step 1 · Generate the drafts"),
        ("p", "Paste this into Claude or ChatGPT and fill in the brackets. The more specific you are about your readers, the less editing you'll do."),
        ("copy", "Prompt: 5-email welcome sequence", PROMPT_WELCOME_EN),
        ("h2", "Step 2 · Edit so it sounds like you"),
        ("ul", [
            "<b>Read it out loud.</b> Rewrite any sentence you wouldn't say to a friend.",
            "<b>Cut the AI tells:</b> \"In today's fast-paced world\", \"unlock\", \"elevate\", three-adjective lists.",
            "<b>Add one real detail per email:</b> something from your work, a question a customer asked you, a tool you actually use.",
            "<b>Check every fact and link</b>, especially prices and offers.",
            "<b>Keep the disclosure</b> next to any affiliate link.",
        ]),
        ("tip", "Ask the AI: \"Point out every sentence that sounds generic or salesy, and suggest a plainer version.\" It's better at spotting this than you'd expect."),
        ("h2", "Step 3 · Automate it in your email tool"),
        ("p", "Every email tool calls it something different (automation, sequence, campaign, workflow), but the setup is the same:"),
        ("ol", [
            "Create a sequence and paste in the 5 emails.",
            "Set the delays: 0, 1, 3, 5, 7 days.",
            "Set the trigger: \"when someone submits [your sign-up form]\".",
            "Send yourself a test of each email and check links on your phone.",
            "Sign up with a second email address to see the real experience.",
        ]),
        ("p", "Newer tools can be connected to AI assistants through <b>MCP</b> (a standard way for AI apps to use other software). Systeme.io, for example, says it now plugs into Claude, ChatGPT and other AI tools via MCP, so the assistant can create the campaign, set the delays and link your opt-in form from a prompt. Still check everything inside the tool before it goes live."),
        ("h2", "Mistakes to avoid"),
        ("ul", [
            "<b>Selling in email 1.</b> Deliver what you promised first.",
            "<b>Writing essays.</b> Short emails get read; one idea per email.",
            "<b>No reason to reply.</b> Replies tell inbox providers people want your mail.",
            "<b>Forgetting it exists.</b> Re-read the sequence every few months; links and offers go stale.",
        ]),
        ("check", [
            "I generated drafts with the prompt and edited each one out loud.",
            "Each email has one job and one link at most.",
            "The automation is triggered by my sign-up form, with 0/1/3/5/7-day delays.",
            "I tested the whole sequence as a new subscriber.",
        ]),
        ("next", "build-an-email-list"),
    ],
},
zh={
    "title": "用 AI 寫 5 封歡迎信序列（再設定成自動寄出）",
    "desc": "新訂閱者真的會打開的歡迎信：每一封要做什麼、可以直接複製給 Claude 或 ChatGPT 的提示詞、怎麼改得像你自己寫的，以及怎麼自動化。",
    "blocks": [
        ("p", "歡迎信是你開信率最高的信：對方才剛說想收到你的消息。一組短短的自動序列，能把這份注意力變成信任。這很適合交給 AI，前提是你要自己修改。"),
        ("h2", "序列一覽"),
        ("table", ["信件", "什麼時候", "唯一任務"], [
            ["1 · 歡迎", "馬上", "送上免費資源，介紹你是誰"],
            ["2 · 小成果", "第 1 天", "幫他得到一個小結果"],
            ["3 · 常見錯誤", "第 3 天", "讓他知道你懂他的問題"],
            ["4 · 你的解法", "第 5 天", "分享你怎麼解決（產品或推薦）"],
            ["5 · 對話", "第 7 天", "問他卡在哪裡；有人回信也能幫助送達率"],
        ]),
        ("h2", "第 1 步 · 產生草稿"),
        ("p", "把這段貼到 Claude 或 ChatGPT，填好括號。你對讀者描述得越具體，要改的就越少。"),
        ("copy", "提示詞：5 封歡迎信序列", PROMPT_WELCOME_ZH),
        ("h2", "第 2 步 · 改得像你自己"),
        ("ul", [
            "<b>唸出來。</b>你不會對朋友這樣說的句子，就改掉。",
            "<b>刪掉 AI 味：</b>「在這個快速變化的時代」「解鎖」「賦能」、三個形容詞排在一起。",
            "<b>每封加一個真實細節：</b>你工作上的事、客人問過你的問題、你真的在用的工具。",
            "<b>檢查每個事實和連結</b>，特別是價格和優惠。",
            "<b>聯盟連結旁邊保留揭露句。</b>",
        ]),
        ("tip", "問 AI：「把聽起來空泛或太像推銷的句子都標出來，給我更白話的版本。」它挑這個比你想的還厲害。"),
        ("h2", "第 3 步 · 在 email 工具裡設定自動化"),
        ("p", "每個工具叫法不同（自動化、序列、活動、工作流程），但設定方式都一樣："),
        ("ol", [
            "建立一個序列，貼上 5 封信。",
            "設定間隔：0、1、3、5、7 天。",
            "設定觸發條件：「有人送出〔你的訂閱表單〕時」。",
            "每封都寄測試信給自己，用手機檢查連結。",
            "用另一個 email 訂閱一次，體驗真正的流程。",
        ]),
        ("p", "比較新的工具可以透過 <b>MCP</b>（讓 AI 應用程式使用其他軟體的標準方式）連上 AI 助理。例如 Systeme.io 表示現在可以透過 MCP 連接 Claude、ChatGPT 等 AI 工具，讓助理依照你的提示建立活動、設定間隔、連結訂閱表單。上線前還是要進工具裡全部檢查一次。"),
        ("h2", "要避免的錯誤"),
        ("ul", [
            "<b>第一封就推銷。</b>先把答應的東西送到。",
            "<b>寫成長篇大論。</b>短信才會被讀完，一封一個重點。",
            "<b>沒有回信的理由。</b>有人回信，信箱業者才知道大家想收你的信。",
            "<b>設定完就忘了。</b>每幾個月重讀一次，連結和優惠會過期。",
        ]),
        ("check", [
            "我用提示詞產生草稿，每封都唸出來改過。",
            "每封只有一個任務、最多一個連結。",
            "自動化由我的訂閱表單觸發，間隔是 0／1／3／5／7 天。",
            "我用新訂閱者的身分測試過整個序列。",
        ]),
        ("next", "build-an-email-list"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
# 7. What is a sales funnel (funnels)
guide("what-is-a-sales-funnel", None, 7, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "What is a sales funnel? A plain-English guide for small businesses",
    "desc": "The three stages every buyer goes through, what content and pages belong in each, a simple funnel you can copy, and the numbers that show where people drop off.",
    "blocks": [
        ("p", "A sales funnel is just the path from \"never heard of you\" to \"paying customer\". You already have one, even if you've never drawn it. Drawing it shows you where people get stuck, and that's where small fixes make the biggest difference."),
        ("h2", "The three stages"),
        ("table", ["Stage", "What helps", "Example"], [
            ["Top · Awareness (\"I have a problem.\")", "Helpful posts, short videos, search-friendly guides", "A Reel: \"3 reasons your café's posts get no likes\""],
            ["Middle · Consideration (\"What are my options?\")", "Freebies, email sequences, comparisons, case studies", "A free checklist in exchange for an email"],
            ["Bottom · Decision (\"Is this right for me?\")", "Sales page, demo, testimonials, guarantee, clear price", "A sales page for a $49 content-planning course"],
        ]),
        ("p", "Not everyone moves down. That's normal: a funnel is wide at the top and narrow at the bottom. The goal isn't to push everyone through, it's to help the right people take the next step easily."),
        ("h2", "A simple funnel you can copy"),
        ("ol", [
            "<b>Content</b> (social posts, videos) points to…",
            "<b>A sign-up page</b> offering a freebie, which leads to…",
            "<b>A thank-you page</b> (optionally with a small, low-price offer), then…",
            "<b>A welcome email sequence</b> that helps, then recommends…",
            "<b>A sales page</b> for your product, service or an affiliate tool.",
        ]),
        ("tip", "Each step needs one clear next action. If a page has five buttons, people pick none."),
        ("h2", "Which numbers to watch"),
        ("table", ["Step", "Number", "If it's low, try"], [
            ["Content → sign-up page", "Click rate on your link", "A clearer promise of what the freebie gives"],
            ["Sign-up page → subscriber", "Opt-in rate (visitors who sign up)", "Shorter page, fewer form fields, a sharper headline"],
            ["Emails", "Open and click rates", "Better subject lines; one link per email"],
            ["Sales page → buyer", "Conversion rate", "Answer objections, add proof, make the price and guarantee clear"],
        ]),
        ("p", "Change one thing at a time and give it enough visitors before you judge. Many funnel tools have built-in A/B tests (two versions of a page shown to different visitors)."),
        ("h2", "Do you need a funnel builder?"),
        ("p", "You can build a basic funnel with separate tools: a page builder, an email tool and a checkout. All-in-one platforms put these in one place, which means fewer logins and fewer connections that break."),
        ("p", "Systeme.io is one example: its free plan (checked December 2026) includes 3 funnels, up to 2,000 contacts, unlimited emails and checkout pages, with 0% transaction fees from Systeme.io on all plans (your payment processor still charges its own fees). More in " + TOOL_EN + "."),
        ("cta", "Try Systeme.io free", SIO),
        ("h2", "Draw yours today"),
        ("check", [
            "I wrote down where people first find me (top).",
            "I know what I offer them to stay in touch (middle).",
            "I know what I eventually sell or recommend (bottom).",
            "Each step has one clear next action.",
            "I picked one number to improve this month.",
        ]),
        ("next", "landing-page-with-ai"),
    ],
},
zh={
    "title": "銷售漏斗是什麼？給小生意的白話說明",
    "desc": "每個買家都會經過的三個階段、每個階段該放什麼內容和頁面、一個可以照抄的簡單漏斗，以及看出大家在哪裡流失的數字。",
    "blocks": [
        ("p", "銷售漏斗，就是從「沒聽過你」走到「付錢的客人」的那條路。就算你從沒畫過，你其實已經有一個了。把它畫出來，就看得到大家卡在哪裡，而那裡的小修改效果最大。"),
        ("h2", "三個階段"),
        ("table", ["階段", "什麼有幫助", "例子"], [
            ["上層 · 認識（「我有個麻煩。」）", "有幫助的貼文、短影音、搜得到的教學", "一支 Reels：「咖啡廳貼文沒人按讚的 3 個原因」"],
            ["中層 · 考慮（「有哪些選擇？」）", "免費資源、email 序列、比較、案例", "留 email 換一份免費檢查清單"],
            ["下層 · 決定（「這個適合我嗎？」）", "銷售頁、示範、評價、保證、清楚的價格", "一門 49 美元內容規劃課的銷售頁"],
        ]),
        ("p", "不是每個人都會往下走，這很正常：漏斗本來就是上寬下窄。目標不是把每個人推到底，而是讓對的人很容易走下一步。"),
        ("h2", "一個可以照抄的簡單漏斗"),
        ("ol", [
            "<b>內容</b>（社群貼文、影片）導到…",
            "<b>訂閱頁</b>，提供免費資源，接著…",
            "<b>感謝頁</b>（可以放一個小額優惠），然後…",
            "<b>歡迎信序列</b>先幫忙，再推薦…",
            "<b>銷售頁</b>：你的產品、服務，或一個聯盟工具。",
        ]),
        ("tip", "每一步都只要一個清楚的下一步。一頁放五個按鈕，大家一個都不會按。"),
        ("h2", "要看哪些數字"),
        ("table", ["步驟", "數字", "太低的話，試試"], [
            ["內容 → 訂閱頁", "連結點擊率", "把免費資源能給什麼講得更清楚"],
            ["訂閱頁 → 訂閱者", "訂閱率（訪客中有多少人訂閱）", "頁面更短、欄位更少、標題更具體"],
            ["Email", "開信率、點擊率", "更好的標題；一封信一個連結"],
            ["銷售頁 → 買家", "轉換率", "回答疑慮、加上證明、價格和保證寫清楚"],
        ]),
        ("p", "一次只改一個地方，等有足夠的訪客再判斷。很多漏斗工具內建 A/B 測試（把兩個版本的頁面給不同訪客看）。"),
        ("h2", "需要漏斗工具嗎？"),
        ("p", "基本的漏斗可以用分開的工具做：頁面工具、email 工具、結帳。一站式平台把這些放在一起，要登入的地方少、會斷掉的串接也少。"),
        ("p", "Systeme.io 是其中一個例子：免費方案（2026 年 12 月查詢）包含 3 個漏斗、2,000 個聯絡人、寄信不限次數和結帳頁，而且所有方案 Systeme.io 都不抽交易手續費（金流本身的手續費還是要付）。詳情看" + TOOL_ZH + "。"),
        ("cta", "免費試用 Systeme.io", SIO),
        ("h2", "今天就畫出你的漏斗"),
        ("check", [
            "我寫下大家第一次在哪裡看到我（上層）。",
            "我知道我用什麼讓他們留下聯絡方式（中層）。",
            "我知道最後要賣或推薦什麼（下層）。",
            "每一步都只有一個清楚的下一步。",
            "我選了這個月要改善的一個數字。",
        ]),
        ("next", "landing-page-with-ai"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
# 8. Build a landing page with AI (funnels)
PROMPT_LP_EN = """Act as a conversion copywriter. Help me write a landing page.

Offer: [what they get, e.g. free checklist / $49 course / free trial]
For: [who it's for, in one line]
Their problem in their own words: [paste 3-5 real comments, reviews or DMs]
The result they want: [one sentence]
Proof I can honestly use: [numbers, testimonials, credentials - or "none yet"]
The one action I want: [e.g. enter email / buy / book a call]

First, list 3 objections this reader probably has.
Then write:
1. 10 headline options (under 12 words, result-focused, no hype)
2. A subheadline
3. 3-5 benefit bullets (outcome first, feature second)
4. A short section answering the objections
5. A call-to-action button label and the line under it
Use plain words. Don't invent testimonials, numbers or deadlines."""

PROMPT_LP_ZH = """請你當轉換文案寫手，幫我寫一個登陸頁。

提供的東西：〔對方得到什麼，例如：免費檢查清單／49 美元課程／免費試用〕
給誰：〔一句話說是給誰的〕
他們用自己的話說的問題：〔貼上 3–5 則真實留言、評論或私訊〕
他們想要的結果：〔一句話〕
我可以誠實使用的證明：〔數字、評價、資歷，沒有就寫「還沒有」〕
我要對方做的唯一一件事：〔例如：填 email／購買／預約通話〕

先列出這位讀者可能有的 3 個疑慮。
接著寫：
1. 10 個標題選項（12 字以內、講結果、不誇大）
2. 副標題
3. 3–5 個好處重點（先寫結果，再寫功能）
4. 一小段回答那些疑慮
5. 按鈕文字，和按鈕下方的一句話
用白話。不要編造評價、數字或截止日期。"""

guide("landing-page-with-ai", None, 8, "2026-12-06", kind="funnels", mission="site",
en={
    "title": "Build a landing page with AI: copy, layout and launch (no WordPress needed)",
    "desc": "Landing page vs sales page vs sign-up page, the 6 parts every page needs, a prompt that writes copy from your customers' own words, and how to publish it today.",
    "blocks": [
        ("p", "AI can write a landing page in seconds. Most of those pages sound the same, because the AI was given nothing specific. The fix is simple: feed it your customers' words and your real offer, then let it do the drafting while you do the judging."),
        ("h2", "Which page do you need?"),
        ("table", ["Page", "Goal", "Length"], [
            ["Sign-up (squeeze / opt-in) page", "Get an email address for a freebie", "One screen"],
            ["Landing page", "One action from one campaign: book, register, start a trial", "Short to medium"],
            ["Sales page", "Sell a product, usually a paid one", "Longer: more questions to answer"],
        ]),
        ("p", "Rule of thumb: the more someone pays or commits, the more the page has to explain."),
        ("h2", "The 6 parts every page needs"),
        ("ol", [
            "<b>Headline:</b> the result, in the reader's words.",
            "<b>Subheadline:</b> who it's for and how it works, in one sentence.",
            "<b>Benefits:</b> 3–5 bullets, outcome first.",
            "<b>Proof:</b> testimonials, numbers, screenshots, or your own credentials. Real only.",
            "<b>Objections answered:</b> price, time, \"will it work for me?\".",
            "<b>One call to action</b>, repeated down the page.",
        ]),
        ("h2", "Step 1 · Collect your customers' words"),
        ("p", "Copy 3–5 real comments, reviews, DMs or questions from people you want to reach. Their phrasing becomes your headline far better than anything invented."),
        ("h2", "Step 2 · Let AI draft, with this prompt"),
        ("copy", "Prompt: landing page copy", PROMPT_LP_EN),
        ("tip", "Rather not write it yourself? Landing-page copywriters on Fiverr can work from your customer quotes; ask for samples of pages they've written."),
        ("tip", "Ask for 10 headlines, not 1. Then pick the clearest, not the cleverest. Read it to someone in your audience: if they can't repeat what you offer, try again."),
        ("h2", "Step 3 · Lay it out (mobile first)"),
        ("ul", [
            "Headline, subheadline and button visible without scrolling on a phone.",
            "Short paragraphs, generous spacing, one column.",
            "A real photo or a simple screenshot of what they get beats stock images of handshakes.",
            "Remove the site menu on campaign pages so the only path is your button.",
        ]),
        ("h2", "Step 4 · Publish without WordPress"),
        ("p", "You don't need to set up hosting and plugins. Options that publish in an afternoon:"),
        ("ul", [
            "<b>All-in-one platforms</b> like Systeme.io: page templates, forms, email and checkout together. The free plan (checked December 2026) includes pages on 3 funnels and 1 custom domain. Systeme.io also says it connects to AI assistants like Claude and ChatGPT through MCP, so you can ask the assistant to build the page from your copy.",
            "<b>Your email tool's page builder:</b> fine for sign-up pages.",
            "<b>Build it with an AI coding tool</b> like Claude Code if you're comfortable with a little tech: you describe the page, it writes the code, you host it on a free static host.",
        ]),
        ("cta", "Build a free page on Systeme.io", SIO),
        ("h2", "Before you share the link"),
        ("check", [
            "The headline says the result in plain words.",
            "There is one action, and the button repeats the result.",
            "Every testimonial, number and deadline is real.",
            "I checked the page on my phone and tested the form or checkout.",
            "Affiliate links on the page have a disclosure next to them.",
        ]),
        ("next", "what-is-a-sales-funnel"),
    ],
},
zh={
    "title": "用 AI 做登陸頁：文案、版面到上線（不用 WordPress）",
    "desc": "登陸頁、銷售頁、訂閱頁差在哪、每個頁面都要有的 6 個部分、用客人原話寫文案的提示詞，以及怎麼今天就上線。",
    "blocks": [
        ("p", "AI 幾秒就能寫好一個登陸頁，但大部分聽起來都一樣，因為你什麼具體的東西都沒給它。解法很簡單：把客人說過的話和你真正的方案給它，讓它寫草稿，你負責判斷。"),
        ("h2", "你需要哪一種頁面？"),
        ("table", ["頁面", "目的", "長度"], [
            ["訂閱頁（名單收集頁）", "用免費資源換一個 email", "一個畫面"],
            ["登陸頁", "一個活動、一個動作：預約、報名、開始試用", "短到中等"],
            ["銷售頁", "賣產品，通常是付費的", "比較長：要回答的問題比較多"],
        ]),
        ("p", "原則：對方要付的錢或承諾越多，頁面要解釋的就越多。"),
        ("h2", "每個頁面都要有的 6 個部分"),
        ("ol", [
            "<b>標題：</b>結果，用讀者的話講。",
            "<b>副標題：</b>給誰、怎麼運作，一句話。",
            "<b>好處：</b>3–5 點，先講結果。",
            "<b>證明：</b>評價、數字、截圖或你的資歷。只能用真的。",
            "<b>回答疑慮：</b>價格、時間、「對我有用嗎？」。",
            "<b>一個行動按鈕</b>，在頁面裡重複出現。",
        ]),
        ("h2", "第 1 步 · 收集客人說過的話"),
        ("p", "複製 3–5 則你想接觸的人寫的真實留言、評論、私訊或問題。他們的說法拿來當標題，比任何編出來的都好。"),
        ("h2", "第 2 步 · 讓 AI 用這個提示詞寫草稿"),
        ("copy", "提示詞：登陸頁文案", PROMPT_LP_ZH),
        ("tip", "不想自己寫？Fiverr 上的登陸頁文案寫手可以用你收集的客人原話來寫；記得請他給你看寫過的頁面。"),
        ("tip", "要 10 個標題，不要只要 1 個。然後挑最清楚的，不是最聰明的。唸給你的目標讀者聽：如果他說不出你在提供什麼，就再來一次。"),
        ("h2", "第 3 步 · 排版（手機優先）"),
        ("ul", [
            "在手機上不用滑，就看得到標題、副標題和按鈕。",
            "短段落、留白多、單欄。",
            "真實照片或對方會拿到的東西的截圖，勝過握手的圖庫照片。",
            "活動頁拿掉網站選單，讓唯一的路就是你的按鈕。",
        ]),
        ("h2", "第 4 步 · 不用 WordPress 就能上線"),
        ("p", "不用自己架主機、裝外掛。一個下午就能上線的選擇："),
        ("ul", [
            "<b>一站式平台</b>，例如 Systeme.io：頁面模板、表單、email、結帳都在一起。免費方案（2026 年 12 月查詢）可以做 3 個漏斗的頁面、綁 1 個自己的網域。Systeme.io 也表示可以透過 MCP 連接 Claude、ChatGPT 等 AI 助理，讓助理用你的文案幫你做頁面。",
            "<b>Email 工具內建的頁面工具：</b>做訂閱頁夠用。",
            "<b>用 AI 寫程式工具自己做</b>，例如 Claude Code（如果你不怕一點點技術）：你描述頁面，它寫程式，再放到免費的靜態網站空間。",
        ]),
        ("cta", "在 Systeme.io 免費做一個頁面", SIO),
        ("h2", "分享連結之前"),
        ("check", [
            "標題用白話說出結果。",
            "只有一個動作，按鈕再說一次結果。",
            "每個評價、數字、截止日期都是真的。",
            "我用手機看過頁面，也測試過表單或結帳。",
            "頁面上的聯盟連結旁邊都有揭露。",
        ]),
        ("next", "what-is-a-sales-funnel"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
# 9. Create an online course (courses)
PROMPT_OUTLINE_EN = """I want to create a short online course.
Topic: [topic]
For: [who, and their current level]
The one result they'll have at the end: [specific outcome]
Common questions people ask me about this: [paste 5-10]

Create an outline with 4-6 modules, 2-4 lessons each. Every lesson should:
- be 5-10 minutes
- end with one small action the student does
Mark which lessons need a screen recording, a talking-head video, or just a worksheet.
Cut anything that doesn't move them toward the result."""

PROMPT_OUTLINE_ZH = """我想做一門短的線上課程。
主題：〔主題〕
給誰：〔誰，以及他們現在的程度〕
上完會得到的那一個結果：〔具體成果〕
大家常問我的相關問題：〔貼上 5–10 個〕

請做一份課綱：4–6 個單元，每個單元 2–4 堂課。每堂課要：
- 5–10 分鐘
- 最後有一個學員要動手做的小任務
標出哪些課需要螢幕錄影、真人對鏡頭，或只需要一張學習單。
跟這個結果無關的內容都刪掉。"""

guide("create-an-online-course", None, 9, "2026-12-06", kind="courses", mission="site",
en={
    "title": "How to create an online course people actually finish",
    "desc": "Validate the idea before you record, outline with AI, keep lessons short, choose a platform, and launch to a small group first.",
    "blocks": [
        ("p", "The biggest course mistake isn't bad video. It's spending two months recording a course nobody asked for. Flip the order: prove people want it, sell a small version, then build. This guide follows that order."),
        ("h2", "Step 1 · Pick a result, not a topic"),
        ("p", "\"Instagram marketing\" is a topic. \"Plan and schedule a month of posts for your café in one weekend\" is a result. People buy results. A narrow result also makes the course shorter, easier to finish, and easier to describe on a sales page."),
        ("h2", "Step 2 · Validate before you record"),
        ("ul", [
            "<b>Count the questions.</b> Do people already ask you about this? Collect them.",
            "<b>Check the market.</b> Are there courses, books or videos on it? Some competition is good: it proves demand.",
            "<b>Ask your list or followers:</b> \"I'm thinking of making X. Would you want it? What would it need to cover?\"",
            "<b>Pre-sell</b> a founding version at a lower price to a small group. A few buyers tells you more than a hundred likes.",
        ]),
        ("tip", "Don't have a list yet? Start there: <a href=\"/en/guides/build-an-email-list/\">build an email list from zero</a>. Your future students are on it."),
        ("h2", "Step 3 · Outline with AI"),
        ("copy", "Prompt: course outline", PROMPT_OUTLINE_EN),
        ("p", "Then edit hard. Remove anything that's \"nice to know\". A finished short course beats an abandoned long one."),
        ("h2", "Step 4 · Make lessons people finish"),
        ("table", ["Do", "Avoid"], [
            ["5–10 minute lessons", "45-minute lectures"],
            ["One action at the end of each lesson", "Theory with no task"],
            ["Screen recordings for software, talking-head for ideas", "Reading slides out loud"],
            ["Worksheets and templates", "\"Take notes\""],
            ["Good audio (a cheap clip-on mic helps most)", "Expensive cameras with bad sound"],
        ]),
        ("tip", "Use licensed music for intros and promo clips (we use Epidemic Sound) so your videos don't get muted or claimed. And if editing eats your week, a video editor on Fiverr can cut your raw recordings to a template you provide."),
        ("p", "Our <a href=\"/en/guides/wf-5-filming/\">phone filming guide</a> covers gear and delivery; the same basics apply to course videos."),
        ("h2", "Step 5 · Choose where to host it"),
        ("table", ["Option", "Good for", "Trade-off"], [
            ["Course marketplaces", "Getting found by their buyers", "Low prices, the platform owns the customer relationship"],
            ["Simple digital-product shops (e.g. Payhip)", "Selling a mini-course alongside e-books and templates", "Fewer marketing features"],
            ["All-in-one platforms (e.g. Systeme.io)", "Course + sales page + email + checkout together", "Each part is simpler than a specialist tool"],
            ["Dedicated course platforms", "Large catalogues, quizzes, certificates", "Usually higher monthly cost"],
        ]),
        ("p", "For reference, Systeme.io's free plan (checked December 2026) includes 1 course with up to 500 students; paid plans start at $17/month for 5 courses with unlimited students."),
        ("h2", "Step 6 · Price and launch"),
        ("ul", [
            "<b>Price by the result,</b> not the number of videos.",
            "<b>Launch to a small group first</b> (your founding students), collect feedback and testimonials, then improve.",
            "<b>Use email to launch:</b> a few emails over a week that teach, then open the doors, then remind before a real deadline.",
        ]),
        ("warn", "Don't promise income results (\"make $5,000 a month\"). Promise the skill or outcome the course actually teaches."),
        ("check", [
            "I defined one specific result.",
            "At least a few people said they'd buy, or pre-paid.",
            "My outline has 4–6 modules and every lesson ends with an action.",
            "I picked a platform and recorded one test lesson.",
            "I have a date for my founding-student launch.",
        ]),
        ("next", "what-is-a-sales-funnel"),
    ],
},
zh={
    "title": "怎麼做一堂學員真的會上完的線上課程",
    "desc": "錄影之前先驗證點子、用 AI 排課綱、每堂課保持簡短、選擇平台，先開給一小群人。",
    "blocks": [
        ("p", "做課最大的錯，不是影片拍不好，而是花兩個月錄一堂沒人要的課。把順序反過來：先證明有人想要、先賣小版本、再來製作。這篇就照這個順序走。"),
        ("h2", "第 1 步 · 選一個結果，不是一個主題"),
        ("p", "「IG 行銷」是主題；「一個週末排好咖啡廳一整個月的貼文」是結果。大家買的是結果。結果越具體，課就越短、越容易上完，銷售頁也越好寫。"),
        ("h2", "第 2 步 · 錄影之前先驗證"),
        ("ul", [
            "<b>數數看有多少人在問。</b>大家本來就會問你這個嗎？把問題收集起來。",
            "<b>看看市場。</b>有沒有相關的課、書、影片？有一點競爭是好事，代表有需求。",
            "<b>問你的名單或粉絲：</b>「我在考慮做 X，你會想要嗎？需要包含什麼？」",
            "<b>預售</b>創始版，用比較低的價格賣給一小群人。幾個人付錢，比一百個讚更能說明問題。",
        ]),
        ("tip", "還沒有名單？從這裡開始：<a href=\"/zh/guides/build-an-email-list/\">從零開始建立 email 名單</a>。你未來的學員就在裡面。"),
        ("h2", "第 3 步 · 用 AI 排課綱"),
        ("copy", "提示詞：課程大綱", PROMPT_OUTLINE_ZH),
        ("p", "然後大刀刪減。「知道也不錯」的內容都拿掉。一堂上完的短課，勝過一堂被放棄的長課。"),
        ("h2", "第 4 步 · 做出大家會上完的課"),
        ("table", ["要做", "要避免"], [
            ["每堂 5–10 分鐘", "45 分鐘的講課"],
            ["每堂最後有一個任務", "只有理論、沒有作業"],
            ["軟體用螢幕錄影，觀念用真人對鏡頭", "照著投影片唸"],
            ["學習單和模板", "「請自己做筆記」"],
            ["好的收音（一支便宜的領夾麥克風最有感）", "相機很貴、聲音很差"],
        ]),
        ("tip", "開場和宣傳短片用有授權的音樂（我們用 Epidemic Sound），影片才不會被靜音或收到版權聲明。如果剪片占掉你一整週，Fiverr 上的剪輯師可以照你提供的模板剪原始錄影。"),
        ("p", "我們的<a href=\"/zh/guides/wf-5-filming/\">手機拍攝教學</a>講了器材和講法，錄課程影片也是同一套基本功。"),
        ("h2", "第 5 步 · 選擇放在哪裡"),
        ("table", ["選擇", "適合", "代價"], [
            ["課程市集平台", "被平台上的買家找到", "價格低，客人關係在平台手上"],
            ["簡單的數位商品商店（例如 Payhip）", "迷你課和電子書、模板一起賣", "行銷功能比較少"],
            ["一站式平台（例如 Systeme.io）", "課程＋銷售頁＋email＋結帳在一起", "每一塊都比專門工具簡單"],
            ["專門的課程平台", "大量課程、測驗、證書", "月費通常比較高"],
        ]),
        ("p", "參考：Systeme.io 免費方案（2026 年 12 月查詢）可以放 1 門課、最多 500 位學員；付費方案每月 17 美元起，可以放 5 門課、學員不限。"),
        ("h2", "第 6 步 · 定價和上線"),
        ("ul", [
            "<b>依結果定價，</b>不是依影片數量。",
            "<b>先開給一小群人</b>（創始學員），收集回饋和評價，再改進。",
            "<b>用 email 上線：</b>一週幾封信，先教東西、再開放報名、真的截止前再提醒。",
        ]),
        ("warn", "不要承諾收入（「月賺 5,000 美元」）。承諾課程真正教得會的技能或成果。"),
        ("check", [
            "我定義好一個具體的結果。",
            "至少有幾個人說會買，或已經預付。",
            "課綱有 4–6 個單元，每堂課最後都有任務。",
            "我選好平台，錄了一堂測試課。",
            "我定好創始學員上線的日期。",
        ]),
        ("next", "what-is-a-sales-funnel"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
# 10. The lean marketing toolkit (aibiz)
guide("marketing-tools-small-business", None, 8, "2026-12-06", kind="aibiz", mission="autopilot",
en={
    "title": "The lean marketing toolkit for a small business in 2026 (AI included)",
    "desc": "You don't need 40 tools. The 7 jobs your marketing has to do, one or two tool options for each, what AI now handles, and a starter stack that costs little or nothing.",
    "blocks": [
        ("p", "Big \"best marketing tools\" lists make it look like you need dozens of subscriptions. A small business or solo creator needs tools for about seven jobs, and AI assistants now cover parts of several of them. Start with the job, then pick the simplest tool that does it."),
        ("h2", "The 7 jobs, and tools for each"),
        ("table", ["Job", "Tool options", "Free to start?"], [
            ["Job (What it means)", "Tool options", "Free to start?"],
            ["1 · Think and write (Ideas, scripts, captions, emails, page copy)", "Claude, ChatGPT", "Yes"],
            ["2 · Design (Post images, thumbnails, simple video)", "Canva, CapCut", "Yes"],
            ["2b · Music (Copyright-safe music for videos)", "Epidemic Sound", "Free trial"],
            ["3 · Schedule and measure social (Plan posts, publish on time, see what works)", "Metricool, Buffer", "Yes (limits)"],
            ["4 · Email and pages (Sign-up pages, newsletters, sequences, sales pages)", "Systeme.io, Kit", "Yes (limits)"],
            ["5 · Sell (Checkout, digital delivery, courses)", "Payhip, Systeme.io", "Yes (fees or limits)"],
            ["6 · Automate (Connect apps so data moves by itself)", "Make, ManyChat", "Yes (limits)"],
            ["7 · Outsource (Logos, editing, websites you don't want to do)", "Fiverr", "Pay per job"],
        ]),
        ("p", "We use Claude, Canva, CapCut, Epidemic Sound, Metricool, Make, ManyChat and Payhip in our own work. Others in the table are described from their official information; see each tool guide for details and limits."),
        ("h2", "What AI handles now (and what it doesn't)"),
        ("table", ["AI is good at", "You still need to"], [
            ["First drafts of posts, emails and pages", "Add real details and your voice"],
            ["Brainstorming 20 hooks or headlines", "Pick the one your readers would actually click"],
            ["Summarising comments and reviews into themes", "Decide what to change"],
            ["Turning one long piece into many short ones", "Check facts, links and prices"],
            ["Building pages or campaigns via connections like MCP", "Review everything before it goes live"],
        ]),
        ("h2", "A starter stack by stage"),
        ("table", ["Stage", "Stack", "Why"], [
            ["Just starting", "An AI assistant + Canva + one social app", "Learn what your readers respond to before paying for anything"],
            ["Posting regularly", "+ a scheduler (e.g. Metricool)", "Batch a week of posts; check numbers weekly"],
            ["Building a list", "+ an email tool or all-in-one (e.g. Systeme.io free plan)", "Own your audience; welcome sequence on autopilot"],
            ["Selling", "+ checkout (Payhip or your all-in-one)", "Deliver digital products automatically"],
            ["Busy", "+ automation (Make, ManyChat) or outsourcing (Fiverr)", "Buy back time on repeat tasks"],
        ]),
        ("tip", "All-in-one vs best-of-breed: one platform (pages, email, courses, checkout) means fewer logins and connections that break; separate specialist tools are each more powerful. Start all-in-one if you're solo; split later if you outgrow it."),
        ("h2", "Before you add any tool"),
        ("check", [
            "Which of the 7 jobs does it do, and am I doing that job already?",
            "Is there a free plan or trial I can test with real work?",
            "Can I export my data (contacts, posts, files) if I leave?",
            "What does it cost when I grow (check the next plan up)?",
            "Will I actually open it every week?",
        ]),
        ("p", "Not sure where to start? Our <a href=\"/en/tools/\">tool guides</a> explain each one: what it does, who it's for, and the honest limits."),
        ("next", "email-marketing-basics"),
    ],
},
zh={
    "title": "2026 年小生意的精簡行銷工具箱（含 AI）",
    "desc": "你不需要 40 個工具。行銷要做的 7 件事、每件事一兩個工具選擇、AI 現在能處理什麼，以及花很少錢甚至免費的入門組合。",
    "blocks": [
        ("p", "那種「最佳行銷工具」大清單，看起來好像要訂幾十個服務。其實小生意或個人創作者大概只要處理七件事，而且 AI 助理現在已經能包辦其中好幾件的一部分。先看要做什麼事，再挑能做到的最簡單工具。"),
        ("h2", "7 件事，以及各自的工具"),
        ("table", ["要做的事", "工具選擇", "能免費開始？"], [
            ["要做的事（意思是）", "工具選擇", "能免費開始？"],
            ["1 · 思考和寫作（點子、腳本、文案、email、頁面文字）", "Claude、ChatGPT", "可以"],
            ["2 · 設計（貼文圖、封面、簡單影片）", "Canva、CapCut", "可以"],
            ["2b · 音樂（影片用、不怕版權的音樂）", "Epidemic Sound", "免費試用"],
            ["3 · 社群排程和數據（規劃貼文、準時發、看什麼有效）", "Metricool、Buffer", "可以（有限制）"],
            ["4 · Email 和頁面（訂閱頁、電子報、序列、銷售頁）", "Systeme.io、Kit", "可以（有限制）"],
            ["5 · 銷售（結帳、數位交付、課程）", "Payhip、Systeme.io", "可以（手續費或限制）"],
            ["6 · 自動化（串接 App，讓資料自己跑）", "Make、ManyChat", "可以（有限制）"],
            ["7 · 外包（不想自己做的 Logo、剪片、網站）", "Fiverr", "按件付費"],
        ]),
        ("p", "我們自己工作上在用 Claude、Canva、CapCut、Epidemic Sound、Metricool、Make、ManyChat 和 Payhip。表格裡其他工具是根據官方資訊介紹，細節和限制請看各工具的介紹頁。"),
        ("h2", "AI 現在能處理什麼（以及不能）"),
        ("table", ["AI 擅長", "你還是要"], [
            ["貼文、email、頁面的初稿", "加上真實細節和你的語氣"],
            ["一次想 20 個開頭或標題", "挑出讀者真的會點的那一個"],
            ["把留言和評論整理成重點", "決定要改什麼"],
            ["把一篇長內容拆成很多短內容", "檢查事實、連結和價格"],
            ["透過 MCP 這類串接幫你做頁面或活動", "上線前全部檢查一次"],
        ]),
        ("h2", "依階段的入門組合"),
        ("table", ["階段", "組合", "為什麼"], [
            ["剛開始", "AI 助理＋Canva＋一個社群 App", "付費之前，先了解讀者對什麼有反應"],
            ["開始固定發文", "＋排程工具（例如 Metricool）", "一次排好一週；每週看數據"],
            ["開始建立名單", "＋email 工具或一站式平台（例如 Systeme.io 免費方案）", "讀者是你的；歡迎信自動寄"],
            ["開始賣東西", "＋結帳（Payhip 或你的一站式平台）", "數位商品自動交付"],
            ["忙不過來", "＋自動化（Make、ManyChat）或外包（Fiverr）", "把重複工作的時間買回來"],
        ]),
        ("tip", "一站式 vs 各用最好的：一個平台（頁面、email、課程、結帳）要登入的地方少、會斷的串接少；分開的專門工具各自比較強。一個人做的話先用一站式，不夠用再拆開。"),
        ("h2", "加任何工具之前"),
        ("check", [
            "它做的是 7 件事裡的哪一件？我現在有在做這件事嗎？",
            "有免費方案或試用，讓我用真的工作測試嗎？",
            "離開的時候可以匯出資料嗎（聯絡人、貼文、檔案）？",
            "規模變大之後要多少錢（看下一級方案）？",
            "我真的會每週打開它嗎？",
        ]),
        ("p", "不知道從哪裡開始？我們的<a href=\"/zh/tools/\">工具介紹</a>逐一說明：能做什麼、適合誰，還有誠實的限制。"),
        ("next", "email-marketing-basics"),
    ],
})
