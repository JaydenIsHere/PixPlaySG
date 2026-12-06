"""Batch 2b of the Systeme.io-inspired articles (6 Dec 2026): online courses, AI for business, neutral comparisons.

Comparison facts (prices, free plans, fees) come from each tool's official pricing page, read 6 Dec 2026, and are
dated in the text. We haven't tested most of these tools ourselves, and the comparisons say so: they are guides to
choosing, not hands-on reviews. Affiliate tools are mentioned only where they fit. Tables: max 3 short columns.
"""
from guides import guide

SIO = "https://systeme.io/?sa=sa0288205816a00d0b9029fed9bcbc1ea4490eec72"  # owner's affiliate link, verbatim
CHECKED_EN = "Prices from each tool's official pricing page, checked 6 December 2026. Plans change and some prices vary by region, so check before you choose."
CHECKED_ZH = "價格來自各工具官方價格頁，2026 年 12 月 6 日查詢。方案會變，部分價格依地區不同，選之前請再確認。"
NOT_TESTED_EN = "We haven't run our own business on most of these tools. This is a guide to choosing based on official information, not a hands-on review."
NOT_TESTED_ZH = "這些工具大部分我們沒有實際拿來經營自己的生意。這篇是根據官方資訊整理的選擇指南，不是實測評論。"

# ---------------------------------------------------------------------------------------------------------------
guide("choose-an-email-marketing-tool", None, 8, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "How to choose an email marketing tool (Kit, MailerLite, Mailchimp, Systeme.io)",
    "desc": "What actually differs between email tools, the free plans compared, what it costs as your list grows, and which type suits which kind of business.",
    "blocks": [
        ("p", "All email tools send email. What differs is how much the free plan allows, how prices climb as your list grows, and what else comes in the box (pages, courses, checkout). Pick for the next 12 months, not forever: most tools let you export your list and move."),
        ("warn", NOT_TESTED_EN),
        ("h2", "The free plans compared"),
        ("table", ["Tool", "Free plan includes", "Paid from"], [
            ["Kit", "Up to 10,000 subscribers, unlimited forms, landing pages and broadcasts", "$33/mo (billed yearly, 1,000 subscribers)"],
            ["MailerLite", "250 subscribers, 2,500 emails/month, automations, 1 landing page", "$12/mo (500 subscribers, monthly)"],
            ["Mailchimp", "Free for under 250 contacts (core features)", "Shown in local currency on its site"],
            ["Systeme.io", "2,000 contacts, unlimited emails, 3 funnels, 1 course, checkout", "$17/mo (5,000 contacts)"],
        ]),
        ("p", CHECKED_EN),
        ("h2", "What to compare (beyond price)"),
        ("ul", [
            "<b>Automations:</b> can you build a welcome sequence on the plan you'll use? Some free plans don't include sequences.",
            "<b>Pricing as you grow:</b> most tools charge by number of subscribers; some also cap emails per month.",
            "<b>Pages and forms:</b> do you need a separate tool for sign-up pages?",
            "<b>Selling:</b> do you also need checkout, courses or digital downloads?",
            "<b>AI connections:</b> several now connect to AI assistants through MCP (Kit, MailerLite and Systeme.io all mention it), so Claude or ChatGPT can draft or set up campaigns.",
            "<b>Branding:</b> free plans often add the tool's logo to your emails.",
        ]),
        ("h2", "Which type suits you"),
        ("table", ["You are…", "Look at", "Why"], [
            ["A writer or creator focused on a newsletter", "Kit", "Generous free plan; built for creators"],
            ["A small business wanting a low-cost, simple tool", "MailerLite", "Clear pricing, easy editor"],
            ["Someone who also needs pages, a course and checkout", "Systeme.io", "One account instead of 3–4 tools"],
            ["Already using a big shop or CRM", "Its built-in or recommended email tool", "Fewer integrations to manage"],
        ]),
        ("cta", "Try Systeme.io's free plan", SIO),
        ("h2", "Before you commit"),
        ("check", [
            "I built my sign-up form and welcome email on the free plan.",
            "I checked what the plan costs at 2× and 5× my current list.",
            "I confirmed I can export my contacts.",
            "I set up my sending domain (see the deliverability guide).",
        ]),
        ("next", "email-deliverability"),
    ],
},
zh={
    "title": "怎麼選 email 行銷工具（Kit、MailerLite、Mailchimp、Systeme.io）",
    "desc": "Email 工具真正的差別、免費方案比較、名單變大後要花多少，以及哪一類適合哪種生意。",
    "blocks": [
        ("p", "每個 email 工具都能寄信。差別在於免費方案給多少、名單變大後價格怎麼漲，以及還附了什麼（頁面、課程、結帳）。為接下來 12 個月選就好，不用想一輩子：大部分工具都能匯出名單、搬家。"),
        ("warn", NOT_TESTED_ZH),
        ("h2", "免費方案比較"),
        ("table", ["工具", "免費方案包含", "付費起價"], [
            ["Kit", "最多 10,000 位訂閱者，表單、登陸頁、群發信不限", "每月 33 美元（年繳，1,000 位訂閱者）"],
            ["MailerLite", "250 位訂閱者、每月 2,500 封、自動化、1 個登陸頁", "每月 12 美元（500 位訂閱者，月繳）"],
            ["Mailchimp", "250 個聯絡人以下免費（核心功能）", "官網依當地幣別顯示"],
            ["Systeme.io", "2,000 個聯絡人、寄信不限、3 個漏斗、1 門課、結帳", "每月 17 美元（5,000 個聯絡人）"],
        ]),
        ("p", CHECKED_ZH),
        ("h2", "要比較的（價格以外）"),
        ("ul", [
            "<b>自動化：</b>你會用的方案能做歡迎信序列嗎？有些免費方案沒有序列。",
            "<b>成長後的價格：</b>大部分工具依訂閱人數收費，有些還限制每月寄信量。",
            "<b>頁面和表單：</b>訂閱頁需不需要另一個工具？",
            "<b>銷售：</b>你也需要結帳、課程或數位下載嗎？",
            "<b>AI 串接：</b>好幾個工具現在能透過 MCP 連接 AI 助理（Kit、MailerLite、Systeme.io 都有提到），讓 Claude 或 ChatGPT 幫你寫草稿或設定活動。",
            "<b>品牌標示：</b>免費方案常會在信裡加上工具的 Logo。",
        ]),
        ("h2", "哪一類適合你"),
        ("table", ["你是…", "可以看", "為什麼"], [
            ["以電子報為主的寫作者或創作者", "Kit", "免費方案大方；為創作者設計"],
            ["想要便宜、簡單工具的小生意", "MailerLite", "價格清楚、編輯器好上手"],
            ["也需要頁面、課程和結帳的人", "Systeme.io", "一個帳號取代 3–4 個工具"],
            ["已經在用大型商店平台或 CRM", "它內建或推薦的 email 工具", "要管理的串接比較少"],
        ]),
        ("cta", "試用 Systeme.io 免費方案", SIO),
        ("h2", "決定之前"),
        ("check", [
            "我用免費方案做好訂閱表單和歡迎信。",
            "我查過名單變 2 倍、5 倍時的價格。",
            "我確認可以匯出聯絡人。",
            "我設定好寄件網域（看送達率教學）。",
        ]),
        ("next", "email-deliverability"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("funnel-builders-compared", None, 7, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Funnel builders compared: Systeme.io, ClickFunnels, Kajabi, or a DIY stack?",
    "desc": "What each option costs to start, what's included, who it suits, and when a simple combination of separate tools is the better choice.",
    "blocks": [
        ("p", "A funnel builder puts pages, checkout and usually email in one place. The big names differ mostly in price, who they're built for, and how much they include. You may not need one at all."),
        ("warn", NOT_TESTED_EN),
        ("h2", "Starting prices and free options"),
        ("table", ["Option", "Starts at", "Free?"], [
            ["Systeme.io", "Free plan; paid from $17/mo", "Yes, no time limit"],
            ["ClickFunnels", "$97/mo ($81/mo billed yearly)", "Free trial"],
            ["Kajabi", "$143/mo billed yearly", "14-day free trial"],
            ["DIY stack", "Often $0 to start", "Free plans of each tool"],
        ]),
        ("p", CHECKED_EN),
        ("h2", "Who each one suits"),
        ("ul", [
            "<b>Systeme.io:</b> solo business owners and beginners who want funnels, email, a course, a blog and checkout in one account at low cost. Each part is simpler than a specialist tool. Its free plan has 3 funnels and 2,000 contacts.",
            "<b>ClickFunnels:</b> marketers focused on funnels and paid traffic who want lots of funnel templates and are ready for a higher monthly cost. Its entry plan includes 10,000 contacts and 3 courses.",
            "<b>Kajabi:</b> course creators, coaches and membership owners who want a polished all-in-one for courses, community and website; priced for established businesses.",
            "<b>DIY stack:</b> people who already have tools they like, e.g. a page builder + an email tool (Kit or MailerLite) + Payhip for checkout.",
        ]),
        ("h2", "Questions that decide it"),
        ("table", ["Question", "Points to"], [
            ["Is my budget close to $0?", "Systeme.io free plan or a DIY stack"],
            ["Is a course or membership my main product?", "Kajabi, Systeme.io, or a course platform"],
            ["Do I run paid ads to complex funnels?", "ClickFunnels"],
            ["Do I hate managing integrations?", "Any all-in-one"],
        ]),
        ("tip", "Moving later is possible but tedious (pages, emails, customers, payment subscriptions). Start with the cheapest option that covers the next year, and keep your copy and email list in documents you own."),
        ("cta", "Start free on Systeme.io", SIO),
        ("next", "build-your-first-sales-funnel"),
    ],
},
zh={
    "title": "漏斗工具比較：Systeme.io、ClickFunnels、Kajabi，還是自己組合？",
    "desc": "每個選擇的起步價格、包含什麼、適合誰，以及什麼時候用幾個分開的工具組合起來反而更好。",
    "blocks": [
        ("p", "漏斗工具把頁面、結帳，通常還有 email，放在同一個地方。幾個大品牌的差別主要在價格、為誰設計、包含多少東西。你也可能根本不需要。"),
        ("warn", NOT_TESTED_ZH),
        ("h2", "起步價格和免費選項"),
        ("table", ["選擇", "起價", "免費？"], [
            ["Systeme.io", "免費方案；付費每月 17 美元起", "有，沒有期限"],
            ["ClickFunnels", "每月 97 美元（年繳每月 81 美元）", "免費試用"],
            ["Kajabi", "每月 143 美元（年繳）", "14 天免費試用"],
            ["自己組合", "起步常常 0 元", "各工具的免費方案"],
        ]),
        ("p", CHECKED_ZH),
        ("h2", "各自適合誰"),
        ("ul", [
            "<b>Systeme.io：</b>想用低成本把漏斗、email、課程、部落格、結帳放在一個帳號的個人老闆和新手。每一塊都比專門工具簡單。免費方案有 3 個漏斗、2,000 個聯絡人。",
            "<b>ClickFunnels：</b>專注漏斗和付費廣告、想要大量漏斗模板，也準備好較高月費的行銷人。入門方案包含 10,000 個聯絡人和 3 門課。",
            "<b>Kajabi：</b>想要精緻一站式平台（課程、社群、網站）的課程創作者、教練和會員經營者；價格是為已經上軌道的生意設計。",
            "<b>自己組合：</b>已經有喜歡的工具的人，例如頁面工具＋email 工具（Kit 或 MailerLite）＋用 Payhip 結帳。",
        ]),
        ("h2", "幫你決定的問題"),
        ("table", ["問題", "指向"], [
            ["預算接近 0？", "Systeme.io 免費方案或自己組合"],
            ["主要產品是課程或會員？", "Kajabi、Systeme.io 或課程平台"],
            ["有投付費廣告到複雜的漏斗？", "ClickFunnels"],
            ["很討厭管理串接？", "任何一站式平台"],
        ]),
        ("tip", "之後搬家是可以的，但很麻煩（頁面、信件、客人、訂閱扣款）。先選能撐過明年的最便宜選擇，文案和 email 名單也存一份在自己的文件裡。"),
        ("cta", "在 Systeme.io 免費開始", SIO),
        ("next", "build-your-first-sales-funnel"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("how-to-price-an-online-course", None, 7, "2026-12-06", kind="courses", mission="site",
en={
    "title": "How to price an online course (without guessing)",
    "desc": "Price by the result, not the hours of video. Three price levels, how to test them with real buyers, payment plans, and the costs to include in your maths.",
    "blocks": [
        ("p", "Most first-time course creators underprice because they count videos. Buyers don't pay for minutes; they pay for the change: a skill, time saved, a problem gone. Start there."),
        ("h2", "What sets the price"),
        ("ul", [
            "<b>The value of the result:</b> what is solving this worth to your buyer (time, money, stress)?",
            "<b>Who's buying:</b> hobbyists, professionals and businesses pay very differently.",
            "<b>How much support:</b> self-paced videos, plus community, plus live calls or feedback.",
            "<b>What alternatives cost:</b> books, other courses, hiring someone to do it.",
        ]),
        ("h2", "Three common levels"),
        ("table", ["Level", "What it is", "Who it suits"], [
            ["Mini-course / workshop", "One narrow result, 1–2 hours", "First product; cold audiences"],
            ["Signature course", "A complete path to a bigger result", "People who know and trust you"],
            ["Course + support", "Course plus live calls, feedback or community", "Buyers who want accountability"],
        ]),
        ("p", "Higher prices need more trust and more support. A mini-course is a good way to start and to learn what people want next."),
        ("h2", "Test with real buyers"),
        ("ol", [
            "<b>Pre-sell</b> a founding version to your list at an introductory price.",
            "<b>Ask buyers and non-buyers</b> one question each: \"What made you decide?\"",
            "<b>Raise the price</b> as you add testimonials and improvements. Tell founding students they keep their price.",
        ]),
        ("h2", "Payment plans and discounts"),
        ("ul", [
            "Payment plans (e.g. 3 monthly payments) help with higher prices; charge slightly more in total than paying in full.",
            "Discount rarely and for a real reason (launch, founding students). Constant sales teach buyers to wait.",
        ]),
        ("h2", "Costs to include"),
        ("table", ["Cost", "Example"], [
            ["Platform fees", "Monthly plan and/or transaction fees"],
            ["Payment processing", "Your card processor's fee per sale"],
            ["Tax", "Sales tax / VAT / GST rules where your buyers live"],
            ["Refunds", "Set aside a small share"],
            ["Marketing", "Ads, freelancers, tools"],
        ]),
        ("p", "Transaction fees differ a lot: Payhip's free plan takes 5% per sale (2% on $29/month, 0% on $99/month); Systeme.io charges 0% transaction fees on all plans including free; Teachable's $39/month Starter plan has a 7.5% fee (all checked December 2026). Card processing fees apply on top everywhere."),
        ("warn", "Price on the skill or result you teach. Never advertise the course with income promises you can't back up."),
        ("check", [
            "I wrote down the result and what it's worth to my buyer.",
            "I chose a level (mini, signature, or with support).",
            "I set a founding price and a planned full price.",
            "I included platform, payment, tax and refund costs in my maths.",
        ]),
        ("next", "online-course-platforms-compared"),
    ],
},
zh={
    "title": "線上課程怎麼定價（不用靠猜）",
    "desc": "依結果定價，不是依影片時數。三種價位、怎麼用真的買家測試、分期付款，以及要算進去的成本。",
    "blocks": [
        ("p", "大部分第一次做課的人都定太低，因為他們在數影片。買家不是為分鐘付錢，而是為改變付錢：一項技能、省下的時間、消失的麻煩。從這裡開始想。"),
        ("h2", "決定價格的因素"),
        ("ul", [
            "<b>結果的價值：</b>解決這件事，對買家值多少（時間、金錢、壓力）？",
            "<b>誰在買：</b>興趣玩家、專業人士、企業付得起的差很多。",
            "<b>有多少支援：</b>自學影片、加上社群、再加上直播或作業回饋。",
            "<b>替代方案多少錢：</b>書、其他課程、直接請人做。",
        ]),
        ("h2", "三種常見價位"),
        ("table", ["價位", "是什麼", "適合"], [
            ["迷你課／工作坊", "一個很具體的結果，1–2 小時", "第一個產品；還不認識你的人"],
            ["招牌課程", "通往更大結果的完整路徑", "認識也信任你的人"],
            ["課程＋支援", "課程加上直播、回饋或社群", "需要有人督促的買家"],
        ]),
        ("p", "價格越高，需要的信任和支援就越多。迷你課很適合用來起步，也能了解大家接下來想要什麼。"),
        ("h2", "用真的買家測試"),
        ("ol", [
            "<b>預售</b>創始版給你的名單，用優惠的起步價。",
            "<b>問買的人和沒買的人</b>同一個問題：「是什麼讓你這樣決定？」",
            "<b>有了評價和改進後再漲價。</b>告訴創始學員他們的價格不變。",
        ]),
        ("h2", "分期和折扣"),
        ("ul", [
            "分期付款（例如分 3 個月）對高價課程有幫助；總價可以比一次付清稍微高一點。",
            "少打折，而且要有真的理由（上線、創始學員）。一直特價會讓買家學會等。",
        ]),
        ("h2", "要算進去的成本"),
        ("table", ["成本", "例子"], [
            ["平台費用", "月費和／或交易手續費"],
            ["金流手續費", "信用卡金流每筆的費用"],
            ["稅", "買家所在地的營業稅／VAT／GST 規定"],
            ["退款", "預留一小部分"],
            ["行銷", "廣告、外包、工具"],
        ]),
        ("p", "交易手續費差很多：Payhip 免費方案每筆抽 5%（每月 29 美元方案 2%、99 美元方案 0%）；Systeme.io 所有方案包括免費都不抽交易手續費；Teachable 每月 39 美元的 Starter 方案抽 7.5%（皆為 2026 年 12 月查詢）。各平台都還要另外付信用卡金流費用。"),
        ("warn", "依你教的技能或結果定價。不要用無法證明的收入承諾來宣傳課程。"),
        ("check", [
            "我寫下了結果，以及它對買家值多少。",
            "我選好價位（迷你、招牌或含支援）。",
            "我定好創始價和之後的正式價。",
            "我把平台、金流、稅和退款成本都算進去了。",
        ]),
        ("next", "online-course-platforms-compared"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("online-course-platforms-compared", None, 8, "2026-12-06", kind="courses", mission="site",
en={
    "title": "Where to host your online course: platforms compared",
    "desc": "Marketplaces, simple digital shops, all-in-one platforms and dedicated course platforms: starting prices, transaction fees, and who each suits.",
    "blocks": [
        ("p", "The \"best\" course platform depends on what else you need. If you only need to deliver videos and take payment, a simple, cheap option is enough. If you also need email, pages and community, an all-in-one saves you joining tools together."),
        ("warn", NOT_TESTED_EN + " We do use Payhip ourselves."),
        ("h2", "The four types"),
        ("table", ["Type", "Examples", "Trade-off"], [
            ["Course marketplaces", "Udemy, Skillshare", "Built-in buyers, but low prices and you don't own the customer"],
            ["Simple digital shops", "Payhip", "Cheap and easy; fewer course and marketing features"],
            ["All-in-one platforms", "Systeme.io, Kajabi", "Course + pages + email + checkout; each part simpler than a specialist"],
            ["Course platforms", "Teachable, Thinkific, Podia", "Strong course features; usually a monthly fee"],
        ]),
        ("h2", "Starting prices and fees"),
        ("table", ["Platform", "Entry plan", "Transaction fee"], [
            ["Payhip", "Free ($29 and $99 plans too)", "5% free / 2% / 0%"],
            ["Systeme.io", "Free: 1 course, 500 students; $17/mo: 5 courses", "0% on all plans"],
            ["Teachable", "$39/mo ($29 billed yearly)", "7.5% on Starter; 0% on higher plans"],
            ["Podia", "$42/mo billed yearly (Mover)", "5% on Mover; none on higher plans"],
            ["Thinkific", "$82/mo billed yearly (Start)", "See its pricing page"],
            ["Kajabi", "$143/mo billed yearly", "0% revenue share (processing fees apply)"],
        ]),
        ("p", CHECKED_EN + " Card processing fees apply on top on every platform."),
        ("h2", "Pick by your situation"),
        ("ul", [
            "<b>First mini-course, tiny budget:</b> Payhip or Systeme.io's free plan.",
            "<b>Course is part of a funnel with email and upsells:</b> Systeme.io (budget) or Kajabi (premium).",
            "<b>Many courses, quizzes and certificates:</b> Teachable or Thinkific.",
            "<b>Courses plus downloads and a community in one place:</b> Podia or Kajabi.",
            "<b>Want to be found without your own audience:</b> a marketplace, as an extra channel.",
        ]),
        ("tip", "Whatever you choose, keep your original video files and worksheets in your own storage. Then switching platforms is a weekend, not a nightmare."),
        ("cta", "Host your first course free on Systeme.io", SIO),
        ("next", "how-to-price-an-online-course"),
    ],
},
zh={
    "title": "線上課程放哪裡：平台比較",
    "desc": "課程市集、簡單數位商店、一站式平台、專門課程平台：起步價格、交易手續費，以及各自適合誰。",
    "blocks": [
        ("p", "「最好的」課程平台，要看你還需要什麼。如果只要放影片、收錢，簡單便宜的就夠了。如果還要 email、頁面和社群，一站式平台能省下串接工具的麻煩。"),
        ("warn", NOT_TESTED_ZH + "Payhip 是我們自己有在用的。"),
        ("h2", "四種類型"),
        ("table", ["類型", "例子", "代價"], [
            ["課程市集", "Udemy、Skillshare", "平台有買家，但價格低、客人不是你的"],
            ["簡單數位商店", "Payhip", "便宜好上手；課程和行銷功能比較少"],
            ["一站式平台", "Systeme.io、Kajabi", "課程＋頁面＋email＋結帳；每一塊比專門工具簡單"],
            ["課程平台", "Teachable、Thinkific、Podia", "課程功能強；通常要月費"],
        ]),
        ("h2", "起步價格和手續費"),
        ("table", ["平台", "入門方案", "交易手續費"], [
            ["Payhip", "免費（另有 29、99 美元方案）", "免費 5%／2%／0%"],
            ["Systeme.io", "免費：1 門課、500 位學員；每月 17 美元：5 門課", "所有方案 0%"],
            ["Teachable", "每月 39 美元（年繳每月 29 美元）", "Starter 7.5%；更高方案 0%"],
            ["Podia", "每月 42 美元（年繳，Mover）", "Mover 5%；更高方案不抽"],
            ["Thinkific", "每月 82 美元（年繳，Start）", "看官方價格頁"],
            ["Kajabi", "每月 143 美元（年繳）", "不抽營收分成（金流費另計）"],
        ]),
        ("p", CHECKED_ZH + "每個平台都還要另外付信用卡金流費用。"),
        ("h2", "依你的情況選"),
        ("ul", [
            "<b>第一堂迷你課、預算很少：</b>Payhip 或 Systeme.io 免費方案。",
            "<b>課程是漏斗的一部分，要 email 和追加銷售：</b>Systeme.io（省錢）或 Kajabi（高階）。",
            "<b>很多門課、測驗和證書：</b>Teachable 或 Thinkific。",
            "<b>課程、下載和社群放在一起：</b>Podia 或 Kajabi。",
            "<b>沒有自己的粉絲、想被找到：</b>課程市集，當作額外的通路。",
        ]),
        ("tip", "不管選哪個，原始影片檔和學習單都要存在自己的空間。這樣換平台只是一個週末的事，不是一場惡夢。"),
        ("cta", "在 Systeme.io 免費放上你的第一門課", SIO),
        ("next", "how-to-price-an-online-course"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("membership-sites-explained", None, 7, "2026-12-06", kind="courses", mission="site",
en={
    "title": "Membership sites explained: recurring income from a community or content library",
    "desc": "What a membership is, the 4 common models, what members expect each month, how to avoid burnout, and the tools that host them.",
    "blocks": [
        ("p", "A membership charges a monthly or yearly fee for ongoing access: a community, new lessons, templates, live calls. Done well, it gives you steadier income than one-off launches. Done badly, it becomes a content treadmill."),
        ("h2", "4 common models"),
        ("table", ["Model", "Members get", "Example"], [
            ["Community", "A place to ask, share and connect", "Small-business owners' group with monthly Q&A"],
            ["Content library", "New lessons or resources each month", "A monthly template drop for social media managers"],
            ["Coaching club", "Regular group calls and feedback", "Bi-weekly content review calls"],
            ["Course + community", "A course plus ongoing support", "Beginner course with a members' forum"],
        ]),
        ("h2", "What members expect"),
        ("ul", [
            "<b>A clear rhythm:</b> e.g. one new resource a month and one live call.",
            "<b>A quick first win:</b> a \"start here\" path in the first week reduces early cancellations.",
            "<b>Each other:</b> in community memberships, members talking to members is the real value. Prompt it with weekly questions.",
        ]),
        ("h2", "Avoid the treadmill"),
        ("ul", [
            "Promise a rhythm you can keep for a year, not a burst you can keep for a month.",
            "Batch content: record two months of lessons at once.",
            "Reuse: turn live call recordings into library lessons.",
            "Outsource editing or design (freelancers on Fiverr) so you spend your time with members.",
        ]),
        ("h2", "Pricing and churn"),
        ("p", "Offer monthly and yearly (yearly at a discount helps retention). Watch churn, the share of members who cancel each month. When people cancel, ask one question: \"What would have made you stay?\""),
        ("h2", "Where to host it"),
        ("p", "Options range from all-in-one platforms to dedicated community apps. Systeme.io includes communities with unlimited members (1 community on the free plan, 5 on the $17/month plan) plus courses, email and recurring payments; Kajabi and Podia combine courses and community on higher-priced plans (checked December 2026)."),
        ("cta", "Start a free community on Systeme.io", SIO),
        ("check", [
            "I chose one model and a monthly rhythm I can keep for a year.",
            "New members get a \"start here\" path with a first win.",
            "I have two months of content batched before launch.",
            "I'll track monthly cancellations and ask why.",
        ]),
        ("next", "how-to-price-an-online-course"),
    ],
},
zh={
    "title": "會員網站是什麼：用社群或內容庫賺取固定收入",
    "desc": "會員制是什麼、4 種常見模式、會員每月期待什麼、怎麼避免過勞，以及可以用的工具。",
    "blocks": [
        ("p", "會員制是收月費或年費，換取持續的使用權：社群、新課程、模板、直播。做得好，收入比一次性上線穩定；做不好，就變成停不下來的內容跑步機。"),
        ("h2", "4 種常見模式"),
        ("table", ["模式", "會員得到", "例子"], [
            ["社群", "可以發問、分享、交流的地方", "小老闆社團，每月一次問答"],
            ["內容庫", "每月新的課程或資源", "給小編的每月模板"],
            ["教練社團", "固定的團體通話和回饋", "每兩週一次的內容健檢"],
            ["課程＋社群", "一門課加上持續支援", "新手課程加會員討論區"],
        ]),
        ("h2", "會員期待什麼"),
        ("ul", [
            "<b>清楚的節奏：</b>例如每月一個新資源、一次直播。",
            "<b>很快就有小成果：</b>第一週的「從這裡開始」路徑，能減少初期取消。",
            "<b>彼此：</b>社群型會員真正的價值是會員之間的交流。每週丟一個問題來帶動。",
        ]),
        ("h2", "避免變成跑步機"),
        ("ul", [
            "承諾一個你能維持一年的節奏，不是只能撐一個月的爆發。",
            "批次製作：一次錄好兩個月的課。",
            "重複利用：把直播錄影變成內容庫的課程。",
            "把剪輯或設計外包（Fiverr 上的接案者），把時間留給會員。",
        ]),
        ("h2", "定價和流失"),
        ("p", "提供月繳和年繳（年繳打折有助於留住會員）。注意流失率，也就是每月取消的會員比例。有人取消時，問一個問題：「怎樣你會留下來？」"),
        ("h2", "放在哪裡"),
        ("p", "從一站式平台到專門的社群 App 都有。Systeme.io 有社群功能、會員人數不限（免費方案 1 個社群、每月 17 美元方案 5 個），加上課程、email 和定期扣款；Kajabi 和 Podia 在價格較高的方案結合了課程和社群（2026 年 12 月查詢）。"),
        ("cta", "在 Systeme.io 免費開一個社群", SIO),
        ("check", [
            "我選好一種模式，和能維持一年的每月節奏。",
            "新會員有「從這裡開始」的路徑和第一個小成果。",
            "上線前已經批次做好兩個月的內容。",
            "我會追蹤每月取消人數並詢問原因。",
        ]),
        ("next", "how-to-price-an-online-course"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("sell-digital-products", None, 8, "2026-12-06", kind="courses", mission="site",
en={
    "title": "Sell digital products: e-books, templates and guides that sell while you sleep",
    "desc": "Pick a product people want, make it in a weekend, design a cover that looks professional, write a product page, and choose where to sell it.",
    "blocks": [
        ("p", "A digital product is made once and delivered automatically: an e-book, a template, a checklist pack, a planner. It's often the easiest first product, because it's quick to make and cheap to test."),
        ("h2", "Product ideas that sell"),
        ("table", ["Type", "Example", "Why people buy"], [
            ["Templates", "Notion content planner, Canva post templates", "Saves hours of setup"],
            ["Short e-books / guides", "\"Start a home bakery: the first 30 days\"", "A clear path from someone who's done it"],
            ["Prompt packs", "\"50 AI prompts for real estate agents\"", "Instant, specific results"],
            ["Checklists and planners", "Wedding planning workbook", "Organises a stressful task"],
        ]),
        ("tip", "The best ideas come from questions you answer repeatedly. If three people asked you the same thing this month, that's a product."),
        ("h2", "Make it in a weekend"),
        ("ol", [
            "<b>Outline</b> with AI: \"Outline a 20-page guide for [reader] to achieve [result]. Only practical steps.\"",
            "<b>Write or build it</b> yourself, adding your real examples. AI can draft; you add the experience.",
            "<b>Design</b> in Canva using a clean template.",
            "<b>Test</b> it with 2–3 people from your audience before selling.",
        ]),
        ("h2", "Make it look professional"),
        ("p", "People judge digital products by their cover and preview images. Use a consistent brand look (our <a href=\"/en/guides/wf-2-brand-look/\">brand look guide</a>), show inside pages in your preview, and if design isn't your strength, hire a cover or template designer on Fiverr for a modest fee. Fiverr Logo Maker is a quick option if you don't have a logo yet."),
        ("h2", "Write the product page"),
        ("ul", [
            "Headline: the result. \"Plan a month of posts in one afternoon.\"",
            "What's inside: pages, templates, format (PDF, Notion, Canva link).",
            "Who it's for, and who it isn't for.",
            "2–4 preview images and any real reviews.",
            "Price, refund policy, and how they receive it.",
        ]),
        ("h2", "Where to sell"),
        ("table", ["Option", "Good for", "Cost (Dec 2026)"], [
            ["Payhip (we use it)", "Simple shop for downloads, courses, memberships", "Free + 5% per sale; paid plans lower the fee"],
            ["Systeme.io", "Product + sign-up pages + email funnel together", "Free plan; 0% transaction fees"],
            ["Marketplaces (e.g. Etsy for printables)", "Getting found by marketplace shoppers", "Listing and sales fees"],
        ]),
        ("p", "Want the product to sell itself over time? Pair it with an email funnel: a free sample as the freebie, then a short sequence. See <a href=\"/en/guides/build-your-first-sales-funnel/\">build your first sales funnel</a>."),
        ("check", [
            "My product solves one specific problem people already ask me about.",
            "2–3 people tested it.",
            "The cover and preview images look consistent and clear.",
            "The product page says what's inside, who it's for, price and refund policy.",
        ]),
        ("next", "how-to-price-an-online-course"),
    ],
},
zh={
    "title": "賣數位商品：睡覺也在賣的電子書、模板和指南",
    "desc": "選一個大家想要的商品、一個週末做完、做出專業感的封面、寫商品頁，以及選擇在哪裡賣。",
    "blocks": [
        ("p", "數位商品是做一次、自動交付：電子書、模板、檢查清單包、規劃本。它常常是最容易的第一個商品，因為做得快、測試成本低。"),
        ("h2", "賣得動的商品點子"),
        ("table", ["類型", "例子", "大家為什麼買"], [
            ["模板", "Notion 內容規劃表、Canva 貼文模板", "省下好幾小時的設定"],
            ["短電子書／指南", "「在家開烘焙坊：前 30 天」", "過來人給的清楚路徑"],
            ["提示詞包", "「房仲用的 50 個 AI 提示詞」", "馬上有具體結果"],
            ["檢查清單和規劃本", "婚禮籌備手冊", "把讓人焦慮的事整理好"],
        ]),
        ("tip", "最好的點子，來自你一直在回答的問題。這個月有三個人問你同一件事，那就是一個商品。"),
        ("h2", "一個週末做完"),
        ("ol", [
            "<b>用 AI 排大綱：</b>「幫〔讀者〕達成〔結果〕，排一份 20 頁指南的大綱，只要實際步驟。」",
            "<b>自己寫或做</b>，加上你的真實例子。AI 可以寫草稿，經驗要由你補上。",
            "<b>用 Canva 設計</b>，挑乾淨的模板。",
            "<b>開賣前</b>給 2–3 位目標讀者試用。",
        ]),
        ("h2", "讓它看起來很專業"),
        ("p", "大家是看封面和預覽圖來判斷數位商品的。用一致的品牌視覺（看我們的<a href=\"/zh/guides/wf-2-brand-look/\">品牌視覺教學</a>），預覽圖放幾頁內頁；設計不是你的強項的話，可以在 Fiverr 用不高的費用請封面或模板設計師。還沒有 Logo 的話，Fiverr Logo Maker 是很快的選擇。"),
        ("h2", "寫商品頁"),
        ("ul", [
            "標題：結果。「一個下午排好一個月的貼文。」",
            "內容有什麼：頁數、模板、格式（PDF、Notion、Canva 連結）。",
            "適合誰、不適合誰。",
            "2–4 張預覽圖，以及真實的評價。",
            "價格、退款政策、怎麼收到。",
        ]),
        ("h2", "在哪裡賣"),
        ("table", ["選擇", "適合", "費用（2026 年 12 月）"], [
            ["Payhip（我們在用）", "賣下載、課程、會員的簡單商店", "免費＋每筆 5%；付費方案手續費較低"],
            ["Systeme.io", "商品＋訂閱頁＋email 漏斗一起", "有免費方案；不抽交易手續費"],
            ["市集平台（例如 Etsy 賣列印品）", "被平台買家找到", "上架費和成交手續費"],
        ]),
        ("p", "想讓商品慢慢自己賣？搭配 email 漏斗：用免費試閱當名單磁鐵，再接一組短序列。看<a href=\"/zh/guides/build-your-first-sales-funnel/\">做出你的第一個銷售漏斗</a>。"),
        ("check", [
            "我的商品解決一個大家已經在問我的具體問題。",
            "有 2–3 個人試用過。",
            "封面和預覽圖一致又清楚。",
            "商品頁寫了內容、適合誰、價格和退款政策。",
        ]),
        ("next", "how-to-price-an-online-course"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("ai-image-tools-for-marketing", None, 7, "2026-12-06", kind="aibiz", mission="content",
en={
    "title": "AI image tools for marketing: what they're good for, and where to be careful",
    "desc": "Where AI images help (ideas, backgrounds, social graphics) and where they don't (your product, your face, logos), the main tool types, prompting tips, and the rules to follow.",
    "blocks": [
        ("p", "AI image generators can produce a decent illustration in seconds. That's useful for marketing, if you use them for the right jobs. For your product, your team and your results, real photos still win trust."),
        ("h2", "Good jobs for AI images"),
        ("table", ["Use it for", "Avoid it for"], [
            ["Blog and post illustrations", "Showing your actual product (it will be wrong)"],
            ["Backgrounds and textures for designs", "Fake \"customer\" photos or testimonials"],
            ["Mood boards and ad concepts", "Your logo (hard to trademark, often generic)"],
            ["Removing or extending backgrounds in real photos", "Images of real people without consent"],
        ]),
        ("h2", "The main tool types"),
        ("ul", [
            "<b>Inside the AI assistant you already use:</b> ChatGPT can generate and edit images from a conversation, handy for quick visuals.",
            "<b>Inside design tools:</b> Canva and Adobe Express include AI image generation and one-click background removal next to their templates, so the image goes straight into a post.",
            "<b>Dedicated image generators:</b> more control and styles, more learning.",
        ]),
        ("tip", "For most small businesses, AI inside your design tool is enough: generate, drop into a template, add your brand fonts and colours, done."),
        ("h2", "Prompting that works"),
        ("copy", "Prompt template: marketing image", "[Subject], [setting], [style: e.g. flat illustration / soft photo / 3D], [colours: your brand colours], [mood], [composition: e.g. space on the left for text], aspect ratio [1:1 / 4:5 / 9:16]. No text in the image."),
        ("p", "Ask for \"no text\" and add words yourself in your design tool: AI images often garble lettering. Generate several versions and pick one, rather than fixing one forever."),
        ("h2", "Rules to follow"),
        ("ul", [
            "<b>Check each tool's terms</b> for commercial use. Some tools say their models are trained on licensed content; others are less clear.",
            "<b>Don't copy living artists' styles by name</b> or use brand characters you don't own.",
            "<b>Label AI images</b> where it matters to your audience, and follow platform rules on AI content (some platforms require labels for realistic AI media).",
        ]),
        ("h2", "When to hire a human"),
        ("p", "For your logo, brand identity, packaging and anything you'll use for years, a designer is worth it. Fiverr has designers at many price levels (see our <a href=\"/en/guides/how-to-find-a-logo-designer-on-fiverr/\">guide to hiring one</a>), or Fiverr Logo Maker for a quick start. Use AI for the everyday graphics around it."),
        ("check", [
            "I use AI images for illustrations and backgrounds, real photos for my product and team.",
            "I add text in my design tool, not in the AI image.",
            "I checked the tool's terms for commercial use.",
            "My logo and brand identity come from a human designer or a logo tool I own the rights to.",
        ]),
        ("next", "marketing-tools-small-business"),
    ],
},
zh={
    "title": "行銷用的 AI 生圖工具：適合做什麼、哪裡要小心",
    "desc": "AI 圖片適合的地方（點子、背景、社群圖）和不適合的地方（你的產品、你的臉、Logo）、主要工具類型、提示詞技巧，以及要遵守的規則。",
    "blocks": [
        ("p", "AI 生圖工具幾秒就能做出還不錯的插圖。用在對的工作上，對行銷很有幫助。但你的產品、團隊和成果，還是真實照片最能建立信任。"),
        ("h2", "適合交給 AI 的圖"),
        ("table", ["適合", "避免"], [
            ["部落格和貼文插圖", "呈現你真正的產品（一定會不對）"],
            ["設計用的背景和材質", "假的「客人」照片或評價"],
            ["情緒板和廣告概念", "你的 Logo（難註冊商標、常常很普通）"],
            ["真實照片去背或延伸背景", "沒經過同意的真人圖像"],
        ]),
        ("h2", "主要工具類型"),
        ("ul", [
            "<b>你已經在用的 AI 助理裡：</b>ChatGPT 可以在對話中生成和修改圖片，做快速視覺很方便。",
            "<b>設計工具裡：</b>Canva 和 Adobe Express 在模板旁邊就有 AI 生圖和一鍵去背，圖片可以直接放進貼文。",
            "<b>專門的生圖工具：</b>控制和風格更多，要學的也更多。",
        ]),
        ("tip", "大部分小生意用設計工具裡的 AI 就夠了：生成、放進模板、加上品牌字體和顏色，完成。"),
        ("h2", "有效的提示詞"),
        ("copy", "提示詞模板：行銷圖片", "〔主體〕，〔場景〕，〔風格：例如扁平插畫／柔和照片／3D〕，〔顏色：你的品牌色〕，〔氛圍〕，〔構圖：例如左邊留空放文字〕，比例〔1:1／4:5／9:16〕。圖片裡不要有文字。"),
        ("p", "要求「不要文字」，再到設計工具裡自己加字：AI 圖片裡的文字常常會變形，中文更明顯。多生成幾張挑一張，不要一直修同一張。"),
        ("h2", "要遵守的規則"),
        ("ul", [
            "<b>確認每個工具的商用條款。</b>有些工具說模型是用授權內容訓練的，有些就比較不清楚。",
            "<b>不要指名模仿在世藝術家的風格</b>，也不要用不屬於你的品牌角色。",
            "<b>在對讀者重要的地方標示 AI 圖片</b>，並遵守平台對 AI 內容的規定（有些平台要求寫實的 AI 圖像要標示）。",
        ]),
        ("h2", "什麼時候該請人"),
        ("p", "Logo、品牌識別、包裝，以及任何要用好幾年的東西，值得請設計師。Fiverr 上有各種價位的設計師（看我們的<a href=\"/zh/guides/how-to-find-a-logo-designer-on-fiverr/\">怎麼找設計師</a>），想快速開始也可以用 Fiverr Logo Maker。日常的周邊圖片再交給 AI。"),
        ("check", [
            "插圖和背景用 AI，產品和團隊用真實照片。",
            "文字在設計工具裡加，不放在 AI 圖片裡。",
            "我確認過工具的商用條款。",
            "我的 Logo 和品牌識別來自設計師，或我擁有權利的 Logo 工具。",
        ]),
        ("next", "marketing-tools-small-business"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
PROMPT_OUTREACH_EN = """I run [business] and help [type of client] with [result].
Here's what I found about this prospect (from their public website/posts): [paste notes]

Write a short first message (under 90 words) that:
- mentions one specific thing about their business
- offers one useful idea or observation, free
- asks a simple yes/no question about whether they'd like to talk
No flattery, no hype, no pretending we've met. Then give me 2 alternative opening lines."""

PROMPT_OUTREACH_ZH = """我經營〔生意〕，幫〔哪種客戶〕達成〔結果〕。
這是我從對方公開網站／貼文找到的資訊：〔貼上筆記〕

寫一則簡短的第一次訊息（150 字以內）：
- 提到他生意的一個具體細節
- 免費提供一個有用的點子或觀察
- 用一個簡單的是非題問他想不想聊聊
不要奉承、不要誇大、不要假裝我們見過面。再給我 2 個不同的開頭句。"""

guide("find-leads-with-ai", None, 8, "2026-12-06", kind="aibiz", mission="sales",
en={
    "title": "Find leads with AI: an honest playbook for small businesses and freelancers",
    "desc": "Define your ideal client, research prospects faster, write personal (not spammy) first messages, and bring inbound leads to you, while staying within privacy and anti-spam rules.",
    "blocks": [
        ("p", "AI won't find customers for you, but it does cut the research and writing time per prospect from an hour to minutes. Used well, that means more personal outreach, not more spam."),
        ("h2", "Step 1 · Describe your ideal client precisely"),
        ("copy", "Prompt: ideal client profile", "I offer [service/product] at [price range]. My best past clients were: [describe 2-3].\nWrite an ideal client profile: business type, size, location, the problem they have right now, signs they have it (visible online), where they spend time online, and the words they use to describe the problem."),
        ("p", "The \"signs they have it\" are your search filters: a café with no posts in two months, a coach with no website, a shop with great products and bad photos."),
        ("h2", "Step 2 · Find prospects in public places"),
        ("ul", [
            "<b>Google Maps and local listings:</b> businesses by type and area, with websites and reviews.",
            "<b>LinkedIn:</b> people by role and industry (see our <a href=\"/en/guides/metricool-linkedin/\">LinkedIn posting guide</a> to be visible there too).",
            "<b>Communities:</b> groups and forums where your clients ask for help. Answer, don't pitch.",
            "<b>Your own audience:</b> people who comment, reply or download your freebies are your warmest leads.",
        ]),
        ("p", "Paste a prospect's public website text into Claude or ChatGPT and ask: \"Summarise what this business sells, who to, and one marketing gap you notice.\" That's your personalised note in 30 seconds."),
        ("tip", "Short on time? A virtual assistant on Fiverr can build a prospect list (business name, website, public contact page) to your spec. Ask them to use only public business information."),
        ("h2", "Step 3 · Write a first message that's actually personal"),
        ("copy", "Prompt: first outreach message", PROMPT_OUTREACH_EN),
        ("p", "Send a handful a day, by hand, and follow up once a week later. Track replies in a simple sheet."),
        ("warn", "Rules on unsolicited messages differ by country (for example, many countries restrict marketing emails to people who haven't opted in, and data-protection laws limit how you collect and store personal data). Use public business contact routes, keep messages relevant to their business, always offer an easy way to say no, and never buy or scrape personal email lists."),
        ("h2", "Step 4 · Let leads come to you"),
        ("p", "Outreach works best alongside inbound: helpful posts, a freebie and a booking page. A booking calendar lets interested people pick a time without back-and-forth; Systeme.io includes one with its funnels and email (1 event type on the free plan, checked December 2026). See <a href=\"/en/guides/social-media-funnel/\">social media funnels</a>."),
        ("check", [
            "I wrote an ideal client profile with visible \"signs\".",
            "I have a list of 20 prospects from public sources.",
            "Each first message mentions something specific about them.",
            "I track replies and follow up once.",
            "I have a freebie or booking page for inbound leads.",
        ]),
        ("next", "social-media-funnel"),
    ],
},
zh={
    "title": "用 AI 找潛在客戶：給小生意和接案者的誠實作法",
    "desc": "精準描述理想客戶、更快研究潛在客戶、寫出有誠意（不像垃圾訊息）的第一則訊息，並讓客戶主動上門，同時遵守隱私和反垃圾訊息規定。",
    "blocks": [
        ("p", "AI 不會幫你找到客人，但能把研究和撰寫每位潛在客戶的時間，從一小時縮短到幾分鐘。用得好，代表更有誠意的聯繫，而不是更多垃圾訊息。"),
        ("h2", "第 1 步 · 精準描述你的理想客戶"),
        ("copy", "提示詞：理想客戶輪廓", "我提供〔服務／產品〕，價位〔範圍〕。我過去最好的客戶是：〔描述 2–3 位〕。\n寫一份理想客戶輪廓：行業、規模、地點、他現在遇到的問題、這個問題在網路上看得到的跡象、他常出現在網路上的哪裡，以及他描述這個問題時會用的字。"),
        ("p", "「看得到的跡象」就是你的搜尋條件：兩個月沒發文的咖啡廳、沒有網站的教練、商品很好但照片很差的網店。"),
        ("h2", "第 2 步 · 在公開的地方找潛在客戶"),
        ("ul", [
            "<b>Google 地圖和在地商家資訊：</b>依行業和地區找店家，看得到網站和評論。",
            "<b>LinkedIn：</b>依職位和產業找人（也看我們的 <a href=\"/zh/guides/metricool-linkedin/\">LinkedIn 發文教學</a>，讓自己在那裡被看見）。",
            "<b>社群：</b>你的客戶會求助的社團和論壇。去回答，不要去推銷。",
            "<b>你自己的讀者：</b>會留言、回覆、下載免費資源的人，是最熱的潛在客戶。",
        ]),
        ("p", "把潛在客戶公開網站的文字貼給 Claude 或 ChatGPT，問：「摘要這家店賣什麼、賣給誰，以及你注意到的一個行銷缺口。」30 秒就有你的個人化筆記。"),
        ("tip", "沒時間？Fiverr 上的虛擬助理可以照你的條件整理潛在客戶名單（店名、網站、公開聯絡頁）。請他只使用公開的商家資訊。"),
        ("h2", "第 3 步 · 寫一則真的有誠意的第一則訊息"),
        ("copy", "提示詞：第一則聯繫訊息", PROMPT_OUTREACH_ZH),
        ("p", "每天親手寄幾則，一週後追蹤一次。用簡單的試算表記錄回覆。"),
        ("warn", "各國對主動發送訊息的規定不同（例如很多國家限制寄行銷信給沒有訂閱的人，個資法也限制你怎麼收集和保存個人資料）。用公開的商家聯絡管道、訊息要跟對方的生意相關、一定要讓對方容易拒絕，也絕對不要買或抓取個人 email 名單。"),
        ("h2", "第 4 步 · 讓客戶主動上門"),
        ("p", "主動聯繫搭配被動吸引效果最好：有幫助的貼文、免費資源和預約頁。預約行事曆讓有興趣的人自己挑時間，不用來回確認；Systeme.io 的漏斗和 email 就附有預約功能（免費方案 1 種活動，2026 年 12 月查詢）。看<a href=\"/zh/guides/social-media-funnel/\">社群漏斗</a>。"),
        ("check", [
            "我寫好理想客戶輪廓，包含看得到的「跡象」。",
            "我從公開來源整理出 20 位潛在客戶。",
            "每則第一次訊息都提到對方的具體細節。",
            "我記錄回覆，並追蹤一次。",
            "我有給主動上門客戶的免費資源或預約頁。",
        ]),
        ("next", "social-media-funnel"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("ai-for-course-creation", None, 8, "2026-12-06", kind="aibiz", mission="site",
en={
    "title": "AI tools for creating an online course: outline, scripts, voice, video and promotion",
    "desc": "Which parts of course creation AI speeds up, which tools fit each step, and what you should still do yourself so the course feels like you.",
    "blocks": [
        ("p", "AI can't give you expertise, but it removes a lot of the blank-page and production work around it. Here's where it helps at each step of making a course, and what to keep human."),
        ("h2", "AI by course-creation step"),
        ("table", ["Step", "AI helps with", "Tools"], [
            ["Plan", "Outline, lesson order, cutting fluff", "Claude, ChatGPT"],
            ["Write", "Lesson scripts, worksheets, quizzes", "Claude, ChatGPT"],
            ["Slides & visuals", "Templates, images, diagrams", "Canva, Adobe Express"],
            ["Voice", "Narration without recording yourself", "ElevenLabs"],
            ["Video", "Avatar presenters, captions, cutting pauses", "HeyGen, Captions"],
            ["Music", "Licensed background music for intros", "Epidemic Sound"],
            ["Promotion", "Clips from long videos, emails, sales page", "Opus Clip, Claude"],
        ]),
        ("h2", "Plan and write"),
        ("p", "Use the outline prompt in <a href=\"/en/guides/create-an-online-course/\">how to create an online course</a>, then ask the AI to turn each lesson into a 5–10 minute script with one exercise at the end. Rewrite each script in your own words and add real examples: that's what students pay for."),
        ("h2", "Voice and video: you, an AI voice, or an avatar?"),
        ("ul", [
            "<b>You on camera:</b> builds the most trust. Use AI only to cut pauses and add captions (Captions does this).",
            "<b>Your screen + your voice:</b> best for software and step-by-step lessons.",
            "<b>AI voice (ElevenLabs) or avatar (HeyGen):</b> useful for translations, updates or if you can't record, but tell students it's AI, use only voices and faces you have rights to, and check commercial-use terms on your plan.",
        ]),
        ("tip", "Licensed music matters even in paid courses: tracks lifted from the internet can get your promo videos muted and cause problems on video platforms. Epidemic Sound (we use it) covers intros, outros and promo clips."),
        ("h2", "Edit and produce"),
        ("p", "Simple edits are fine in CapCut. If editing eats your week, a video editor on Fiverr can turn your raw recordings into consistent lessons using your template: send one finished example as the reference."),
        ("h2", "Promote"),
        ("ul", [
            "Turn lessons into short clips for social media (Opus Clip finds highlights; check its picks).",
            "Draft your launch emails and sales page with AI (see our <a href=\"/en/guides/sales-page-structure/\">sales page guide</a>).",
            "Host the course, sales page and emails together if you want fewer tools: Systeme.io's free plan includes 1 course with up to 500 students.",
        ]),
        ("cta", "Host your course free on Systeme.io", SIO),
        ("warn", "Fact-check every AI-written lesson. AI states wrong things confidently, and errors in a paid course cost refunds and trust."),
        ("check", [
            "My outline and scripts are AI-drafted but rewritten in my words with my examples.",
            "I chose a video format (me, screen + voice, or AI voice/avatar) and disclosed AI use.",
            "My music is licensed.",
            "Every lesson was fact-checked.",
        ]),
        ("next", "create-an-online-course"),
    ],
},
zh={
    "title": "做線上課程的 AI 工具：大綱、腳本、配音、影片和推廣",
    "desc": "做課的哪些部分 AI 能加速、每一步適合什麼工具，以及哪些還是要自己來，課程才會有你的味道。",
    "blocks": [
        ("p", "AI 給不了你專業，但能拿掉專業以外很多「空白頁」和製作工作。以下是做課每一步 AI 能幫上忙的地方，以及要留給人的部分。"),
        ("h2", "做課各步驟的 AI 幫手"),
        ("table", ["步驟", "AI 能幫", "工具"], [
            ["規劃", "大綱、課程順序、刪掉廢話", "Claude、ChatGPT"],
            ["撰寫", "課程腳本、學習單、測驗", "Claude、ChatGPT"],
            ["投影片和視覺", "模板、圖片、圖表", "Canva、Adobe Express"],
            ["配音", "不用自己錄音的旁白", "ElevenLabs"],
            ["影片", "虛擬講者、字幕、剪掉停頓", "HeyGen、Captions"],
            ["音樂", "開場用的有授權背景音樂", "Epidemic Sound"],
            ["推廣", "長片剪短、email、銷售頁", "Opus Clip、Claude"],
        ]),
        ("h2", "規劃和撰寫"),
        ("p", "用<a href=\"/zh/guides/create-an-online-course/\">怎麼做線上課程</a>裡的大綱提示詞，再請 AI 把每堂課寫成 5–10 分鐘的腳本，最後附一個練習。每份腳本都用自己的話改寫、加上真實例子：這才是學員付錢買的東西。"),
        ("h2", "聲音和影片：你自己、AI 配音，還是虛擬人？"),
        ("ul", [
            "<b>你親自上鏡：</b>最能建立信任。AI 只用來剪掉停頓、加字幕（Captions 做得到）。",
            "<b>螢幕畫面＋你的聲音：</b>最適合軟體教學和一步一步的課。",
            "<b>AI 配音（ElevenLabs）或虛擬人（HeyGen）：</b>適合翻譯、更新內容或沒辦法錄的時候。但要告訴學員這是 AI、只用你有權利的聲音和臉，也要確認方案的商用條款。",
        ]),
        ("tip", "付費課程也要用有授權的音樂：從網路上隨便抓的歌，可能讓你的宣傳影片被靜音，在影片平台上惹麻煩。Epidemic Sound（我們在用）可以用在開場、結尾和宣傳短片。"),
        ("h2", "剪輯和製作"),
        ("p", "簡單的剪輯用 CapCut 就夠了。如果剪片占掉你一整週，Fiverr 上的剪輯師可以照你的模板把原始錄影剪成風格一致的課程：寄一支完成的範例給他參考。"),
        ("h2", "推廣"),
        ("ul", [
            "把課程剪成社群短片（Opus Clip 會找出精華，記得自己檢查）。",
            "用 AI 寫上線 email 和銷售頁草稿（看我們的<a href=\"/zh/guides/sales-page-structure/\">銷售頁教學</a>）。",
            "想少用幾個工具，就把課程、銷售頁和 email 放在一起：Systeme.io 免費方案可以放 1 門課、最多 500 位學員。",
        ]),
        ("cta", "在 Systeme.io 免費放你的課程", SIO),
        ("warn", "每一堂 AI 寫的課都要查證。AI 會很有自信地講錯，付費課程裡的錯誤會讓你付出退款和信任的代價。"),
        ("check", [
            "大綱和腳本是 AI 草稿，但用我的話和例子改寫過。",
            "我選好影片形式（本人、螢幕＋聲音、AI 配音／虛擬人），也說明了 AI 的使用。",
            "我的音樂有授權。",
            "每一堂課都查證過。",
        ]),
        ("next", "create-an-online-course"),
    ],
})
