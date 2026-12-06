"""Batch 3b of the Systeme.io-inspired articles (6 Dec 2026): email playbooks, automation, CRM, offers, comparisons.

Same rules as systeme_guides4.py. Comparison pages describe options from official information and say clearly they
aren't hands-on reviews; we only give prices we checked (Systeme.io, 6 Dec 2026) and point readers to official pages
for the rest. Make and ManyChat are tools we use ourselves. Tables: max 3 short columns.
"""
from guides import guide
from systeme_guides3 import NOT_TESTED_EN, NOT_TESTED_ZH

SIO = "https://systeme.io/?sa=sa0288205816a00d0b9029fed9bcbc1ea4490eec72"  # owner's affiliate link, verbatim
SIO_PLANS_EN = "Systeme.io's plans (official pricing page, checked 6 December 2026): Free (2,000 contacts, 3 funnels, 1 course), Startup $17/month, Webinar $47/month, Unlimited $97/month."
SIO_PLANS_ZH = "Systeme.io 的方案（官方價格頁，2026 年 12 月 6 日查詢）：免費（2,000 個聯絡人、3 個漏斗、1 門課）、Startup 每月 17 美元、Webinar 每月 47 美元、Unlimited 每月 97 美元。"


def g(lang, slug, text):
    return f'<a href="/{lang}/guides/{slug}/">{text}</a>'


# ---------------------------------------------------------------------------------------------------------------
guide("write-a-newsletter-people-read", None, 8, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "How to write a newsletter people look forward to (and when to send it)",
    "desc": "Pick a format you can keep, a simple structure for each issue, how to find your best send day and time, and the habits that keep open rates healthy.",
    "blocks": [
        ("p", "A newsletter is a regular email that's mostly useful, sometimes selling. The ones people actually open have three things in common: a clear promise, a reliable schedule, and a voice that sounds like a person."),
        ("h2", "Pick a format you can keep"),
        ("table", ["Format", "Effort", "Good for"], [
            ["One tip", "Low", "Busy owners, service businesses"],
            ["Curated links + your take", "Medium", "Experts, B2B"],
            ["Short essay or story", "Medium", "Coaches, creators"],
            ["New products + one tip", "Low", "Online shops"],
        ]),
        ("p", "Weekly or every two weeks is a good start. A schedule you can keep for a year beats an ambitious one you drop after a month."),
        ("h2", "A structure for each issue"),
        ("ol", [
            "<b>Subject line</b> that says what's inside (see " + g("en", "email-subject-lines-and-copy", "subject lines") + ").",
            "<b>Opening line</b> that connects: a question, a moment from your week, a result.",
            "<b>The main thing:</b> one tip, lesson or story.",
            "<b>One link or offer</b>, clearly labelled.",
            "<b>Sign-off</b> with your name and an easy question readers can reply to.",
        ]),
        ("h2", "When to send"),
        ("p", "Generic studies point to weekday mornings, but your list is what counts. Look at when your opens happen, then test two send times for a month each. Many email tools can also send at each subscriber's local time, which helps if your readers are in several countries."),
        ("h2", "Habits that keep it healthy"),
        ("ul", [
            "Read it on your phone before sending.",
            "Reply to people who reply; it builds relationships and helps deliverability.",
            "Remove people who haven't opened in months (after a last \"still want these?\" email).",
            "Keep about 80% helpful, 20% selling.",
        ]),
        ("tip", "Use AI to turn your week's notes into a first draft, then rewrite the opening and the ending in your own words. That's where your voice shows most."),
        ("p", "Any email tool can send a newsletter. If you also want sign-up pages and checkout in the same account, Systeme.io's free plan includes unlimited emails for up to 2,000 contacts (checked 6 December 2026)."),
        ("next", "mobile-friendly-email-design"),
    ],
},
zh={
    "title": "怎麼寫出讓人期待的電子報（以及什麼時候寄）",
    "desc": "挑一個寫得下去的形式、每期的簡單結構、怎麼找出你的最佳寄送日和時間，以及讓開信率保持健康的習慣。",
    "blocks": [
        ("p", "電子報就是定期寄出、大部分時候有用、偶爾賣東西的 email。真正有人打開的電子報有三個共同點：清楚的承諾、穩定的時間、聽起來像真人的語氣。"),
        ("h2", "挑一個寫得下去的形式"),
        ("table", ["形式", "工作量", "適合"], [
            ["一個技巧", "低", "忙碌的老闆、服務業"],
            ["精選連結 + 你的看法", "中", "專家、B2B"],
            ["短文或故事", "中", "教練、創作者"],
            ["新品 + 一個技巧", "低", "網路商店"],
        ]),
        ("p", "每週或每兩週一次是不錯的開始。能維持一年的頻率，勝過一個月就放棄的野心計畫。"),
        ("h2", "每一期的結構"),
        ("ol", [
            "<b>主旨</b>直接說裡面有什麼（看" + g("zh", "email-subject-lines-and-copy", "主旨怎麼寫") + "）。",
            "<b>開頭一句</b>拉近距離：一個問題、這週的一個片刻、一個成果。",
            "<b>主要內容：</b>一個技巧、一堂課或一個故事。",
            "<b>一個連結或優惠</b>，清楚標示。",
            "<b>結尾署名</b>，加一個讀者容易回覆的問題。",
        ]),
        ("h2", "什麼時候寄"),
        ("p", "一般研究常說平日早上，但重要的是你自己的名單。看看大家通常什麼時候開信，再拿兩個寄送時間各測一個月。很多 email 工具也能依每位訂閱者的當地時間寄送，讀者分散在不同國家時很有幫助。"),
        ("h2", "讓電子報保持健康的習慣"),
        ("ul", [
            "寄出前先用手機讀一次。",
            "有人回信就回覆；能建立關係，也有助送達率。",
            "好幾個月沒開信的人，寄一封「還想收到嗎？」之後就移除。",
            "大約 80% 有用內容、20% 銷售。",
        ]),
        ("tip", "用 AI 把你這週的筆記變成初稿，再用自己的話重寫開頭和結尾。你的語氣最常出現在這兩個地方。"),
        ("p", "任何 email 工具都能寄電子報。如果你也想在同一個帳號裡有訂閱頁和結帳，Systeme.io 免費方案在 2,000 個聯絡人以內寄信不限（2026 年 12 月 6 日查詢）。"),
        ("next", "mobile-friendly-email-design"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("mobile-friendly-email-design", None, 6, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "Mobile-friendly email design: a checklist for emails people read on their phones",
    "desc": "Most emails are opened on phones. The layout, font, button and image rules that make yours easy to read and click.",
    "blocks": [
        ("p", "For most lists, a large share of opens happen on phones (your email tool's reports show your own split). An email that's hard to read on a small screen gets deleted, however good the message."),
        ("h2", "Layout"),
        ("ul", [
            "One column. Side-by-side blocks get squashed on phones.",
            "Short paragraphs: 1–3 lines each.",
            "Most important message and button near the top.",
            "Plenty of white space between sections.",
        ]),
        ("h2", "Text and buttons"),
        ("table", ["Element", "Rule of thumb"], [
            ["Body text", "About 16px; never tiny grey text"],
            ["Buttons", "Big enough to tap with a thumb, with clear text (\"Get the checklist\")"],
            ["Links", "Not crowded together, so people tap the right one"],
            ["Preview text", "Fill it in: it shows next to the subject in the inbox"],
        ]),
        ("h2", "Images"),
        ("ul", [
            "Don't put important words only inside images; some inboxes block images by default.",
            "Add alt text to every image.",
            "Keep image files small so the email loads quickly on mobile data.",
            "A plain-text style email often performs as well as a designed one for personal brands. Test both.",
        ]),
        ("h2", "Before you send"),
        ("check", [
            "I sent a test to my own phone and read it there.",
            "I tapped every button and link on the phone.",
            "The email still makes sense with images turned off.",
            "Preview text is filled in.",
            "There's a visible unsubscribe link.",
        ]),
        ("tip", "Most email tools, including Systeme.io, MailerLite and Kit, have templates that are already mobile-responsive. Start from one instead of designing from scratch."),
        ("next", "email-vs-sms-vs-whatsapp"),
    ],
},
zh={
    "title": "手機友善的 email 設計：讓手機讀者看得下去的檢查清單",
    "desc": "大部分 email 都在手機上被打開。版面、字體、按鈕和圖片的規則，讓你的信好讀又好點。",
    "blocks": [
        ("p", "對大部分名單來說，有很大一部分是在手機上開信（你的 email 工具報表會顯示你自己的比例）。在小螢幕上很難讀的信，內容再好也會被刪掉。"),
        ("h2", "版面"),
        ("ul", [
            "單欄。並排的區塊在手機上會被擠扁。",
            "段落短：每段 1–3 行。",
            "最重要的訊息和按鈕放在上面。",
            "段落之間留足夠的空白。",
        ]),
        ("h2", "文字和按鈕"),
        ("table", ["元素", "原則"], [
            ["內文", "大約 16px；不要用很小的灰色字"],
            ["按鈕", "大到拇指點得到，文字清楚（「領取檢查清單」）"],
            ["連結", "不要擠在一起，大家才點得對"],
            ["預覽文字", "一定要填：它會出現在收件匣主旨旁邊"],
        ]),
        ("h2", "圖片"),
        ("ul", [
            "重要的字不要只放在圖片裡；有些信箱預設不顯示圖片。",
            "每張圖片都加替代文字。",
            "圖片檔案要小，用行動網路也能很快載入。",
            "對個人品牌來說，純文字風格的信常常跟設計過的一樣有效。兩種都測測看。",
        ]),
        ("h2", "寄出之前"),
        ("check", [
            "我寄了一封測試信到自己的手機，在手機上讀過。",
            "我在手機上點過每個按鈕和連結。",
            "關掉圖片，這封信還是看得懂。",
            "預覽文字填好了。",
            "看得到取消訂閱的連結。",
        ]),
        ("tip", "大部分 email 工具，包括 Systeme.io、MailerLite 和 Kit，都有已經適應手機的範本。從範本開始改，不用從零設計。"),
        ("next", "email-vs-sms-vs-whatsapp"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("email-vs-sms-vs-whatsapp", None, 7, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "Email vs SMS vs WhatsApp and LINE: which channel for which message?",
    "desc": "How the main messaging channels differ for small businesses in Asia and beyond, what each is good for, costs to expect, and the consent rules to respect.",
    "blocks": [
        ("p", "In much of Asia, customers live in WhatsApp, LINE or Telegram, not their inbox. That doesn't make email obsolete: each channel is good at different jobs. Most small businesses end up using two."),
        ("h2", "How they compare"),
        ("table", ["Channel", "Best for", "Watch out for"], [
            ["Email", "Newsletters, sequences, receipts, long content", "Lower open rates; spam filters"],
            ["SMS", "Short urgent notices, appointment reminders, codes", "Cost per message; strict rules"],
            ["WhatsApp Business", "Personal chats, quotes, order updates", "Broadcasts only reach people who saved your number or opted in"],
            ["LINE Official Account", "Taiwan, Japan, Thailand customers", "Free message quota, then paid plans"],
        ]),
        ("h2", "Costs to expect"),
        ("ul", [
            "<b>Email:</b> many tools are free up to a list size, then a monthly fee by contacts.",
            "<b>SMS:</b> paid per message, varying by country.",
            "<b>WhatsApp:</b> the Business app is free; automated marketing messages through the WhatsApp Business Platform are charged per message by Meta, and prices vary by country.",
            "<b>LINE:</b> Official Accounts include a free monthly message allowance; larger volumes need a paid plan (allowances differ by country).",
        ]),
        ("p", "Check each provider's own pricing page for your country before you plan a campaign."),
        ("h2", "A simple setup that works"),
        ("ol", [
            "<b>Email</b> as your owned list: newsletter, welcome sequence, sales. Systeme.io's free plan includes unlimited emails for up to 2,000 contacts (checked 6 December 2026).",
            "<b>One chat app</b> your customers already use, for questions and order updates.",
            "<b>Automation</b> to connect them: for example ManyChat can reply to Instagram, Facebook and WhatsApp messages and collect emails; Make can pass new contacts into your email tool.",
        ]),
        ("warn", "Get clear permission before sending marketing messages, and make it easy to stop. Many countries have rules for marketing by SMS, calls and chat, for example Singapore's Do Not Call Registry for messages to Singapore numbers. Check the rules where your customers are."),
        ("next", "automate-business-tasks"),
    ],
},
zh={
    "title": "Email、簡訊、WhatsApp 和 LINE：哪種訊息用哪個管道？",
    "desc": "主要通訊管道對亞洲和其他地區小生意的差別、各自擅長什麼、大概的費用，以及要遵守的同意規則。",
    "blocks": [
        ("p", "在亞洲很多地方，客人整天在 WhatsApp、LINE 或 Telegram 上，而不是在信箱。但這不代表 email 過時了：每個管道擅長的事情不同。大部分小生意最後會用兩個。"),
        ("h2", "比較"),
        ("table", ["管道", "最適合", "要注意"], [
            ["Email", "電子報、序列信、收據、長內容", "開信率較低；垃圾信過濾"],
            ["簡訊", "短而緊急的通知、預約提醒、驗證碼", "每則收費；規定嚴格"],
            ["WhatsApp Business", "一對一聊天、報價、訂單更新", "廣播只會送到存了你號碼或同意接收的人"],
            ["LINE 官方帳號", "台灣、日本、泰國的客人", "有免費訊息額度，超過要付費方案"],
        ]),
        ("h2", "大概的費用"),
        ("ul", [
            "<b>Email：</b>很多工具在一定名單數以內免費，之後依聯絡人數月付。",
            "<b>簡訊：</b>每則計費，各國不同。",
            "<b>WhatsApp：</b>Business App 免費；透過 WhatsApp Business Platform 自動發送的行銷訊息由 Meta 按則收費，價格依國家不同。",
            "<b>LINE：</b>官方帳號每月有免費訊息額度；量大就需要付費方案（各國額度不同）。",
        ]),
        ("p", "規劃活動之前，先到各家官方價格頁查你所在國家的價格。"),
        ("h2", "簡單又有效的組合"),
        ("ol", [
            "<b>Email</b> 當作你自己掌握的名單：電子報、歡迎信序列、銷售。Systeme.io 免費方案在 2,000 個聯絡人以內寄信不限（2026 年 12 月 6 日查詢）。",
            "<b>一個客人本來就在用的聊天 App</b>，處理問題和訂單更新。",
            "<b>用自動化串起來：</b>例如 ManyChat 可以自動回覆 Instagram、Facebook 和 WhatsApp 訊息並收集 email；Make 可以把新聯絡人送進你的 email 工具。",
        ]),
        ("warn", "寄行銷訊息之前先取得明確同意，並讓對方很容易取消。很多國家對簡訊、電話和聊天行銷都有規定，例如新加坡的「拒絕來電登記」（Do Not Call Registry）適用於發到新加坡號碼的訊息。請查清楚你的客人所在地的規定。"),
        ("next", "automate-business-tasks"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("email-marketing-for-real-estate-agents", None, 8, "2026-12-06", kind="email", mission="sales",
en={
    "title": "Email marketing for real estate agents: a simple system that keeps you remembered",
    "desc": "Why email still works in property, the lists to build, a monthly newsletter plan, and ready-to-adapt sequences for buyers, sellers and past clients.",
    "blocks": [
        ("p", "Property decisions take months or years. The agent who gets the call is often the one who stayed helpful in the meantime. Email does that quietly: a short, useful message every few weeks, so people remember you when they're ready."),
        ("h2", "The lists to build"),
        ("table", ["List", "How they join", "What they want"], [
            ["Buyers", "Viewing sign-ups, buyer guide download", "New listings, financing basics, area guides"],
            ["Sellers / landlords", "Valuation request, seller checklist", "Market updates, prep tips, rental guides"],
            ["Past clients", "After every deal (with permission)", "Occasional useful updates, referral reminders"],
        ]),
        ("h2", "A monthly newsletter plan"),
        ("ol", [
            "<b>One market insight</b> in plain language (what changed, what it means).",
            "<b>One practical tip</b> (staging, viewing checklist, moving timeline).",
            "<b>Featured listings or recent results</b>, only as your rules allow.",
            "<b>One personal line</b> and an easy reply question (\"Thinking of moving this year?\").",
        ]),
        ("h2", "Three sequences worth setting up"),
        ("ul", [
            "<b>New buyer (5 emails):</b> buying steps, budget questions, viewing checklist, area guide, invitation to talk.",
            "<b>Seller lead (4 emails):</b> how you price, preparing the home, marketing plan, case example.",
            "<b>Past client (yearly):</b> home anniversary note, maintenance reminders, referral thank-you.",
        ]),
        ("tip", "A free lead magnet (buyer's checklist, area guide) is the easiest way to grow a list. Write it once with AI help and your local knowledge, then put it on a simple sign-up page."),
        ("warn", "Real estate advertising is regulated in most places. Follow your licensing body's rules on listing details, claims and disclosures, and get consent before adding anyone to marketing emails."),
        ("p", "You need a sign-up page, a lead magnet download and automated sequences. An all-in-one tool keeps it simple: Systeme.io's free plan covers pages, email sequences and up to 2,000 contacts (checked 6 December 2026)."),
        ("cta", "Set up your pages and emails on Systeme.io", SIO),
        ("next", "welcome-email-sequence-with-ai"),
    ],
},
zh={
    "title": "房仲的 email 行銷：讓客人記得你的簡單系統",
    "desc": "為什麼 email 在房地產還是有用、要建立哪些名單、每月電子報計畫，以及給買方、賣方和老客戶可以直接改的序列信。",
    "blocks": [
        ("p", "買房賣房常常要考慮好幾個月甚至好幾年。最後接到電話的，往往是那段時間一直提供幫助的房仲。Email 能安靜地做到這件事：每隔幾週一封簡短、有用的信，讓大家準備好的時候想到你。"),
        ("h2", "要建立的名單"),
        ("table", ["名單", "怎麼加入", "他們想要"], [
            ["買方", "預約看房、下載購屋指南", "新物件、貸款基本知識、區域介紹"],
            ["賣方／房東", "估價申請、賣屋清單", "市場動態、整理技巧、出租指南"],
            ["老客戶", "每次成交後（取得同意）", "偶爾有用的資訊、轉介提醒"],
        ]),
        ("h2", "每月電子報計畫"),
        ("ol", [
            "<b>一個市場觀察</b>，用白話說（什麼變了、代表什麼）。",
            "<b>一個實用技巧</b>（屋況整理、看房清單、搬家時程）。",
            "<b>精選物件或近期成果</b>，在法規允許範圍內。",
            "<b>一句個人的話</b>，加一個容易回覆的問題（「今年有考慮搬家嗎？」）。",
        ]),
        ("h2", "值得設定的三組序列信"),
        ("ul", [
            "<b>新買方（5 封）：</b>購屋步驟、預算問題、看房清單、區域介紹、邀請聊聊。",
            "<b>賣方名單（4 封）：</b>你怎麼定價、房子怎麼整理、行銷計畫、案例。",
            "<b>老客戶（每年）：</b>入住週年問候、保養提醒、感謝轉介。",
        ]),
        ("tip", "免費贈品（購屋清單、區域指南）是增加名單最簡單的方法。用 AI 幫忙加上你的在地知識寫一次，放在簡單的訂閱頁上。"),
        ("warn", "大部分地方的房地產廣告都受法規管理。物件資訊、說法和揭露要遵守你的主管機關或公會規定，加入行銷名單前也要取得同意。"),
        ("p", "你需要訂閱頁、贈品下載和自動序列信。用一站式工具最簡單：Systeme.io 免費方案包含頁面、email 序列，最多 2,000 個聯絡人（2026 年 12 月 6 日查詢）。"),
        ("cta", "在 Systeme.io 設定頁面和 email", SIO),
        ("next", "welcome-email-sequence-with-ai"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("email-marketing-for-coaches", None, 8, "2026-12-06", kind="email", mission="sales",
en={
    "title": "Email marketing for coaches: from first subscriber to booked calls",
    "desc": "How coaches can use a lead magnet, a nurture sequence and a regular newsletter to turn followers into discovery calls, without being pushy.",
    "blocks": [
        ("p", "Coaching is bought on trust. Social media gets people to notice you; email is where they get to know how you think. A simple system can bring in steady discovery calls without daily posting pressure."),
        ("h2", "The system in four parts"),
        ("ol", [
            "<b>Lead magnet:</b> a quick win for your ideal client (a self-assessment, a 5-day challenge, a short audio).",
            "<b>Welcome sequence:</b> 4–6 emails that deliver the quick win, share your approach and invite a call.",
            "<b>Newsletter:</b> weekly or every two weeks, one useful idea plus a soft invitation.",
            "<b>Booking page:</b> a calendar link with a few qualifying questions.",
        ]),
        ("h2", "A welcome sequence outline"),
        ("table", ["Email", "Purpose"], [
            ["1. Here's your [lead magnet]", "Deliver it and set expectations"],
            ["2. The mistake most people make", "Show you understand the problem"],
            ["3. How I work (my method)", "Explain your approach simply"],
            ["4. A client story", "Proof, with permission"],
            ["5. Is coaching right for you?", "Who it's for and not for, plus the booking link"],
        ]),
        ("p", "Use the " + g("en", "welcome-email-sequence-with-ai", "welcome sequence prompt") + " to draft these, then rewrite them in your voice."),
        ("h2", "Getting clients without being pushy"),
        ("ul", [
            "Invite, don't pressure: \"If you'd like help with this, reply and tell me where you're stuck.\"",
            "Replies are gold: answer personally, and some will become calls.",
            "Share client results only with permission, and never promise outcomes.",
            "Open a few spots at a time and say so honestly; it's clearer than fake scarcity.",
        ]),
        ("tip", "Coaches often need a booking page, email and a small course or challenge. Systeme.io combines funnels, email, courses and checkout in one account; its free plan includes 1 course and 3 funnels (checked 6 December 2026)."),
        ("cta", "Start free on Systeme.io", SIO),
        ("next", "pricing-marketing-services"),
    ],
},
zh={
    "title": "教練的 email 行銷：從第一位訂閱者到預約諮詢",
    "desc": "教練怎麼用免費贈品、培養序列和定期電子報，把追蹤者變成諮詢預約，而且不會讓人覺得在推銷。",
    "blocks": [
        ("p", "教練服務靠信任成交。社群讓大家注意到你；email 讓他們了解你怎麼思考。一個簡單的系統，能穩定帶來諮詢預約，不用每天被發文追著跑。"),
        ("h2", "系統的四個部分"),
        ("ol", [
            "<b>免費贈品：</b>給理想客戶的一個小成果（自我評估、5 天挑戰、一段短音檔）。",
            "<b>歡迎信序列：</b>4–6 封信，送出小成果、分享你的方法、邀請預約。",
            "<b>電子報：</b>每週或每兩週，一個有用的想法加上一個輕鬆的邀請。",
            "<b>預約頁：</b>行事曆連結，加幾個篩選問題。",
        ]),
        ("h2", "歡迎信序列大綱"),
        ("table", ["信件", "目的"], [
            ["1. 這是你的 [贈品]", "送出贈品，說明接下來會收到什麼"],
            ["2. 大部分人會犯的錯", "表示你懂這個問題"],
            ["3. 我怎麼做（我的方法）", "簡單說明你的做法"],
            ["4. 一位客戶的故事", "證明（先取得同意）"],
            ["5. 教練服務適合你嗎？", "適合誰、不適合誰，加上預約連結"],
        ]),
        ("p", "用" + g("zh", "welcome-email-sequence-with-ai", "歡迎信序列提示詞") + "寫草稿，再改成你自己的語氣。"),
        ("h2", "不靠硬推也能找到客戶"),
        ("ul", [
            "邀請，不要施壓：「如果你想在這方面得到幫助，回信告訴我你卡在哪裡。」",
            "回信是寶：親自回覆，其中有些人會變成預約。",
            "客戶成果要取得同意才分享，也不要承諾結果。",
            "一次開放少量名額，並誠實說明；這比假的限量清楚多了。",
        ]),
        ("tip", "教練通常需要預約頁、email 和一個小課程或挑戰。Systeme.io 把漏斗、email、課程和結帳放在同一個帳號；免費方案包含 1 門課和 3 個漏斗（2026 年 12 月 6 日查詢）。"),
        ("cta", "免費開始使用 Systeme.io", SIO),
        ("next", "pricing-marketing-services"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("automate-business-tasks", None, 9, "2026-12-06", kind="aibiz", mission="autopilot",
en={
    "title": "Automate your small business: 10 tasks to hand over to software (and AI)",
    "desc": "Which repetitive tasks are worth automating first, the tools that do it (Make, ManyChat, your email tool, AI assistants), and how to start without breaking things.",
    "blocks": [
        ("p", "Automation means a tool does a repetitive task the same way every time: when <i>this</i> happens, do <i>that</i>. Start with tasks you do every week that follow the same steps. Those save the most time with the least risk."),
        ("h2", "10 tasks worth automating"),
        ("table", ["Task", "Typical tool"], [
            ["Welcome new subscribers", "Your email tool"],
            ["Deliver a free download", "Email tool or funnel builder"],
            ["Reply to common DMs and collect emails", "ManyChat"],
            ["Send new leads to a spreadsheet or CRM", "Make"],
            ["Booking confirmations and reminders", "Your booking tool"],
            ["Post scheduling across platforms", "Metricool"],
            ["Invoice and payment receipts", "Your checkout or accounting tool"],
            ["Tag buyers and send onboarding emails", "Funnel builder or email tool"],
            ["Draft replies, summaries and content", "Claude or another AI assistant"],
            ["Weekly report of key numbers", "Make + a spreadsheet"],
        ]),
        ("h2", "How we'd start"),
        ("ol", [
            "List everything you did this week that you've done before. Circle the repetitive ones.",
            "Pick <b>one</b> to automate. Write the steps in plain words (trigger → actions).",
            "Build it in the simplest tool that can do it: often the tool you already use has it built in.",
            "Test with your own email or a test contact.",
            "Check it weekly for the first month, then monthly.",
        ]),
        ("h2", "Make vs ManyChat (we use both)"),
        ("ul", [
            "<b>Make</b> connects apps: when a form is submitted, add the person to a sheet, tag them in your email tool, notify you.",
            "<b>ManyChat</b> automates conversations on Instagram, Facebook Messenger and WhatsApp: keyword replies, lead capture, FAQs.",
        ]),
        ("p", "More detail in " + g("en", "make-vs-manychat-vs-metricool", "Make vs ManyChat vs Metricool") + "."),
        ("tip", "All-in-one platforms reduce how much you need to connect. Systeme.io, for example, has built-in workflows (when someone signs up or buys, tag them, send a sequence, enrol them in a course) without a separate automation tool."),
        ("warn", "Keep a human check on anything customer-facing that AI writes, and don't automate decisions about refunds, complaints or sensitive data."),
        ("next", "crm-basics-small-business"),
    ],
},
zh={
    "title": "小生意自動化：交給軟體（和 AI）的 10 件事",
    "desc": "哪些重複工作最值得先自動化、可以用的工具（Make、ManyChat、email 工具、AI 助理），以及怎麼開始又不出錯。",
    "blocks": [
        ("p", "自動化就是讓工具每次都用同樣方式做重複的事：當<i>這件事</i>發生，就做<i>那件事</i>。從每週都在做、步驟固定的事情開始。這些最省時間，風險也最低。"),
        ("h2", "值得自動化的 10 件事"),
        ("table", ["工作", "常用工具"], [
            ["歡迎新訂閱者", "你的 email 工具"],
            ["寄送免費下載", "Email 工具或漏斗工具"],
            ["回覆常見私訊並收集 email", "ManyChat"],
            ["把新名單送到試算表或 CRM", "Make"],
            ["預約確認和提醒", "你的預約工具"],
            ["跨平台排程貼文", "Metricool"],
            ["發票和付款收據", "你的結帳或會計工具"],
            ["標記買家並寄送新手引導信", "漏斗工具或 email 工具"],
            ["草擬回覆、摘要和內容", "Claude 或其他 AI 助理"],
            ["每週重點數字報告", "Make + 試算表"],
        ]),
        ("h2", "我們會怎麼開始"),
        ("ol", [
            "列出這週做過、以前也做過的所有事，圈出重複的。",
            "挑<b>一件</b>來自動化。用白話寫下步驟（觸發 → 動作）。",
            "用做得到的最簡單工具來做：常常你已經在用的工具就內建了。",
            "用自己的 email 或測試聯絡人測試。",
            "第一個月每週檢查，之後每月檢查。",
        ]),
        ("h2", "Make 和 ManyChat（我們兩個都在用）"),
        ("ul", [
            "<b>Make</b> 串接各種 App：表單送出時，把人加到試算表、在 email 工具貼標籤、通知你。",
            "<b>ManyChat</b> 自動化 Instagram、Facebook Messenger 和 WhatsApp 上的對話：關鍵字回覆、收集名單、常見問題。",
        ]),
        ("p", "詳細比較看" + g("zh", "make-vs-manychat-vs-metricool", "Make、ManyChat、Metricool 比較") + "。"),
        ("tip", "一站式平台可以減少要串接的東西。例如 Systeme.io 內建工作流程（有人訂閱或購買時，貼標籤、寄序列信、加入課程），不需要另外的自動化工具。"),
        ("warn", "AI 寫的、會給客人看的東西，都要有人檢查；退款、客訴或敏感資料的決定不要自動化。"),
        ("next", "crm-basics-small-business"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("crm-basics-small-business", None, 7, "2026-12-06", kind="aibiz", mission="autopilot",
en={
    "title": "CRM basics for small businesses: do you need one, and what should it track?",
    "desc": "What a CRM actually does, signs you've outgrown a spreadsheet, the fields worth tracking, and the types of tools to consider.",
    "blocks": [
        ("p", "A CRM (customer relationship management) tool is a shared memory of everyone you do business with: who they are, how they found you, what you talked about, and what should happen next. It stops leads falling through the cracks."),
        ("h2", "Signs you've outgrown a spreadsheet"),
        ("ul", [
            "You forget to follow up with people who asked for a quote.",
            "Customer details are spread across WhatsApp, email and notebooks.",
            "More than one person talks to customers.",
            "You can't easily answer \"where did my last 10 customers come from?\"",
        ]),
        ("h2", "What to track"),
        ("table", ["Field", "Why"], [
            ["Name, contact, preferred channel", "So you reach them the way they like"],
            ["Source (ad, referral, Instagram…)", "So you know what's working"],
            ["Stage (new, talking, quoted, won, lost)", "So nothing gets forgotten"],
            ["Next action + date", "The most important field of all"],
            ["Notes and purchase history", "So every conversation picks up where it left off"],
        ]),
        ("h2", "Types of tools"),
        ("table", ["Type", "Good for"], [
            ["Spreadsheet with stages", "Very small volume, one person"],
            ["Simple sales CRM (pipeline boards)", "Service businesses, agents, B2B"],
            ["CRM inside your email or funnel tool", "Online businesses selling to a list"],
        ]),
        ("p", "If you sell online, the contact list in your email or funnel tool may be enough: Systeme.io, for example, stores contacts with tags, purchase history and automation in one place."),
        ("tip", "Whatever you choose, the habit matters more than the tool: update the \"next action\" after every conversation. Make can add leads from forms or ads into your CRM automatically."),
        ("warn", "A CRM holds personal data. Collect only what you need, keep access limited, and follow your local privacy law (for example PDPA in Singapore or Taiwan's Personal Data Protection Act)."),
        ("next", "automate-business-tasks"),
    ],
},
zh={
    "title": "小生意的 CRM 基礎：需不需要？要記錄什麼？",
    "desc": "CRM 到底在做什麼、試算表不夠用的訊號、值得記錄的欄位，以及可以考慮的工具類型。",
    "blocks": [
        ("p", "CRM（客戶關係管理）工具就是你所有生意往來對象的共同記憶：他們是誰、怎麼找到你、聊過什麼、接下來該做什麼。它能防止潛在客戶被遺忘。"),
        ("h2", "試算表不夠用的訊號"),
        ("ul", [
            "有人問過報價，你卻忘了跟進。",
            "客人資料分散在 WhatsApp、email 和筆記本裡。",
            "不只一個人在跟客人接觸。",
            "你很難回答「最近 10 位客人是從哪裡來的？」",
        ]),
        ("h2", "要記錄什麼"),
        ("table", ["欄位", "為什麼"], [
            ["姓名、聯絡方式、偏好的管道", "用他們喜歡的方式聯絡"],
            ["來源（廣告、轉介、Instagram…）", "知道什麼有效"],
            ["階段（新名單、洽談中、已報價、成交、未成交）", "不會忘記任何人"],
            ["下一步 + 日期", "最重要的欄位"],
            ["筆記和購買紀錄", "每次對話都能接著上次的進度"],
        ]),
        ("h2", "工具類型"),
        ("table", ["類型", "適合"], [
            ["分階段的試算表", "量很少、只有一個人"],
            ["簡單的銷售 CRM（看板式流程）", "服務業、房仲、B2B"],
            ["Email 或漏斗工具內建的 CRM", "對名單銷售的網路生意"],
        ]),
        ("p", "如果你在網路上賣東西，email 或漏斗工具裡的聯絡人清單可能就夠了：例如 Systeme.io 把聯絡人的標籤、購買紀錄和自動化放在同一個地方。"),
        ("tip", "不管選哪個，習慣比工具重要：每次對話後就更新「下一步」。Make 可以把表單或廣告來的名單自動加進你的 CRM。"),
        ("warn", "CRM 裡有個人資料。只收集需要的、限制存取權限，並遵守當地隱私法規（例如新加坡的 PDPA 或台灣的個人資料保護法）。"),
        ("next", "automate-business-tasks"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("summits-and-podcasts-for-leads", None, 8, "2026-12-06", kind="funnels", mission="content",
en={
    "title": "Virtual summits and podcasts: two ways to grow your list with other people's audiences",
    "desc": "How guesting on podcasts and hosting a small online summit bring in subscribers, what each takes, and a simple plan for your first one.",
    "blocks": [
        ("p", "Both ideas borrow trust. When a host interviews you, or experts speak at your event, their audiences meet you through someone they already trust. Done well, both grow an email list faster than posting alone."),
        ("h2", "Compare the two"),
        ("table", ["", "Podcast guesting / hosting", "Virtual summit"], [
            ["Effort", "Low (guest) to medium (host)", "High, in a short burst"],
            ["List growth", "Slow and steady", "A big spike"],
            ["Best for", "Experts, coaches, service providers", "People with a network of experts"],
        ]),
        ("h2", "Podcasts: start as a guest"),
        ("ol", [
            "List 20 shows your customers listen to (smaller shows say yes more often).",
            "Listen to an episode, then pitch one specific topic that fits their audience.",
            "Offer listeners a free resource with an easy link to your sign-up page.",
            "Share the episode with your own audience; hosts notice and invite you back.",
        ]),
        ("p", "Hosting your own show? Clean audio, a consistent intro and licensed music matter. Epidemic Sound's licence covers podcast intros and background music on its paid plans."),
        ("h2", "A small first summit"),
        ("ol", [
            "<b>Topic:</b> one clear outcome (\"Start selling online in 30 days\").",
            "<b>Speakers:</b> 6–10 people with complementary skills, each sharing it with their audience.",
            "<b>Format:</b> pre-recorded interviews released over 3–5 days, free to watch during the event.",
            "<b>Funnel:</b> registration page → daily emails → an optional paid \"all-access pass\" to keep the recordings.",
        ]),
        ("tip", "You need a registration page, emails and a checkout for the pass. All-in-one platforms such as Systeme.io handle all three (for webinar tools, see " + g("en", "webinar-software-compared", "webinar software compared") + ")."),
        ("warn", "Agree in writing with speakers about recordings, promotion and any revenue share, and only add people to your list who registered."),
        ("next", "webinar-funnel"),
    ],
},
zh={
    "title": "線上高峰會和 Podcast：借別人的受眾來增加名單",
    "desc": "上別人的 Podcast 和舉辦小型線上高峰會怎麼帶來訂閱者、各需要什麼，以及第一次的簡單計畫。",
    "blocks": [
        ("p", "這兩種方法都是借用信任。當主持人訪問你，或專家在你的活動上分享，他們的受眾就透過一個本來就信任的人認識你。做得好，兩種都比單靠發文更快增加 email 名單。"),
        ("h2", "兩者比較"),
        ("table", ["", "上 Podcast／自己主持", "線上高峰會"], [
            ["工作量", "低（來賓）到中（主持）", "高，集中在短時間"],
            ["名單成長", "慢而穩定", "一次大幅成長"],
            ["最適合", "專家、教練、服務業", "有專家人脈的人"],
        ]),
        ("h2", "Podcast：先當來賓"),
        ("ol", [
            "列出 20 個你的客人會聽的節目（小節目比較容易答應）。",
            "先聽一集，再提出一個適合他們聽眾的具體主題。",
            "給聽眾一個免費資源，附上好記的訂閱頁連結。",
            "把那一集分享給你自己的受眾；主持人會注意到，再邀你回來。",
        ]),
        ("p", "要自己主持節目？清楚的聲音、固定的開場和有授權的音樂都很重要。Epidemic Sound 的付費方案授權涵蓋 Podcast 片頭和背景音樂。"),
        ("h2", "第一場小型高峰會"),
        ("ol", [
            "<b>主題：</b>一個清楚的成果（「30 天開始在網路上賣東西」）。",
            "<b>講者：</b>6–10 位技能互補的人，各自分享給自己的受眾。",
            "<b>形式：</b>預錄訪談，分 3–5 天釋出，活動期間免費觀看。",
            "<b>漏斗：</b>報名頁 → 每日 email → 可選購的付費「全通行證」，保留所有錄影。",
        ]),
        ("tip", "你需要報名頁、email 和通行證的結帳。像 Systeme.io 這樣的一站式平台三個都能處理（研討會工具可以看" + g("zh", "webinar-software-compared", "網路研討會工具比較") + "）。"),
        ("warn", "錄影、宣傳和分潤要跟講者白紙黑字講清楚，也只把有報名的人加進你的名單。"),
        ("next", "webinar-funnel"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("affiliate-bonuses-and-email", None, 7, "2026-12-06", kind="affiliate", mission="sales",
en={
    "title": "Affiliate bonuses and email: how to stand out when everyone links the same product",
    "desc": "Why an honest bonus helps readers choose your link, bonus ideas that are allowed and useful, and how to promote affiliate products by email without burning trust.",
    "blocks": [
        ("p", "Popular tools have hundreds of affiliates. A good bonus, something extra you give people who buy through your link, can be the reason a reader chooses you. It has to genuinely help them use the product."),
        ("h2", "Bonus ideas that actually help"),
        ("table", ["Bonus", "Example"], [
            ["Templates", "Your email sequence or page templates for that tool"],
            ["A setup guide or checklist", "\"Set up in one afternoon\" walkthrough"],
            ["A short video course", "How you use the tool step by step"],
            ["A group Q&amp;A call", "Monthly call for people who joined through you"],
        ]),
        ("warn", "Check each affiliate program's terms first. Some don't allow bonuses, cash-back, coupon sites or bidding on their brand name in ads. Never offer anything you can't deliver."),
        ("h2", "How to deliver it"),
        ("ol", [
            "Ask buyers to forward their receipt (or use the program's tracking if it confirms referrals).",
            "Send the bonus by email, which also adds them to your list (with their permission).",
            "Follow up a week later: \"Did you get set up? Reply if you're stuck.\"",
        ]),
        ("h2", "Promoting affiliate products by email"),
        ("ul", [
            "Recommend only what you'd recommend without a commission.",
            "Teach first: a useful email on the topic, with the tool as one way to do it.",
            "Be clear it's an affiliate link, in the email itself.",
            "Don't send the same offer repeatedly; mix in plenty of non-selling emails.",
        ]),
        ("tip", "Some programs pay recurring commission. Systeme.io's affiliate program, for example, states 60% lifetime recurring commission (official page, checked 6 December 2026), and it lets affiliates build their bonus pages and emails in the same account."),
        ("next", "how-to-choose-affiliate-programs"),
    ],
},
zh={
    "title": "聯盟行銷的加碼贈品和 email：大家都推同一個產品時，怎麼脫穎而出",
    "desc": "為什麼誠實的加碼贈品能讓讀者選擇你的連結、允許又有用的贈品點子，以及怎麼用 email 推聯盟產品又不消耗信任。",
    "blocks": [
        ("p", "熱門工具有成百上千個推廣者。一個好的加碼贈品，也就是給透過你的連結購買的人一點額外的東西，可能就是讀者選你的理由。它必須真的能幫他們用好這個產品。"),
        ("h2", "真正有幫助的贈品點子"),
        ("table", ["贈品", "例子"], [
            ["範本", "你在這個工具用的 email 序列或頁面範本"],
            ["設定指南或清單", "「一個下午設定完成」的步驟說明"],
            ["短影片課程", "一步一步示範你怎麼用這個工具"],
            ["團體問答通話", "每月一次，給透過你加入的人"],
        ]),
        ("warn", "先看每個聯盟計畫的條款。有些不允許加碼贈品、現金回饋、優惠碼網站，或在廣告裡購買他們的品牌字。做不到的東西永遠不要承諾。"),
        ("h2", "怎麼送"),
        ("ol", [
            "請買家轉寄收據給你（或用計畫的追蹤系統確認是否由你轉介）。",
            "用 email 寄贈品，同時（在對方同意下）加入你的名單。",
            "一週後跟進：「設定好了嗎？卡住的話回信給我。」",
        ]),
        ("h2", "用 email 推廣聯盟產品"),
        ("ul", [
            "只推薦就算沒有佣金你也會推薦的東西。",
            "先教：寫一封這個主題的有用信件，工具只是其中一個方法。",
            "在信裡就清楚說明這是聯盟連結。",
            "同一個優惠不要一直寄；中間多穿插不賣東西的信。",
        ]),
        ("tip", "有些計畫是持續分潤。例如 Systeme.io 的聯盟計畫寫明 60% 終身持續佣金（官方頁面，2026 年 12 月 6 日查詢），推廣者也能在同一個帳號裡做贈品頁和 email。"),
        ("next", "how-to-choose-affiliate-programs"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("pricing-marketing-services", None, 8, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "What to charge for funnel, email and marketing services (and what a marketing consultant does)",
    "desc": "If you build funnels, write emails or manage social media for clients: the pricing models, how to work out a rate, how to package it, and what clients actually expect.",
    "blocks": [
        ("p", "Once you can build a funnel or run an email sequence, other businesses will pay you to do it for them. Pricing is where most freelancers struggle: too low and you burn out, too vague and clients hesitate."),
        ("h2", "What a marketing consultant (or freelancer) actually does"),
        ("ul", [
            "<b>Consultant:</b> diagnoses what's not working and recommends a plan; the client's team does the work.",
            "<b>Done-for-you freelancer or agency:</b> builds and runs it (pages, emails, ads, content).",
            "<b>Hybrid:</b> a strategy session plus setting up the key pieces, then handing over.",
        ]),
        ("h2", "Pricing models"),
        ("table", ["Model", "Good for", "Risk"], [
            ["Hourly", "Small, unclear jobs", "You earn less as you get faster"],
            ["Project (fixed price)", "A funnel, a sequence, a website", "Scope creep: define it in writing"],
            ["Monthly retainer", "Ongoing email, social or ads management", "Must show results each month"],
            ["Performance-based", "Rarely for beginners", "You carry the risk of their offer"],
        ]),
        ("h2", "Work out your rate"),
        ("ol", [
            "Decide what you need to earn per month (including tax, tools and time off).",
            "Estimate realistic billable hours per month (often only half your working hours).",
            "Divide: that's your minimum hourly rate. Price projects as hours × rate, plus a buffer.",
            "Check what others in your market charge on freelance marketplaces like Fiverr and local job boards, then position yourself by niche and proof, not by being cheapest.",
        ]),
        ("h2", "Package it"),
        ("table", ["Package", "Example"], [
            ["Starter", "Lead magnet page + 3-email welcome sequence"],
            ["Standard", "Full funnel: opt-in, sales page, checkout, 5 emails"],
            ["Ongoing", "Monthly newsletter + reporting"],
        ]),
        ("tip", "Know your tools well and you'll work faster. Many freelancers build client funnels on Systeme.io because the client can start on the free plan, and the freelancer can refer them through its affiliate program (with disclosure)."),
        ("p", "Prefer to hire rather than do it yourself? Our team at PixPlaySG does content and video production for businesses: see <a href=\"/services\">our services</a>."),
        ("next", "choose-a-niche"),
    ],
},
zh={
    "title": "漏斗、email 和行銷服務要怎麼收費（以及行銷顧問在做什麼）",
    "desc": "如果你幫客戶做漏斗、寫 email 或管理社群：有哪些計價方式、怎麼算出費率、怎麼包裝方案，以及客戶真正期待的是什麼。",
    "blocks": [
        ("p", "等你會做漏斗、會跑 email 序列，就會有其他生意願意付錢請你幫忙。大部分自由工作者卡在定價：太低會累垮，太模糊客戶會猶豫。"),
        ("h2", "行銷顧問（或自由工作者）到底在做什麼"),
        ("ul", [
            "<b>顧問：</b>診斷哪裡沒效、建議計畫；由客戶的團隊執行。",
            "<b>代操的自由工作者或代理商：</b>幫你做好並經營（頁面、email、廣告、內容）。",
            "<b>混合：</b>一次策略會議，加上把關鍵部分設定好，再交接。",
        ]),
        ("h2", "計價方式"),
        ("table", ["方式", "適合", "風險"], [
            ["按時計費", "小型、範圍不清楚的工作", "越熟練反而賺越少"],
            ["按專案（固定價格）", "一個漏斗、一組序列信、一個網站", "範圍膨脹：要白紙黑字寫清楚"],
            ["月費", "持續的 email、社群或廣告管理", "每個月都要拿出成果"],
            ["按成效", "新手很少適合", "你承擔對方方案的風險"],
        ]),
        ("h2", "算出你的費率"),
        ("ol", [
            "決定每個月需要賺多少（包含稅、工具和休假）。",
            "估算每月實際可計費的時數（常常只有工作時數的一半）。",
            "相除：這就是你的最低時薪。專案價格 = 時數 × 時薪，再加一點緩衝。",
            "到 Fiverr 等接案平台和當地求才網站看看同行收多少，再用利基和成果來定位，而不是靠最便宜。",
        ]),
        ("h2", "包裝成方案"),
        ("table", ["方案", "例子"], [
            ["入門", "贈品頁 + 3 封歡迎信"],
            ["標準", "完整漏斗：訂閱頁、銷售頁、結帳、5 封信"],
            ["持續", "每月電子報 + 報告"],
        ]),
        ("tip", "工具越熟，做得越快。很多自由工作者用 Systeme.io 幫客戶做漏斗，因為客戶可以從免費方案開始，自由工作者也能透過它的聯盟計畫推薦客戶（要揭露）。"),
        ("p", "想直接找人做，不想自己來？PixPlaySG 團隊為企業製作內容和影片：看<a href=\"/services\">我們的服務</a>。"),
        ("next", "choose-a-niche"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("how-long-should-an-online-course-be", None, 6, "2026-12-06", kind="courses", mission="sales",
en={
    "title": "How long should an online course be? (Shorter than you think)",
    "desc": "Why course length should follow the outcome, not the price, typical lengths by course type, how long each lesson should be, and how to cut a course that's too long.",
    "blocks": [
        ("p", "Many first-time creators think a longer course is worth more. Students usually want the opposite: the fastest reliable path to a result. A course is the right length when it gets students to the promised outcome and nothing more."),
        ("h2", "Typical lengths by type"),
        ("table", ["Course type", "Typical total length", "Example"], [
            ["Mini course", "Under 1 hour", "Set up your first email sequence"],
            ["Standard course", "2–6 hours", "Build and launch a sales funnel"],
            ["Signature program", "Several weeks, with live support", "Grow a coaching business"],
        ]),
        ("h2", "Lesson length"),
        ("ul", [
            "Aim for short lessons that each cover one idea or one task, often 3–10 minutes.",
            "End each lesson with an action: \"Now do this.\"",
            "Group lessons into modules that each finish one step of the outcome.",
            "Add worksheets or templates so students act, not just watch.",
        ]),
        ("h2", "Cutting a course that's too long"),
        ("ol", [
            "Write the outcome in one sentence. Remove anything that doesn't serve it.",
            "Move \"nice to know\" content into a bonus or resources section.",
            "Replace long explanations with a template or a checklist.",
            "Ask a few beta students where they got bored or stuck.",
        ]),
        ("tip", "Use AI to turn your lesson outline into a tight script, and add light background music in intros with Epidemic Sound. Our " + g("en", "ai-for-course-creation", "AI for course creation guide") + " covers the full workflow."),
        ("p", "Starting small? Systeme.io's free plan includes 1 course with up to 500 students (checked 6 December 2026), enough to launch a mini course."),
        ("next", "how-to-price-an-online-course"),
    ],
},
zh={
    "title": "線上課程該多長？（比你想的短）",
    "desc": "為什麼課程長度要看成果、不是看價格、各類課程的常見長度、每堂課該多長，以及怎麼刪減太長的課程。",
    "blocks": [
        ("p", "很多第一次開課的人以為課越長越值錢。學生通常想要的剛好相反：最快、最可靠達到成果的路。課程的長度剛好讓學生達到承諾的成果，不多不少，就是對的長度。"),
        ("h2", "各類課程的常見長度"),
        ("table", ["課程類型", "常見總長度", "例子"], [
            ["迷你課", "1 小時以內", "設定你的第一組 email 序列"],
            ["標準課程", "2–6 小時", "建立並上線一個銷售漏斗"],
            ["招牌課程", "好幾週，有直播輔導", "讓教練生意成長"],
        ]),
        ("h2", "每堂課的長度"),
        ("ul", [
            "每堂課只講一個概念或一項任務，常見是 3–10 分鐘。",
            "每堂課結尾都給一個行動：「現在去做這個。」",
            "把課程分成模組，每個模組完成成果的一個步驟。",
            "加上練習單或範本，讓學生動手，不只是看。",
        ]),
        ("h2", "刪減太長的課程"),
        ("ol", [
            "用一句話寫出成果。跟它無關的都刪掉。",
            "「知道也不錯」的內容，移到加碼或資源區。",
            "把冗長的說明換成範本或清單。",
            "問幾位試讀學生，在哪裡覺得無聊或卡住。",
        ]),
        ("tip", "用 AI 把課程大綱變成精簡的講稿，片頭再用 Epidemic Sound 加一點背景音樂。完整流程看我們的" + g("zh", "ai-for-course-creation", "用 AI 做課程") + "。"),
        ("p", "想從小規模開始？Systeme.io 免費方案包含 1 門課、最多 500 位學生（2026 年 12 月 6 日查詢），足夠推出一門迷你課。"),
        ("next", "how-to-price-an-online-course"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("webinar-software-compared", None, 7, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Webinar software compared: Zoom, StreamYard, YouTube Live or an all-in-one?",
    "desc": "The types of webinar tools, what matters when choosing (registration, replays, automation, selling), and which type suits which kind of business.",
    "blocks": [
        ("p", "A webinar tool has to do more than video: registration, reminders, a replay, and often a way to sell at the end. The right choice depends on whether you run live events, automated (\"evergreen\") webinars, or both."),
        ("warn", NOT_TESTED_EN),
        ("h2", "The main types"),
        ("table", ["Type", "Examples", "Good for"], [
            ["Meeting / webinar apps", "Zoom Webinars, Microsoft Teams", "Live sessions with familiar tools"],
            ["Live-streaming studios", "StreamYard, Restream", "Streaming to YouTube, Facebook, LinkedIn at once"],
            ["Free platforms", "YouTube Live", "Zero cost, public or unlisted streams"],
            ["All-in-one funnel platforms", "Systeme.io, Kajabi", "Registration, emails, replay and checkout together"],
        ]),
        ("h2", "What to check"),
        ("ul", [
            "<b>Registration and reminders:</b> built in, or do you need a separate page and email tool?",
            "<b>Replays:</b> automatic recording, and can you limit replay access?",
            "<b>Evergreen:</b> can you run a recorded webinar on a schedule?",
            "<b>Selling:</b> an offer button or checkout during the event.",
            "<b>Attendee limits and price:</b> plans are usually priced by audience size. Check the official pricing page.",
            "<b>Phone viewing:</b> many attendees join on phones; test the experience.",
        ]),
        ("p", SIO_PLANS_EN + " Check the official page for which webinar features each plan includes."),
        ("h2", "Which type suits you"),
        ("ul", [
            "<b>First live webinar, tiny budget:</b> YouTube Live (unlisted) + a free sign-up page and email tool.",
            "<b>Multi-platform live shows:</b> a streaming studio.",
            "<b>Selling a course or coaching with webinars:</b> an all-in-one platform keeps registration, emails and checkout connected.",
        ]),
        ("tip", "Whatever the tool, the funnel around it matters more. See " + g("en", "webinar-funnel", "how to build a webinar funnel") + "."),
        ("cta", "Look at Systeme.io's plans", SIO),
        ("next", "webinar-funnel"),
    ],
},
zh={
    "title": "網路研討會工具比較：Zoom、StreamYard、YouTube 直播，還是一站式平台？",
    "desc": "網路研討會工具的類型、選擇時要看什麼（報名、重播、自動化、銷售），以及哪一類適合哪種生意。",
    "blocks": [
        ("p", "網路研討會工具不只要能開視訊：還要有報名、提醒、重播，常常還要能在最後賣東西。怎麼選，要看你是辦直播、自動化（「常青」）研討會，還是兩種都有。"),
        ("warn", NOT_TESTED_ZH),
        ("h2", "主要類型"),
        ("table", ["類型", "例子", "適合"], [
            ["會議／研討會 App", "Zoom Webinars、Microsoft Teams", "用熟悉的工具辦直播"],
            ["直播工作室", "StreamYard、Restream", "同時直播到 YouTube、Facebook、LinkedIn"],
            ["免費平台", "YouTube 直播", "零成本，公開或不公開的直播"],
            ["一站式漏斗平台", "Systeme.io、Kajabi", "報名、email、重播和結帳都在一起"],
        ]),
        ("h2", "要檢查的"),
        ("ul", [
            "<b>報名和提醒：</b>內建，還是需要另外的頁面和 email 工具？",
            "<b>重播：</b>會自動錄影嗎？能限制重播的觀看權限嗎？",
            "<b>常青：</b>能依時間表自動播放錄好的研討會嗎？",
            "<b>銷售：</b>活動中能放優惠按鈕或結帳嗎？",
            "<b>人數上限和價格：</b>方案通常依參加人數計價，請看官方價格頁。",
            "<b>手機觀看：</b>很多人用手機參加；先測試體驗。",
        ]),
        ("p", SIO_PLANS_ZH + "各方案包含哪些研討會功能，請看官方頁面。"),
        ("h2", "哪一類適合你"),
        ("ul", [
            "<b>第一次辦直播、預算很少：</b>YouTube 直播（不公開）+ 免費的報名頁和 email 工具。",
            "<b>多平台直播節目：</b>直播工作室。",
            "<b>用研討會賣課程或教練服務：</b>一站式平台讓報名、email 和結帳串在一起。",
        ]),
        ("tip", "不管用哪個工具，圍繞它的漏斗更重要。看" + g("zh", "webinar-funnel", "怎麼建立網路研討會漏斗") + "。"),
        ("cta", "看看 Systeme.io 的方案", SIO),
        ("next", "webinar-funnel"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("ecommerce-platforms-compared", None, 8, "2026-12-06", kind="courses", mission="sales",
en={
    "title": "Where to sell online: Shopify, marketplaces, Payhip or an all-in-one platform?",
    "desc": "The main ways small businesses sell online (own store, marketplaces, digital product platforms, social selling), what each costs in fees and effort, and how to choose.",
    "blocks": [
        ("p", "\"Which ecommerce platform?\" depends on what you sell. Physical products, digital downloads and courses have different needs, and in much of Asia marketplaces and chat apps matter as much as your own store."),
        ("warn", NOT_TESTED_EN),
        ("h2", "The main options"),
        ("table", ["Option", "Best for", "Trade-off"], [
            ["Own store builder (e.g. Shopify)", "Physical products, a growing brand", "Monthly fee + apps; you bring the traffic"],
            ["Marketplaces (e.g. Shopee, Lazada, Amazon)", "Reaching shoppers already searching", "Commission fees; little customer data; price competition"],
            ["Digital product platforms (e.g. Payhip)", "Ebooks, templates, small courses", "Built for digital, not physical stock"],
            ["All-in-one funnel platforms (e.g. Systeme.io)", "Courses, coaching, digital offers with email", "Less suited to large physical catalogues"],
            ["Social and chat selling", "Small, local, made-to-order", "Manual; hard to scale"],
        ]),
        ("h2", "Fees to compare"),
        ("ul", [
            "Monthly plan price (and what the cheapest plan leaves out).",
            "Transaction fees charged by the platform, on top of payment-processing fees.",
            "Marketplace commission and any advertising you'll need to be seen.",
            "Paid apps or add-ons you'll actually need.",
        ]),
        ("p", "Prices change and vary by country, so compare on each platform's official pricing page. For reference: " + SIO_PLANS_EN + " Payhip has a free plan with a small fee per sale, with paid plans that lower or remove the fee."),
        ("h2", "A simple way to choose"),
        ("ol", [
            "<b>Physical products, building a brand:</b> own store, plus a marketplace for reach if margins allow.",
            "<b>Digital downloads:</b> Payhip or similar: simple, fast delivery.",
            "<b>Courses, coaching, memberships with email marketing:</b> an all-in-one like Systeme.io.",
            "<b>Just testing demand:</b> sell through chat or a simple checkout link before building a store.",
        ]),
        ("tip", "Good product photos sell. If you need help, Fiverr has product photographers and store designers; send them your items or brand guide and check samples first."),
        ("cta", "Try Systeme.io for digital products", SIO),
        ("next", "sell-digital-products"),
    ],
},
zh={
    "title": "要在哪裡賣？Shopify、電商平台、Payhip 還是一站式平台？",
    "desc": "小生意在網路上賣東西的主要方式（自己的商店、電商平台、數位商品平台、社群銷售）、各自的手續費和工作量，以及怎麼選。",
    "blocks": [
        ("p", "「要用哪個電商平台？」要看你賣什麼。實體商品、數位下載和課程的需求都不同；而在亞洲很多地方，電商平台和聊天 App 跟自己的商店一樣重要。"),
        ("warn", NOT_TESTED_ZH),
        ("h2", "主要選擇"),
        ("table", ["選項", "最適合", "代價"], [
            ["自建商店（例如 Shopify）", "實體商品、成長中的品牌", "月費 + 外掛；流量要自己帶"],
            ["電商平台（例如蝦皮、Lazada、Amazon）", "接觸本來就在搜尋的買家", "抽成；客人資料少；價格競爭"],
            ["數位商品平台（例如 Payhip）", "電子書、範本、小型課程", "為數位商品設計，不適合實體庫存"],
            ["一站式漏斗平台（例如 Systeme.io）", "課程、教練、數位方案搭配 email", "不太適合大量實體商品"],
            ["社群和聊天銷售", "小型、在地、接單製作", "手動；難以擴大"],
        ]),
        ("h2", "要比較的費用"),
        ("ul", [
            "每月方案價格（以及最便宜方案少了什麼）。",
            "平台收的交易手續費，另外還有金流手續費。",
            "電商平台的抽成，以及為了被看到可能需要的廣告費。",
            "你真的會用到的付費外掛或附加功能。",
        ]),
        ("p", "價格會變，各國也不同，請到各平台官方價格頁比較。參考：" + SIO_PLANS_ZH + "Payhip 有免費方案，每筆銷售收一點手續費，付費方案可以降低或免除手續費。"),
        ("h2", "簡單的選擇方式"),
        ("ol", [
            "<b>實體商品、經營品牌：</b>自建商店，毛利允許的話再加一個電商平台增加曝光。",
            "<b>數位下載：</b>Payhip 或類似平台：簡單、交付快。",
            "<b>課程、教練、會員，搭配 email 行銷：</b>像 Systeme.io 這樣的一站式平台。",
            "<b>只是測試需求：</b>先用聊天或簡單的結帳連結賣，再決定要不要開店。",
        ]),
        ("tip", "好的商品照片很能賣。需要幫忙的話，Fiverr 上有商品攝影師和商店設計師；把商品或品牌指南寄給他們之前，先看作品。"),
        ("cta", "用 Systeme.io 賣數位商品", SIO),
        ("next", "sell-digital-products"),
    ],
})
