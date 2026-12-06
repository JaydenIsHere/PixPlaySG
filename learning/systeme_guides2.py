"""Batch 2a of the Systeme.io-inspired articles (6 Dec 2026): email marketing and sales funnels.

Same rules as systeme_guides.py: our own structure and voice, merged from several systeme.io/blog posts and updated
for 2026. Systeme.io plan facts from its official pricing page (read 6 Dec 2026); other tools' facts from their own
pricing pages on the same day. Affiliate tools (Systeme.io, Metricool, Fiverr, Epidemic Sound) are mentioned only
where they genuinely fit; every mention is auto-linked with rel="sponsored" and the page shows the disclosure.
Mobile: tables have at most 3 short columns.
"""
from guides import guide

SIO = "https://systeme.io/?sa=sa0288205816a00d0b9029fed9bcbc1ea4490eec72"  # owner's affiliate link, verbatim
SIO_EN = '<a href="/en/tools/systemeio/">our Systeme.io guide</a>'
SIO_ZH = '<a href="/zh/tools/systemeio/">Systeme.io 介紹</a>'

# ---------------------------------------------------------------------------------------------------------------
guide("email-subject-lines-and-copy", None, 7, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "Email subject lines and copy that get opened (and read to the end)",
    "desc": "6 subject-line patterns that work, the preview text most people forget, a simple structure for the email itself, and a prompt to write 20 options in a minute.",
    "blocks": [
        ("p", "Your subject line decides whether an email gets opened. Your first two lines decide whether it gets read. Everything else is detail. Here's how to get both right without sounding like an advert."),
        ("h2", "6 subject-line patterns that work"),
        ("table", ["Pattern", "Example"], [
            ["The specific benefit", "Plan a week of posts in 20 minutes"],
            ["The question they're asking", "Is it worth paying for a scheduler?"],
            ["The number", "3 emails every new shop should send"],
            ["The mistake", "The welcome email mistake I see most"],
            ["The curiosity gap (honest)", "Why we stopped posting every day"],
            ["The plain update", "New: the content calendar template"],
        ]),
        ("tip", "Keep it short enough to read on a phone (roughly 30–50 characters shows in full on most screens). Put the important words first."),
        ("h2", "Don't forget the preview text"),
        ("p", "The preview (pre-header) is the grey line shown after the subject in most inboxes. If you leave it empty, it shows the first words of your email, often \"View in browser\". Use it to finish the thought: subject \"Plan a week of posts in 20 minutes\", preview \"The 3-step method + a free template inside\"."),
        ("h2", "What to avoid"),
        ("ul", [
            "<b>ALL CAPS, lots of !!! and 🔥🔥🔥:</b> they look like spam to people and to filters.",
            "<b>Fake \"Re:\" or \"Fwd:\":</b> it tricks people once, then they stop trusting you.",
            "<b>A subject the email doesn't deliver:</b> opens go up, unsubscribes go up more.",
        ]),
        ("h2", "A simple structure for the email itself"),
        ("ol", [
            "<b>Hook (1–2 lines):</b> the problem or result, in their words.",
            "<b>One idea:</b> explain it simply, with an example.",
            "<b>One action:</b> a single link or a question to reply to.",
            "<b>Sign-off:</b> your name, like a person.",
        ]),
        ("p", "Write like you talk to one reader. Short paragraphs, plain words, one link. If you have three ideas, that's three emails."),
        ("copy", "Prompt: 20 subject lines + preview text", "Here's my email: [paste it]\nMy readers: [who they are]\n\nWrite 20 subject lines (under 50 characters) using a mix of: specific benefit, question, number, mistake, honest curiosity, plain update. For the best 5, add preview text that finishes the thought. No caps, no clickbait, nothing the email doesn't deliver."),
        ("h2", "Test, don't guess"),
        ("p", "Most email tools can A/B test two subject lines: each goes to a small part of your list, and the winner goes to the rest. Kit includes subject-line A/B tests on its paid plans; Systeme.io includes A/B tests too (1 on the free plan, more on paid plans, checked December 2026). Test one change at a time and only judge with a decent-sized list."),
        ("tip", "Not a writer? You can hire an email copywriter on Fiverr for a launch or a welcome sequence, and learn from how they structure it. Check samples and reviews first, like our <a href=\"/en/guides/how-to-find-a-logo-designer-on-fiverr/\">Fiverr hiring checklist</a>."),
        ("check", [
            "My subject line says the benefit in under 50 characters.",
            "I wrote preview text that finishes the thought.",
            "The email has one idea and one link.",
            "The subject line promises only what the email delivers.",
        ]),
        ("next", "email-deliverability"),
    ],
},
zh={
    "title": "會被打開（還會被讀完）的 email 標題和文案",
    "desc": "6 種有效的標題寫法、大部分人忘記的預覽文字、信件本身的簡單結構，以及一分鐘寫出 20 個選項的提示詞。",
    "blocks": [
        ("p", "標題決定信會不會被打開；前兩行決定會不會被讀下去。其他都是細節。這篇教你兩個都做好，又不會像廣告。"),
        ("h2", "6 種有效的標題寫法"),
        ("table", ["寫法", "例子"], [
            ["具體的好處", "20 分鐘排好一週的貼文"],
            ["他心裡的問題", "排程工具值得付費嗎？"],
            ["數字", "每家新開的網店都該寄的 3 封信"],
            ["常見錯誤", "我最常看到的歡迎信錯誤"],
            ["好奇心（但要誠實）", "為什麼我們不再每天發文"],
            ["簡單的更新", "新上架：內容行事曆模板"],
        ]),
        ("tip", "短到手機上看得完（中文大約 15–25 字），重要的字放前面。"),
        ("h2", "不要忘了預覽文字"),
        ("p", "預覽文字（pre-header）是大部分信箱裡、標題後面那行灰色的字。沒填的話，會顯示信件開頭，常常是「在瀏覽器中檢視」。用它把話說完：標題「20 分鐘排好一週的貼文」，預覽「3 步驟方法＋免費模板在裡面」。"),
        ("h2", "要避免的"),
        ("ul", [
            "<b>全部大寫、一堆「!!!」和 🔥🔥🔥：</b>在讀者和過濾器眼中都像垃圾信。",
            "<b>假的「Re:」或「Fwd:」：</b>騙得到一次，之後大家就不信你了。",
            "<b>信裡給不了標題說的東西：</b>開信率上升，取消訂閱上升更多。",
        ]),
        ("h2", "信件本身的簡單結構"),
        ("ol", [
            "<b>開頭（1–2 行）：</b>用他的話講出問題或結果。",
            "<b>一個重點：</b>簡單說明，加一個例子。",
            "<b>一個動作：</b>一個連結，或一個請他回信的問題。",
            "<b>結尾：</b>署名，像一個人。",
        ]),
        ("p", "像在跟一位讀者說話那樣寫：短段落、白話、一個連結。有三個重點，就寫成三封信。"),
        ("copy", "提示詞：20 個標題＋預覽文字", "這是我的信：〔貼上內容〕\n我的讀者：〔他們是誰〕\n\n寫 20 個標題（25 字以內），混合這幾種寫法：具體好處、問題、數字、常見錯誤、誠實的好奇心、簡單更新。最好的 5 個再加上把話說完的預覽文字。不要全大寫、不要標題黨、不要寫信裡沒有的東西。"),
        ("h2", "用測試，不要用猜的"),
        ("p", "大部分 email 工具都能做標題 A/B 測試：兩個標題各寄給一小部分名單，表現好的再寄給其他人。Kit 的付費方案有標題 A/B 測試；Systeme.io 也有 A/B 測試（免費方案 1 個，付費方案更多，2026 年 12 月查詢）。一次只測一個改變，名單夠大再下結論。"),
        ("tip", "不擅長寫？上線或寫歡迎信序列時，可以在 Fiverr 找 email 文案寫手，順便學他們怎麼安排結構。先看作品和評價，參考我們的<a href=\"/zh/guides/how-to-find-a-logo-designer-on-fiverr/\">Fiverr 找人檢查清單</a>。"),
        ("check", [
            "標題在 25 字內說出好處。",
            "我寫了把話說完的預覽文字。",
            "信裡只有一個重點、一個連結。",
            "標題只承諾信裡給得了的東西。",
        ]),
        ("next", "email-deliverability"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("email-deliverability", None, 8, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "Why your emails land in spam, and how to fix it",
    "desc": "Deliverability in plain English: sender authentication (SPF, DKIM, DMARC), bounces, spam complaints, list cleaning, and the habits that keep you in the inbox.",
    "blocks": [
        ("p", "You can write a great email and still have nobody see it, because it went to spam or the Promotions tab. Inbox providers like Gmail and Outlook decide where your email goes based on who you are, how people react to your mail, and how clean your list is."),
        ("h2", "The 3 things inbox providers look at"),
        ("table", ["Signal", "What it means"], [
            ["Identity", "Can they prove the email really comes from your domain?"],
            ["Reputation", "Do people open, reply, or mark you as spam?"],
            ["List quality", "Are you sending to real, willing people, or to dead and bought addresses?"],
        ]),
        ("h2", "1 · Prove who you are: SPF, DKIM, DMARC"),
        ("p", "These are three records you add to your domain's settings (where you bought the domain). Your email tool gives you the exact values to copy."),
        ("ul", [
            "<b>SPF:</b> lists which services may send email for your domain.",
            "<b>DKIM:</b> adds a digital signature so receivers know the email wasn't changed.",
            "<b>DMARC:</b> tells receivers what to do if a message fails those checks.",
        ]),
        ("p", "Since 2024, Gmail and Yahoo require bulk senders to authenticate their mail, offer one-click unsubscribe, and keep spam complaints low (Google's guidance is to stay below 0.3%). Even if you're small, set these up: it's a one-time job that helps every email you send."),
        ("tip", "Send from your own domain (hello@yourbrand.com) rather than a free Gmail or Yahoo address. Free addresses fail these checks when sent through email tools."),
        ("h2", "2 · Protect your reputation"),
        ("ul", [
            "<b>Only email people who opted in.</b> Never buy or scrape lists.",
            "<b>Make unsubscribing easy.</b> A hidden link leads to the spam button instead.",
            "<b>Send consistently.</b> Long silences followed by a big blast look suspicious.",
            "<b>Invite replies.</b> Replies are one of the strongest \"this is wanted\" signals.",
        ]),
        ("h2", "3 · Keep the list clean"),
        ("table", ["Problem", "What to do"], [
            ["Hard bounce (address doesn't exist)", "Remove it right away (most tools do this automatically)"],
            ["Soft bounce (full inbox, server down)", "Retry; remove if it keeps bouncing"],
            ["Subscribers silent for 3–6 months", "Send a \"still want these?\" email, then remove non-responders"],
            ["Spam complaints", "Remove the person and check what triggered it"],
        ]),
        ("p", "A smaller list of people who open beats a big list of ghosts: inbox providers judge you on how the whole list reacts."),
        ("h2", "Content that trips filters"),
        ("ul", [
            "Shouty subject lines, lots of symbols and money talk (\"$$$\", \"FREE!!!\").",
            "One big image with almost no text.",
            "Link shorteners and many links to different domains.",
            "Attachments: link to a download page instead.",
        ]),
        ("warn", "Email laws apply based on where your subscribers live, not where you are. The safe baseline: clear consent, a real sender name and address, and a working unsubscribe in every marketing email."),
        ("p", "Most email tools handle the technical parts (unsubscribe links, bounce handling) for you. Systeme.io, for example, includes unlimited email sending on every plan, even the free one (checked December 2026), so you won't be tempted to cram everything into one rare blast. More in " + SIO_EN + "."),
        ("check", [
            "I send from my own domain.",
            "SPF, DKIM and DMARC are set up (my email tool's setup page shows them verified).",
            "Every email has a clear unsubscribe link.",
            "I removed hard bounces and plan a re-engagement email for silent subscribers.",
            "I send on a regular schedule.",
        ]),
        ("next", "email-marketing-metrics"),
    ],
},
zh={
    "title": "為什麼你的信會進垃圾信件匣，以及怎麼解決",
    "desc": "白話說明送達率：寄件人驗證（SPF、DKIM、DMARC）、退信、垃圾信檢舉、清理名單，以及讓你留在收件匣的好習慣。",
    "blocks": [
        ("p", "信寫得再好，也可能沒人看到，因為它進了垃圾信件匣或「促銷內容」分頁。Gmail、Outlook 這些信箱業者，是根據你是誰、大家對你的信有什麼反應、名單乾不乾淨，來決定信要放哪裡。"),
        ("h2", "信箱業者看的 3 件事"),
        ("table", ["訊號", "意思"], [
            ["身分", "能不能證明這封信真的來自你的網域？"],
            ["信譽", "大家會開信、回信，還是檢舉你是垃圾信？"],
            ["名單品質", "寄給真正願意收的人，還是失效、買來的地址？"],
        ]),
        ("h2", "1 · 證明你是誰：SPF、DKIM、DMARC"),
        ("p", "這是三筆要加到網域設定裡的紀錄（在你買網域的地方設定）。你的 email 工具會給你要複製的數值。"),
        ("ul", [
            "<b>SPF：</b>列出哪些服務可以用你的網域寄信。",
            "<b>DKIM：</b>加上數位簽章，讓收件方知道信沒被改過。",
            "<b>DMARC：</b>告訴收件方，信沒通過檢查時要怎麼處理。",
        ]),
        ("p", "從 2024 年起，Gmail 和 Yahoo 要求大量寄信者做寄件人驗證、提供一鍵取消訂閱，並讓垃圾信檢舉率保持很低（Google 的建議是低於 0.3%）。就算你的規模很小也要設定：做一次，之後每封信都受益。"),
        ("tip", "用自己的網域寄信（hello@你的品牌.com），不要用免費的 Gmail 或 Yahoo 地址。透過 email 工具寄送時，免費地址會過不了這些檢查。"),
        ("h2", "2 · 保護你的信譽"),
        ("ul", [
            "<b>只寄給主動訂閱的人。</b>不要買名單，也不要抓別人的名單。",
            "<b>取消訂閱要很容易。</b>藏起來的話，大家會直接按檢舉。",
            "<b>固定寄信。</b>很久沒寄、突然一次大量寄出，看起來很可疑。",
            "<b>邀請大家回信。</b>回信是「這是大家想收的信」最強的訊號之一。",
        ]),
        ("h2", "3 · 保持名單乾淨"),
        ("table", ["問題", "怎麼處理"], [
            ["硬退信（地址不存在）", "馬上移除（大部分工具會自動處理）"],
            ["軟退信（信箱滿了、伺服器故障）", "再試；一直退就移除"],
            ["3–6 個月沒互動的訂閱者", "寄一封「還想收嗎？」，沒回應就移除"],
            ["垃圾信檢舉", "移除對方，檢查是什麼引起的"],
        ]),
        ("p", "一份會開信的小名單，勝過一大份沒反應的名單：信箱業者是看整份名單的反應來評斷你。"),
        ("h2", "容易觸發過濾器的內容"),
        ("ul", [
            "很吵的標題、一堆符號和錢（「$$$」「免費!!!」）。",
            "一張大圖、幾乎沒有文字。",
            "短網址，或連到很多不同網域的連結。",
            "附件：改成連到下載頁。",
        ]),
        ("warn", "Email 法規是看訂閱者住在哪裡，不是看你在哪裡。安全的底線：清楚的同意、真實的寄件人名稱和地址，每封行銷信都有能用的取消訂閱連結。"),
        ("p", "大部分 email 工具會幫你處理技術部分（取消訂閱連結、退信處理）。例如 Systeme.io 每個方案、包括免費方案都可以無限寄信（2026 年 12 月查詢），你就不會想把所有內容塞進一次久久才寄的大量信件。詳情看" + SIO_ZH + "。"),
        ("check", [
            "我用自己的網域寄信。",
            "SPF、DKIM、DMARC 都設定好了（email 工具的設定頁顯示已驗證）。",
            "每封信都有清楚的取消訂閱連結。",
            "我移除了硬退信，也安排了一封給沉默訂閱者的喚回信。",
            "我固定時間寄信。",
        ]),
        ("next", "email-marketing-metrics"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("email-marketing-metrics", None, 6, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "Email marketing numbers that matter (and the ones that mislead you)",
    "desc": "Open rate, click rate, unsubscribes, bounces, list growth and revenue per subscriber: what each means, why open rates are less reliable now, and a 10-minute monthly check.",
    "blocks": [
        ("p", "Email tools show you a dozen numbers. Four or five tell you almost everything. The trick is knowing which one to fix first."),
        ("h2", "The numbers, in the order people go through them"),
        ("table", ["Number", "What it tells you"], [
            ["Delivery / bounce rate", "Did the email arrive at all?"],
            ["Open rate", "Did the subject line and sender name earn attention?"],
            ["Click rate", "Did the content make people want the next step?"],
            ["Unsubscribe rate", "Is the content still what they signed up for?"],
            ["Spam complaints", "Did people feel they never asked for this?"],
            ["List growth", "Are more people joining than leaving?"],
            ["Revenue per subscriber", "What the list is worth, if you sell or recommend"],
        ]),
        ("h2", "Why open rates are fuzzy now"),
        ("p", "Since Apple's Mail Privacy Protection (2021), many Apple Mail users' emails are counted as \"opened\" automatically. So open rates look higher than reality, and they're no longer good for judging small changes. Use them as a rough trend; trust clicks and replies more."),
        ("h2", "Compare with yourself, not with \"industry averages\""),
        ("p", "Averages mix huge retailers with tiny newsletters. Your own last 10 emails are the real benchmark. Note each email's click rate in a simple sheet and look for patterns: which topics, subject styles and days do best?"),
        ("h2", "What to fix first"),
        ("table", ["If this is low…", "Look at"], [
            ["Delivery", "Authentication and list cleaning (see our deliverability guide)"],
            ["Clicks", "One clear link, earlier in the email; a stronger reason to click"],
            ["Growth", "Your freebie and sign-up page, and how often you share them"],
        ]),
        ("p", "And if unsubscribes jump after one email, read it again: did it promise one thing and deliver another, or sell too hard?"),
        ("h2", "Connect email to the rest of your marketing"),
        ("p", "Email numbers make more sense next to your social numbers: which posts send people to your sign-up page? A scheduler with analytics like Metricool shows your best posts and times across platforms in one place, and you can test a paid plan with our code:"),
        ("promo", "metricool"),
        ("h2", "Your 10-minute monthly check"),
        ("check", [
            "Note this month's subscribers joined and left.",
            "List the 3 emails with the highest click rate. What do they share?",
            "Check bounces and spam complaints; clean if needed.",
            "Check which social posts drove the most sign-ups.",
            "Pick ONE thing to try next month.",
        ]),
        ("next", "email-segmentation"),
    ],
},
zh={
    "title": "Email 行銷真正重要的數字（以及會誤導你的數字）",
    "desc": "開信率、點擊率、取消訂閱、退信、名單成長、每位訂閱者的營收：各代表什麼、為什麼開信率現在不太準，以及每月 10 分鐘的檢查。",
    "blocks": [
        ("p", "Email 工具會給你十幾個數字，其中四五個就幾乎說明了一切。重點是知道先修哪一個。"),
        ("h2", "依讀者經過的順序看數字"),
        ("table", ["數字", "告訴你什麼"], [
            ["送達率／退信率", "信到底有沒有送到？"],
            ["開信率", "標題和寄件人名稱有沒有吸引注意？"],
            ["點擊率", "內容有沒有讓人想走下一步？"],
            ["取消訂閱率", "內容還是他當初訂閱想要的嗎？"],
            ["垃圾信檢舉", "大家是不是覺得自己從沒要過這些信？"],
            ["名單成長", "加入的人比離開的多嗎？"],
            ["每位訂閱者的營收", "如果你有賣東西或推薦，名單值多少"],
        ]),
        ("h2", "為什麼開信率現在很模糊"),
        ("p", "自從 Apple 推出「郵件隱私保護」（2021 年），很多 Apple Mail 使用者的信會自動被算成「已開啟」。所以開信率看起來比實際高，也不適合拿來判斷小改變。把它當成大概的趨勢就好，點擊和回信比較可信。"),
        ("h2", "跟自己比，不要跟「產業平均」比"),
        ("p", "平均值把大型零售商和小小的電子報混在一起。你自己最近 10 封信才是真正的標準。在簡單的試算表記下每封信的點擊率，找出規律：哪些主題、標題寫法、哪幾天表現最好？"),
        ("h2", "先修什麼"),
        ("table", ["如果這個太低…", "要看"], [
            ["送達", "寄件人驗證和清理名單（看我們的送達率教學）"],
            ["點擊", "一個清楚的連結、放前面一點；更強的點擊理由"],
            ["成長", "你的免費資源和訂閱頁，以及多常分享"],
        ]),
        ("p", "如果某一封寄出後取消訂閱突然變多，再讀一次：是不是承諾一件事卻給了另一件，或推銷太用力？"),
        ("h2", "把 email 和其他行銷連起來看"),
        ("p", "Email 數字放在社群數字旁邊看更有意義：哪些貼文把人帶到你的訂閱頁？像 Metricool 這種有數據分析的排程工具，可以在同一個地方看到各平台表現最好的貼文和時段。用我們的優惠碼可以試用付費方案："),
        ("promo", "metricool"),
        ("h2", "每月 10 分鐘檢查"),
        ("check", [
            "記下這個月加入和離開的訂閱人數。",
            "列出點擊率最高的 3 封信，它們有什麼共同點？",
            "檢查退信和垃圾信檢舉，需要就清理。",
            "看哪些社群貼文帶來最多訂閱。",
            "選「一件事」下個月試試看。",
        ]),
        ("next", "email-segmentation"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("email-segmentation", None, 7, "2026-12-06", kind="email", mission="autopilot",
en={
    "title": "Email segmentation and lead nurturing: send the right email to the right people",
    "desc": "Why one email to everyone stops working, 5 easy ways to segment a small list, how tags and automations do it for you, and a simple nurture sequence for new leads.",
    "blocks": [
        ("p", "A café owner and a fitness coach both joined your list. Sending them the same email every week means it's always a bit wrong for one of them. Segmentation simply means grouping subscribers so each group gets emails that fit."),
        ("h2", "5 easy ways to segment a small list"),
        ("table", ["Segment by", "How you know", "Example email"], [
            ["What they downloaded", "Which freebie form they used", "Follow-up tips for that freebie"],
            ["What they clicked", "Link clicks tagged automatically", "More on the topic they clicked"],
            ["Customer or not", "Purchase in your checkout", "How-to tips vs. an offer"],
            ["How engaged", "Opens/clicks in the last 90 days", "A re-engagement email"],
            ["What they told you", "A one-question survey or reply", "Content for their business type"],
        ]),
        ("tip", "Start with just two segments: \"customers\" and \"not yet\". It's the single most useful split, and it stops you selling something to people who already bought it."),
        ("h2", "Tags and automations do the work"),
        ("p", "In most email tools you add a <b>tag</b> when someone does something (joins via a form, clicks a link, buys) and an <b>automation</b> reacts to it (sends a sequence, moves them to a list). Set it up once and it runs forever."),
        ("p", "Check your plan's limits before you design something complex. On Systeme.io's free plan, for example, tags, automation rules and email campaigns are limited to 1 each; the $17/month Startup plan raises these to 10 (checked December 2026). Kit's free plan includes tagging and segmentation, with automations on paid plans."),
        ("h2", "Lead nurturing: a simple sequence"),
        ("p", "Nurturing means helping new subscribers until they're ready to buy, instead of pitching on day one. A simple 2-week nurture for people who downloaded a freebie:"),
        ("ol", [
            "<b>Day 0:</b> deliver the freebie (the welcome email).",
            "<b>Day 2:</b> one tip to get more from it.",
            "<b>Day 5:</b> a short story or example of the result.",
            "<b>Day 8:</b> answer the most common objection.",
            "<b>Day 11:</b> your offer or recommendation, clearly explained.",
            "<b>Day 14:</b> a reminder, then move them to your regular newsletter.",
        ]),
        ("p", "Write the drafts quickly with our <a href=\"/en/guides/welcome-email-sequence-with-ai/\">AI welcome-sequence prompt</a>, then edit."),
        ("warn", "Don't segment by sensitive personal details (health, religion, finances) unless you truly need them and the law allows it. Behaviour (what people clicked or bought) is usually all you need."),
        ("check", [
            "Every sign-up form adds a tag for what they downloaded.",
            "Buyers are tagged as customers automatically.",
            "I have one nurture sequence for my main freebie.",
            "I checked my plan's limits for tags and automations.",
        ]),
        ("next", "email-marketing-metrics"),
    ],
},
zh={
    "title": "Email 分眾和名單培養：把對的信寄給對的人",
    "desc": "為什麼一封信寄給所有人會失效、小名單的 5 種簡單分眾方法、標籤和自動化怎麼幫你做，以及給新名單的簡單培養序列。",
    "blocks": [
        ("p", "一位咖啡廳老闆和一位健身教練都訂閱了你。每週寄同一封信給他們，總有一個人覺得不太對。分眾其實就是：把訂閱者分組，讓每一組收到適合的信。"),
        ("h2", "小名單的 5 種簡單分眾方法"),
        ("table", ["依什麼分", "怎麼知道", "寄什麼"], [
            ["下載了什麼", "他用了哪個免費資源的表單", "那份資源的後續技巧"],
            ["點了什麼", "點連結時自動貼標籤", "更多他點過的主題"],
            ["是不是客人", "在你的結帳頁買過", "使用技巧 vs 優惠"],
            ["互動程度", "最近 90 天的開信、點擊", "喚回信"],
            ["他告訴你的", "一題問卷或回信", "符合他行業的內容"],
        ]),
        ("tip", "先只分兩組：「客人」和「還不是客人」。這是最有用的一種分法，也能避免你對已經買過的人再推銷一次。"),
        ("h2", "讓標籤和自動化來做"),
        ("p", "大部分 email 工具裡，有人做了某件事（從表單加入、點連結、購買）就加上一個<b>標籤</b>，再由<b>自動化</b>做出反應（寄一組序列、移到某份名單）。設定一次，就會一直跑。"),
        ("p", "設計複雜的流程前，先看方案限制。例如 Systeme.io 免費方案的標籤、自動化規則、email 活動各只有 1 個；每月 17 美元的 Startup 方案提高到 10 個（2026 年 12 月查詢）。Kit 的免費方案有標籤和分眾，自動化要付費方案。"),
        ("h2", "名單培養：一組簡單的序列"),
        ("p", "培養（nurturing）就是先幫新訂閱者，等他準備好再買，而不是第一天就推銷。給下載免費資源的人、兩週的簡單培養序列："),
        ("ol", [
            "<b>第 0 天：</b>送上免費資源（歡迎信）。",
            "<b>第 2 天：</b>一個讓資源更好用的技巧。",
            "<b>第 5 天：</b>一個成果的小故事或例子。",
            "<b>第 8 天：</b>回答最常見的疑慮。",
            "<b>第 11 天：</b>你的方案或推薦，清楚說明。",
            "<b>第 14 天：</b>提醒一次，然後移到你的固定電子報。",
        ]),
        ("p", "用我們的<a href=\"/zh/guides/welcome-email-sequence-with-ai/\">AI 歡迎信提示詞</a>快速寫草稿，再自己修改。"),
        ("warn", "除非真的需要、法規也允許，不要用敏感個資分眾（健康、宗教、財務）。通常行為（點了什麼、買了什麼）就夠了。"),
        ("check", [
            "每個訂閱表單都會依下載內容加上標籤。",
            "買過的人自動被標成客人。",
            "我的主要免費資源有一組培養序列。",
            "我確認過方案的標籤和自動化限制。",
        ]),
        ("next", "email-marketing-metrics"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("emails-for-online-shops", None, 7, "2026-12-06", kind="email", mission="sales",
en={
    "title": "The emails every small online shop should automate",
    "desc": "Welcome, abandoned cart, order confirmation, shipping, review request and win-back: what each one does, when to send it, and what to put in it.",
    "blocks": [
        ("p", "A shop's best emails aren't newsletters. They're the automatic ones that react to what a customer just did. Set up these six once, and they work every day without you."),
        ("h2", "The 6 automatic emails"),
        ("table", ["Email", "Sent when", "Its job"], [
            ["Welcome", "Someone subscribes", "Introduce the shop; maybe a first-order code"],
            ["Abandoned cart", "Checkout started, not finished", "Remind them; answer doubts"],
            ["Order confirmation", "They pay", "Reassure: what, how much, when"],
            ["Shipping / download", "Order sent or ready", "Tracking link or download link"],
            ["Review request", "A week or two after delivery", "Ask for a review or photo"],
            ["Win-back", "No order in a few months", "Something new, or a reason to return"],
        ]),
        ("h2", "Abandoned cart emails, done politely"),
        ("p", "People leave checkouts for normal reasons: interrupted, unsure about shipping, comparing prices. A short series often brings some back:"),
        ("ol", [
            "<b>After about 1 hour:</b> \"You left something behind\" with a photo and a button back to the cart.",
            "<b>After about 1 day:</b> answer common doubts: shipping time, returns, sizes, how to use it.",
            "<b>After 2–3 days (optional):</b> a small incentive, if your margins allow. Don't do this every time, or customers learn to wait.",
        ]),
        ("warn", "You can usually only send cart reminders to people who gave their email and agreed to receive messages, depending on local law. Your shop platform's settings handle this; check them."),
        ("h2", "Transactional emails are marketing too"),
        ("p", "Order confirmations get opened almost every time. Keep the essentials first (order details, delivery date, support contact), then add one helpful extra: how-to tips, a care guide, or a link to your community. Don't turn them into ads."),
        ("h2", "Which tools do this"),
        ("ul", [
            "<b>Digital products:</b> Payhip (we use it) sends download emails automatically and has its own email marketing features.",
            "<b>Physical and digital together:</b> all-in-one platforms like Systeme.io include physical products, shipping and inventory management, coupon codes and email automations; the free plan has limited coupons and automations (checked December 2026).",
            "<b>Bigger shops:</b> dedicated shop platforms with email apps built for ecommerce.",
        ]),
        ("tip", "Good product photos and short videos do a lot of the selling inside these emails. If you need help, product photographers and video editors on Fiverr can work from items you post to them or footage you shoot."),
        ("check", [
            "Welcome email is live.",
            "Abandoned-cart reminder (at least one) is on.",
            "Order confirmation shows details, delivery date and support contact.",
            "Review request goes out after delivery.",
            "I have a win-back email for customers who haven't returned in a few months.",
        ]),
        ("next", "upsell-downsell-cross-sell"),
    ],
},
zh={
    "title": "小網店都該設定的自動 email",
    "desc": "歡迎信、購物車提醒、訂單確認、出貨通知、邀請評價、喚回信：每一封的作用、什麼時候寄、要寫什麼。",
    "blocks": [
        ("p", "網店最好用的信不是電子報，而是對客人剛做的事自動做出反應的信。這六封設定一次，每天都會自己工作。"),
        ("h2", "6 封自動信"),
        ("table", ["信件", "什麼時候寄", "任務"], [
            ["歡迎信", "有人訂閱", "介紹商店；可以附首購優惠碼"],
            ["購物車提醒", "開始結帳但沒完成", "提醒他、回答疑慮"],
            ["訂單確認", "付款完成", "讓他安心：買了什麼、多少錢、何時到"],
            ["出貨／下載通知", "已出貨或可以下載", "追蹤連結或下載連結"],
            ["邀請評價", "收到後一兩週", "請他留評價或照片"],
            ["喚回信", "幾個月沒下單", "新商品，或回來的理由"],
        ]),
        ("h2", "有禮貌地寄購物車提醒"),
        ("p", "大家離開結帳頁的原因都很普通：被打斷、不確定運費、在比價。一組短短的提醒常常能找回一些人："),
        ("ol", [
            "<b>大約 1 小時後：</b>「你忘了東西」，附商品照片和回到購物車的按鈕。",
            "<b>大約 1 天後：</b>回答常見疑慮：出貨時間、退貨、尺寸、怎麼用。",
            "<b>2–3 天後（可選）：</b>小小的優惠，前提是利潤允許。不要每次都給，不然客人會學會等。",
        ]),
        ("warn", "依各地法規，通常只能寄購物車提醒給留了 email 並同意收訊息的人。商店平台的設定會處理這件事，記得確認。"),
        ("h2", "交易通知信也是行銷"),
        ("p", "訂單確認信幾乎每次都會被打開。先放重要資訊（訂單內容、送達日期、客服聯絡方式），再加一個有用的東西：使用技巧、保養說明，或你的社群連結。不要把它變成廣告。"),
        ("h2", "哪些工具做得到"),
        ("ul", [
            "<b>數位商品：</b>Payhip（我們在用）會自動寄下載信，也有自己的 email 行銷功能。",
            "<b>實體和數位一起賣：</b>Systeme.io 這類一站式平台有實體商品、出貨和庫存管理、優惠碼和 email 自動化；免費方案的優惠碼和自動化數量有限（2026 年 12 月查詢）。",
            "<b>規模比較大的商店：</b>專門的電商平台，加上為電商設計的 email App。",
        ]),
        ("tip", "好的商品照和短影片在這些信裡很能幫你賣東西。需要幫忙的話，Fiverr 上的商品攝影師和剪輯師可以用你寄過去的商品或你拍的素材來做。"),
        ("check", [
            "歡迎信已經上線。",
            "購物車提醒（至少一封）已經開啟。",
            "訂單確認信有內容、送達日期和客服聯絡方式。",
            "收到商品後會寄出邀請評價。",
            "我有一封給幾個月沒回來的客人的喚回信。",
        ]),
        ("next", "upsell-downsell-cross-sell"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("build-your-first-sales-funnel", None, 9, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Build your first sales funnel in a weekend (step by step)",
    "desc": "A beginner funnel with 4 pieces: freebie, sign-up page, email sequence and offer page. What to build on Saturday, what to build on Sunday, and how to test it.",
    "blocks": [
        ("p", "If you've read <a href=\"/en/guides/what-is-a-sales-funnel/\">what a sales funnel is</a>, this is the build. One weekend, four pieces, no code. It works whether you sell your own product, a service, or recommend an affiliate tool."),
        ("h2", "The 4 pieces"),
        ("table", ["Piece", "What it is", "Time"], [
            ["Freebie", "A checklist, template or mini-guide", "2–3 hours"],
            ["Sign-up page", "One screen: headline, bullets, form", "1 hour"],
            ["Email sequence", "5 emails that help, then recommend", "2–3 hours"],
            ["Offer page", "Your sales page, booking page or a recommendation page", "2–3 hours"],
        ]),
        ("h2", "Saturday morning · Decide the offer first"),
        ("p", "Work backwards. What do you want people to buy or book at the end? Your freebie should solve a small part of the same problem. If you sell a content-planning course, the freebie is a one-week planning template, not a list of \"10 marketing tips\"."),
        ("h2", "Saturday afternoon · Make the freebie and sign-up page"),
        ("ol", [
            "Make the freebie in Canva or Google Docs. Keep it short and useful.",
            "Build the sign-up page with your funnel or email tool (headline, 3 bullets, name + email, one button).",
            "Add a thank-you page that tells them to check their inbox, and optionally mentions your offer.",
        ]),
        ("p", "Need the copy? Use the prompt in <a href=\"/en/guides/landing-page-with-ai/\">building a landing page with AI</a>."),
        ("h2", "Sunday morning · Write and automate the emails"),
        ("p", "Draft 5 emails with <a href=\"/en/guides/welcome-email-sequence-with-ai/\">our welcome-sequence prompt</a>, edit them out loud, and set them to send on days 0, 1, 3, 5 and 7 after sign-up."),
        ("h2", "Sunday afternoon · Build the offer page and test"),
        ("ul", [
            "<b>Own product:</b> a sales page with checkout (see <a href=\"/en/guides/sales-page-structure/\">sales page structure</a>).",
            "<b>Service:</b> a page with what you do, for whom, proof and a booking button.",
            "<b>Affiliate tool:</b> a short review or how-to page with your link and disclosure.",
        ]),
        ("check", [
            "I signed up with a second email address and received the freebie.",
            "All 5 emails arrived on schedule (shorten delays to minutes for testing, then change back).",
            "Every link works on a phone.",
            "The checkout or booking works (use test mode if your payment tool has one).",
        ]),
        ("h2", "Where to build it"),
        ("p", "You can join separate tools (page builder + email tool + checkout), but beginners usually go faster with one platform. Systeme.io's free plan covers this whole weekend build: 3 funnels with up to 15 steps, sign-up pages, 1 email campaign and automation rule, and checkout with 0% Systeme.io transaction fees (checked December 2026)."),
        ("cta", "Build your funnel free on Systeme.io", SIO),
        ("tip", "Need a logo or brand look for the pages first? Fiverr Logo Maker gives you quick options, or follow our <a href=\"/en/guides/wf-2-brand-look/\">brand look guide</a>."),
        ("h2", "After launch: one fix at a time"),
        ("p", "Send traffic for two to four weeks, then look at the biggest drop-off: few visitors (share more), few sign-ups (sharpen the page), few clicks in emails (clearer link), few sales (strengthen the offer page). Fix one, wait, repeat."),
        ("next", "landing-vs-sales-vs-squeeze-page"),
    ],
},
zh={
    "title": "一個週末做出你的第一個銷售漏斗（一步一步）",
    "desc": "新手漏斗只要 4 塊：免費資源、訂閱頁、email 序列、方案頁。星期六做什麼、星期天做什麼，以及怎麼測試。",
    "blocks": [
        ("p", "如果你看過<a href=\"/zh/guides/what-is-a-sales-funnel/\">銷售漏斗是什麼</a>，這篇就是實作。一個週末、四塊、不用寫程式。不管你賣自己的產品、服務，還是推薦聯盟工具都適用。"),
        ("h2", "4 塊"),
        ("table", ["項目", "是什麼", "時間"], [
            ["免費資源", "檢查清單、模板或小指南", "2–3 小時"],
            ["訂閱頁", "一個畫面：標題、重點、表單", "1 小時"],
            ["Email 序列", "5 封信：先幫忙，再推薦", "2–3 小時"],
            ["方案頁", "銷售頁、預約頁，或推薦頁", "2–3 小時"],
        ]),
        ("h2", "星期六上午 · 先決定要賣什麼"),
        ("p", "倒著做。最後你希望大家買什麼、預約什麼？免費資源要解決同一個問題裡的一小塊。如果你賣內容規劃課，免費資源就是「一週規劃模板」，而不是「10 個行銷技巧」。"),
        ("h2", "星期六下午 · 做免費資源和訂閱頁"),
        ("ol", [
            "用 Canva 或 Google 文件做免費資源，短而實用。",
            "用漏斗工具或 email 工具做訂閱頁（標題、3 個重點、名字＋email、一個按鈕）。",
            "加一個感謝頁，請他去收信，也可以順便提到你的方案。",
        ]),
        ("p", "需要文案？用<a href=\"/zh/guides/landing-page-with-ai/\">用 AI 做登陸頁</a>裡的提示詞。"),
        ("h2", "星期天上午 · 寫 email 並設定自動化"),
        ("p", "用<a href=\"/zh/guides/welcome-email-sequence-with-ai/\">歡迎信序列提示詞</a>寫 5 封草稿、唸出來修改，設定在訂閱後第 0、1、3、5、7 天寄出。"),
        ("h2", "星期天下午 · 做方案頁並測試"),
        ("ul", [
            "<b>自己的產品：</b>有結帳的銷售頁（看<a href=\"/zh/guides/sales-page-structure/\">銷售頁結構</a>）。",
            "<b>服務：</b>一頁寫你做什麼、給誰、證明，加上預約按鈕。",
            "<b>聯盟工具：</b>一篇短評或教學頁，附上連結和揭露。",
        ]),
        ("check", [
            "我用另一個 email 訂閱，收到了免費資源。",
            "5 封信都準時寄到（測試時把間隔改成幾分鐘，測完再改回來）。",
            "每個連結在手機上都能用。",
            "結帳或預約可以用（金流工具有測試模式就用它）。",
        ]),
        ("h2", "在哪裡做"),
        ("p", "你可以把分開的工具串起來（頁面工具＋email 工具＋結帳），但新手用一個平台通常比較快。Systeme.io 的免費方案就能完成這整個週末的實作：3 個漏斗、每個最多 15 個步驟、訂閱頁、1 個 email 活動和自動化規則，以及 Systeme.io 不抽手續費的結帳（2026 年 12 月查詢）。"),
        ("cta", "在 Systeme.io 免費做漏斗", SIO),
        ("tip", "頁面需要先有 Logo 或品牌視覺？Fiverr Logo Maker 可以很快給你幾個選項，或照著我們的<a href=\"/zh/guides/wf-2-brand-look/\">品牌視覺教學</a>做。"),
        ("h2", "上線之後：一次修一個地方"),
        ("p", "導流兩到四週，再看流失最多的地方：訪客少（多分享）、訂閱少（把頁面寫得更具體）、信裡點擊少（連結更清楚）、成交少（加強方案頁）。修一個、等一下、再重複。"),
        ("next", "landing-vs-sales-vs-squeeze-page"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("landing-vs-sales-vs-squeeze-page", None, 5, "2026-12-06", kind="funnels", mission="site",
en={
    "title": "Landing page vs sales page vs squeeze page: which one do you need?",
    "desc": "Three page types that get mixed up all the time: what each is for, how long it should be, what goes on it, and how they fit together in a funnel.",
    "blocks": [
        ("p", "These terms get used loosely, which makes building pages confusing. Here's the simple version: every squeeze page and sales page is a kind of landing page, but each has a different job."),
        ("h2", "Side by side"),
        ("table", ["", "Squeeze page", "Sales page"], [
            ["Goal", "Get an email address", "Get a purchase"],
            ["Offer", "Something free", "Something paid"],
            ["Length", "One screen", "Long enough to answer every doubt"],
            ["Main parts", "Headline, 3 bullets, form", "Problem, solution, proof, price, FAQ, guarantee"],
            ["Traffic", "Social posts, bio link", "Your emails, warm visitors"],
        ]),
        ("p", "A <b>landing page</b> is the umbrella term: any standalone page built for one campaign and one action (register for a webinar, start a trial, book a call). It usually has no site menu, so the only path is the button."),
        ("h2", "How long should it be?"),
        ("p", "Match length to commitment. Asking for an email needs one screen. Asking for $500 needs a lot of reassurance. A cold visitor needs more explaining than someone who has read your emails for a month."),
        ("h2", "How they fit together"),
        ("ol", [
            "Post on social → <b>squeeze page</b> (free checklist).",
            "Thank-you page → welcome emails.",
            "Emails → <b>sales page</b> (your product) or a <b>landing page</b> (book a call, join a webinar).",
        ]),
        ("h2", "Quick rules for all three"),
        ("ul", [
            "One page, one goal, one button (repeated if the page is long).",
            "The headline names the result, not your product's name.",
            "Mobile first: most visitors arrive from their phone.",
            "Real proof only: no invented testimonials or numbers.",
        ]),
        ("p", "Page builders in email tools handle squeeze pages well; all-in-one platforms like Systeme.io handle all three types plus checkout in one account. If you'd rather not write the copy yourself, Fiverr has landing-page copywriters and designers: compare samples and reviews before you hire."),
        ("next", "sales-page-structure"),
    ],
},
zh={
    "title": "登陸頁、銷售頁、名單收集頁：你需要哪一種？",
    "desc": "三種常常被搞混的頁面：各自做什麼、要多長、放什麼，以及在漏斗裡怎麼組合。",
    "blocks": [
        ("p", "這幾個名詞常被混著用，做頁面的時候就容易混亂。簡單版本是：名單收集頁和銷售頁都是登陸頁的一種，只是任務不同。"),
        ("h2", "放在一起比"),
        ("table", ["", "名單收集頁", "銷售頁"], [
            ["目的", "拿到一個 email", "成交"],
            ["提供", "免費的東西", "付費的東西"],
            ["長度", "一個畫面", "長到回答所有疑慮"],
            ["主要內容", "標題、3 個重點、表單", "問題、解法、證明、價格、FAQ、保證"],
            ["流量來源", "社群貼文、簡介連結", "你的 email、已經認識你的訪客"],
        ]),
        ("p", "<b>登陸頁</b>是總稱：任何為一個活動、一個動作做的獨立頁面（報名講座、開始試用、預約通話）。通常沒有網站選單，唯一的路就是按鈕。"),
        ("h2", "要多長？"),
        ("p", "長度跟承諾成正比。要一個 email，一個畫面就夠；要 500 美元，就要很多讓人安心的內容。第一次來的訪客，要解釋的比讀了你一個月信的人多。"),
        ("h2", "怎麼組合"),
        ("ol", [
            "社群貼文 → <b>名單收集頁</b>（免費檢查清單）。",
            "感謝頁 → 歡迎信。",
            "Email → <b>銷售頁</b>（你的產品）或<b>登陸頁</b>（預約通話、報名講座）。",
        ]),
        ("h2", "三種都適用的規則"),
        ("ul", [
            "一頁、一個目的、一個按鈕（頁面長就重複放）。",
            "標題講結果，不是講產品名稱。",
            "手機優先：大部分訪客是用手機來的。",
            "只用真的證明：不要編造評價或數字。",
        ]),
        ("p", "Email 工具內建的頁面工具做名單收集頁很夠用；Systeme.io 這類一站式平台，一個帳號就能做三種頁面加結帳。不想自己寫文案的話，Fiverr 上有登陸頁文案和設計師：雇用前先比較作品和評價。"),
        ("next", "sales-page-structure"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
PROMPT_SALES_EN = """Help me write a sales page. Ask me questions first if anything below is missing.

Product: [what it is, format, price]
For: [who, and what they've already tried]
Result: [what changes for them]
Their objections: [price / time / "will it work for me?" / others]
Proof I can honestly use: [testimonials, numbers, credentials, or "none yet"]
Guarantee: [refund terms, or none]

Write the page in this order: headline, subheadline, the problem (in their words), why usual fixes fail, the solution, what's inside, who it's for / not for, proof, price and what's included, guarantee, FAQ (5 questions), final call to action.
Plain words. Don't invent testimonials, numbers, scarcity or deadlines."""

PROMPT_SALES_ZH = """幫我寫一個銷售頁。下面有缺的資訊，先問我。

產品：〔是什麼、形式、價格〕
給誰：〔誰，以及他們已經試過什麼〕
結果：〔他們會有什麼改變〕
他們的疑慮：〔價格／時間／「對我有用嗎？」／其他〕
我可以誠實使用的證明：〔評價、數字、資歷，或「還沒有」〕
保證：〔退款條件，或沒有〕

照這個順序寫：標題、副標題、問題（用他們的話）、為什麼常見方法沒用、解法、內容有什麼、適合誰／不適合誰、證明、價格和包含內容、保證、FAQ（5 題）、最後的行動呼籲。
用白話。不要編造評價、數字、限量或截止日期。"""

guide("sales-page-structure", None, 8, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Sales page structure: the 11 sections, in order (with an AI prompt)",
    "desc": "The order that walks a reader from \"is this for me?\" to \"yes\", what goes in each section, how long it should be, and a prompt to draft it from your real details.",
    "blocks": [
        ("p", "A sales page is a conversation written down. It answers the reader's questions in the order they ask them. Get the order right and the page feels helpful rather than pushy."),
        ("h2", "The 11 sections"),
        ("ol", [
            "<b>Headline:</b> the result they want, in their words.",
            "<b>Subheadline:</b> who it's for and how it works, in one line.",
            "<b>The problem:</b> describe their situation so well they think \"that's me\".",
            "<b>Why usual fixes fail:</b> what they've tried and why it didn't work.",
            "<b>The solution:</b> your product, introduced as the better way.",
            "<b>What's inside:</b> modules, features or deliverables, each with its benefit.",
            "<b>Who it's for / not for:</b> honesty here builds trust and cuts refunds.",
            "<b>Proof:</b> testimonials, results, screenshots, your credentials. Real only.",
            "<b>Price and what's included:</b> clear, with any payment options.",
            "<b>Guarantee:</b> your refund terms, stated simply.",
            "<b>FAQ + final call to action:</b> answer the last doubts, then the button.",
        ]),
        ("tip", "Put a buy button after the price and again at the end. Some readers decide early; don't make them scroll to the bottom."),
        ("h2", "Draft it with AI from your real details"),
        ("copy", "Prompt: sales page draft", PROMPT_SALES_EN),
        ("p", "Then cut. AI drafts run long and generic. Read every sentence and ask: does the reader need this to decide? Replace general claims with specifics from your product."),
        ("h2", "Add a short video if you can"),
        ("p", "A 1–2 minute video of you explaining who it's for and what's inside often helps people decide. Keep it simple: your phone, good light, clear audio (our <a href=\"/en/guides/wf-5-filming/\">phone filming guide</a> helps). Quiet background music from a licensed library like Epidemic Sound makes it feel finished without copyright worries."),
        ("h2", "Before you publish"),
        ("check", [
            "The headline is about their result, not my product name.",
            "Every testimonial and number is real and I have permission to use it.",
            "The price, what's included and the guarantee are easy to find.",
            "There's a button after the price and at the end.",
            "I read it on my phone from top to bottom.",
        ]),
        ("p", "Build it on any page builder with checkout. Systeme.io includes sales pages, checkout, order bumps and 1-click upsells (1 each on the free plan, checked December 2026). For a professional rewrite, experienced sales-page copywriters are on Fiverr; ask to see pages they've written."),
        ("next", "upsell-downsell-cross-sell"),
    ],
},
zh={
    "title": "銷售頁結構：11 個段落和順序（附 AI 提示詞）",
    "desc": "讓讀者從「這適合我嗎？」走到「好」的順序、每段要寫什麼、要多長，以及用你的真實資料寫草稿的提示詞。",
    "blocks": [
        ("p", "銷售頁就是寫下來的一段對話，照讀者心裡問問題的順序回答。順序對了，頁面就會讓人覺得有幫助，而不是在推銷。"),
        ("h2", "11 個段落"),
        ("ol", [
            "<b>標題：</b>他想要的結果，用他的話說。",
            "<b>副標題：</b>給誰、怎麼運作，一句話。",
            "<b>問題：</b>把他的處境寫得很準，讓他覺得「這就是我」。",
            "<b>為什麼常見方法沒用：</b>他試過什麼、為什麼沒效。",
            "<b>解法：</b>介紹你的產品是更好的方法。",
            "<b>內容有什麼：</b>單元、功能或交付內容，每一項都寫出好處。",
            "<b>適合誰／不適合誰：</b>在這裡誠實，能建立信任、減少退款。",
            "<b>證明：</b>評價、成果、截圖、你的資歷。只能用真的。",
            "<b>價格和包含內容：</b>寫清楚，有分期就一起寫。",
            "<b>保證：</b>退款條件，簡單說明。",
            "<b>FAQ＋最後的行動呼籲：</b>回答最後的疑慮，然後放按鈕。",
        ]),
        ("tip", "價格後面放一個購買按鈕，最後再放一個。有些人很早就決定了，不要逼他滑到最底。"),
        ("h2", "用 AI 和你的真實資料寫草稿"),
        ("copy", "提示詞：銷售頁草稿", PROMPT_SALES_ZH),
        ("p", "然後刪減。AI 的草稿通常又長又空泛。每一句都問自己：讀者需要這句才能做決定嗎？把籠統的說法換成你產品的具體細節。"),
        ("h2", "可以的話，加一支短影片"),
        ("p", "一支 1–2 分鐘、你親自說明適合誰、裡面有什麼的影片，常常能幫人下決定。簡單就好：手機、好光線、清楚的收音（可以看我們的<a href=\"/zh/guides/wf-5-filming/\">手機拍攝教學</a>）。用 Epidemic Sound 這類有授權的音樂庫放一點輕柔的背景音樂，影片會更完整，也不用擔心版權。"),
        ("h2", "發布之前"),
        ("check", [
            "標題講的是他的結果，不是我的產品名稱。",
            "每個評價和數字都是真的，也取得了使用同意。",
            "價格、包含內容、保證都很好找。",
            "價格後面和最後都有按鈕。",
            "我用手機從頭讀到尾。",
        ]),
        ("p", "任何有結帳功能的頁面工具都能做。Systeme.io 有銷售頁、結帳、加購（order bump）和一鍵追加銷售（免費方案各 1 個，2026 年 12 月查詢）。想請專業的人改寫，Fiverr 上有經驗豐富的銷售頁文案，記得請他們給你看寫過的頁面。"),
        ("next", "upsell-downsell-cross-sell"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("upsell-downsell-cross-sell", None, 6, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Upsell, downsell, cross-sell and order bumps, explained simply",
    "desc": "Four ways to offer the right extra at the right moment: what each one is, examples for small businesses, and how to do it without annoying customers.",
    "blocks": [
        ("p", "Shops have done this forever: \"Would you like fries with that?\" Online, the same idea helps customers get a better result and raises your average order, as long as the extra genuinely helps."),
        ("h2", "The four, side by side"),
        ("table", ["Type", "When", "Example"], [
            ["Order bump", "A tick box on the checkout page", "Add the editable template pack (+$9)"],
            ["Upsell", "Right after purchase, an upgrade", "Upgrade to the course + monthly Q&A"],
            ["Downsell", "If they say no to the upsell", "Just the Q&A recordings, lower price"],
            ["Cross-sell", "A related product, now or later", "Bought the e-book? Here's the planner"],
        ]),
        ("h2", "What makes a good extra"),
        ("ul", [
            "<b>It completes the main purchase:</b> templates for a course, a case for a phone.",
            "<b>It's smaller than the main item:</b> an order bump is usually a fraction of the main price.",
            "<b>It's easy to say yes or no to:</b> one sentence, one click, no pressure.",
        ]),
        ("h2", "Examples by business type"),
        ("table", ["Business", "Main product", "Good extra"], [
            ["Course creator", "Beginner course", "Order bump: worksheet pack"],
            ["Coach", "4-session package", "Upsell: 3 months of chat support"],
            ["Online shop", "Skincare set", "Cross-sell: travel-size version"],
            ["Freelancer", "Logo design", "Upsell: social media kit"],
        ]),
        ("h2", "Don't be the annoying shop"),
        ("ul", [
            "One upsell after checkout, not a chain of five.",
            "A clear \"No thanks\" link that's easy to find.",
            "No fake countdown timers or invented scarcity.",
            "Make sure refunds work for the extras too.",
        ]),
        ("p", "Most funnel tools support these. Systeme.io includes 1-click upsells and order bumps (1 each on the free plan, 10 each on the $17/month Startup plan, checked December 2026). Payhip (we use it) supports upsells and coupon codes for digital products."),
        ("cta", "Try Systeme.io's checkout free", SIO),
        ("check", [
            "My extra genuinely helps people who bought the main product.",
            "It's priced well below the main item.",
            "There's one offer at a time and an easy way to say no.",
            "I'll check the take rate after a month and adjust.",
        ]),
        ("next", "build-your-first-sales-funnel"),
    ],
},
zh={
    "title": "追加銷售、降價方案、交叉銷售和加購，白話說明",
    "desc": "在對的時間提供對的加購的 4 種方法：各是什麼、小生意的例子，以及怎麼做才不會惹人厭。",
    "blocks": [
        ("p", "實體店一直都這樣做：「要不要加點薯條？」放到網路上也是同一個道理：只要加購真的有幫助，客人能得到更好的結果，你的平均訂單金額也會提高。"),
        ("h2", "四種放在一起比"),
        ("table", ["類型", "什麼時候", "例子"], [
            ["加購（order bump）", "結帳頁上的一個勾選框", "加購可編輯模板包（+9 美元）"],
            ["追加銷售（upsell）", "剛付款完，升級", "升級成課程＋每月問答"],
            ["降價方案（downsell）", "拒絕追加銷售時", "只要問答錄影，價格比較低"],
            ["交叉銷售（cross-sell）", "相關商品，現在或之後", "買了電子書？這是搭配的規劃本"],
        ]),
        ("h2", "好的加購是什麼樣子"),
        ("ul", [
            "<b>讓主商品更完整：</b>課程配模板、手機配手機殼。",
            "<b>比主商品小：</b>加購通常只是主商品價格的一小部分。",
            "<b>很容易說好或不要：</b>一句話、一次點擊、沒有壓力。",
        ]),
        ("h2", "不同生意的例子"),
        ("table", ["生意", "主商品", "好的加購"], [
            ["課程創作者", "新手課程", "加購：學習單包"],
            ["教練", "4 次課程方案", "追加銷售：3 個月聊天諮詢"],
            ["網店", "保養品組", "交叉銷售：旅行用小瓶裝"],
            ["接案者", "Logo 設計", "追加銷售：社群視覺包"],
        ]),
        ("h2", "不要變成惹人厭的店"),
        ("ul", [
            "結帳後只放一個追加銷售，不要連續五個。",
            "清楚、好找的「不用了，謝謝」連結。",
            "不要假的倒數計時或編造的限量。",
            "確認加購的東西也能退款。",
        ]),
        ("p", "大部分漏斗工具都支援。Systeme.io 有一鍵追加銷售和加購（免費方案各 1 個，每月 17 美元的 Startup 方案各 10 個，2026 年 12 月查詢）。Payhip（我們在用）的數位商品也支援追加銷售和優惠碼。"),
        ("cta", "免費試用 Systeme.io 結帳功能", SIO),
        ("check", [
            "我的加購真的對買了主商品的人有幫助。",
            "價格明顯低於主商品。",
            "一次只提供一個，而且很容易拒絕。",
            "一個月後看有多少人加購，再調整。",
        ]),
        ("next", "build-your-first-sales-funnel"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("webinar-funnel", None, 8, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Webinar funnels: teach live (or on replay) and sell without pressure",
    "desc": "How a webinar funnel works, live vs evergreen (automated replay), a 45-minute talk outline that teaches first, and the follow-up emails that matter most.",
    "blocks": [
        ("p", "A webinar lets people spend 45 minutes with you before deciding. That's why webinars work for higher-priced courses, coaching and services: by the end, people know whether they trust you."),
        ("h2", "How the funnel flows"),
        ("ol", [
            "<b>Registration page:</b> title, 3 things they'll learn, date/time, form.",
            "<b>Confirmation page + email:</b> add-to-calendar link, what to prepare.",
            "<b>Reminders:</b> a day before, an hour before, at start time.",
            "<b>The webinar:</b> teach, then present your offer.",
            "<b>Follow-up emails:</b> replay, answers to questions, offer reminder.",
        ]),
        ("h2", "Live or evergreen?"),
        ("table", ["", "Live", "Evergreen (automated)"], [
            ["How", "You present at a set time", "A recording plays on a schedule"],
            ["Pros", "Real Q&A, energy, easy to start", "Runs every day without you"],
            ["Cons", "You must be there every time", "Less personal; needs a strong recording"],
            ["Start with", "Yes: learn what people ask", "Later: record your best live session"],
        ]),
        ("warn", "If you run an evergreen webinar, be honest that it's a recording. Don't pretend it's live or invent \"only 3 seats left\"."),
        ("h2", "A 45-minute outline that teaches first"),
        ("table", ["Minutes", "Section"], [
            ["0–5", "Welcome, who it's for, what they'll leave with"],
            ["5–10", "Your story: why you know this (brief, true)"],
            ["10–35", "Teach 3 key ideas, each with an example"],
            ["35–42", "Your offer: what it is, who it's for, price, guarantee"],
            ["42–45+", "Live Q&A"],
        ]),
        ("tip", "The teaching must be useful even for people who never buy. That's what makes buyers trust the offer."),
        ("h2", "Production basics"),
        ("ul", [
            "Clear audio matters more than video quality: a clip-on or USB mic.",
            "Simple slides: one idea per slide, large text. A designer on Fiverr can turn your draft into a clean template if design isn't your thing.",
            "For replays and evergreen versions, short intro and outro music from a licensed library like Epidemic Sound makes the recording feel finished.",
        ]),
        ("h2", "The follow-up emails"),
        ("ol", [
            "<b>Right after:</b> replay link + the offer link.",
            "<b>Day 1:</b> answers to the best questions from the session.",
            "<b>Day 2–3:</b> a short case study or example.",
            "<b>Before the deadline (if real):</b> a reminder of what's included.",
        ]),
        ("h2", "Tools"),
        ("p", "Live: any video meeting or streaming tool plus a registration page. Evergreen: you need a tool that schedules replays. Systeme.io's Webinar plan ($47/month, checked December 2026) includes 10 evergreen webinars alongside funnels, email and checkout; the free and Startup plans don't include evergreen webinars. See " + SIO_EN + "."),
        ("check", [
            "I have a registration page with 3 clear learning points.",
            "Reminder emails go out a day before, an hour before and at start.",
            "My outline spends most of the time teaching.",
            "My follow-up emails include the replay and the offer.",
        ]),
        ("next", "social-media-funnel"),
    ],
},
zh={
    "title": "線上講座漏斗：直播（或重播）教學，不用硬推也能賣",
    "desc": "線上講座漏斗怎麼運作、直播 vs 常青講座（自動重播）、先教學的 45 分鐘大綱，以及最重要的後續 email。",
    "blocks": [
        ("p", "線上講座讓大家在做決定前，先跟你相處 45 分鐘。所以它很適合價格比較高的課程、教練服務和專業服務：講座結束時，大家已經知道信不信得過你。"),
        ("h2", "漏斗的流程"),
        ("ol", [
            "<b>報名頁：</b>標題、會學到的 3 件事、日期時間、表單。",
            "<b>確認頁＋確認信：</b>加入行事曆連結、要準備什麼。",
            "<b>提醒：</b>前一天、前一小時、開始時。",
            "<b>講座：</b>先教學，再介紹你的方案。",
            "<b>後續 email：</b>重播、問題解答、方案提醒。",
        ]),
        ("h2", "直播還是常青？"),
        ("table", ["", "直播", "常青（自動化）"], [
            ["方式", "固定時間你親自講", "錄影依排程播放"],
            ["優點", "真的問答、有臨場感、容易開始", "不用你在也每天跑"],
            ["缺點", "每次你都要在", "比較沒人味；錄影要夠好"],
            ["先做嗎", "是：了解大家會問什麼", "之後：錄下你最好的一場直播"],
        ]),
        ("warn", "做常青講座的話，要誠實說明是錄影。不要假裝是直播，也不要編造「只剩 3 個名額」。"),
        ("h2", "先教學的 45 分鐘大綱"),
        ("table", ["分鐘", "段落"], [
            ["0–5", "歡迎、適合誰、會帶走什麼"],
            ["5–10", "你的故事：為什麼你懂這個（簡短、真實）"],
            ["10–35", "教 3 個重點，每個附一個例子"],
            ["35–42", "你的方案：是什麼、適合誰、價格、保證"],
            ["42–45+", "現場問答"],
        ]),
        ("tip", "教學內容要讓不買的人也覺得有用。這正是讓買的人信任你方案的原因。"),
        ("h2", "製作基本功"),
        ("ul", [
            "清楚的聲音比畫質重要：一支領夾或 USB 麥克風。",
            "簡單的投影片：一頁一個重點、字要大。不擅長設計的話，Fiverr 上的設計師可以把你的草稿做成乾淨的模板。",
            "重播和常青版本，用 Epidemic Sound 這類有授權的音樂庫加一段簡短的開場和結尾音樂，錄影會更完整。",
        ]),
        ("h2", "後續 email"),
        ("ol", [
            "<b>結束後馬上：</b>重播連結＋方案連結。",
            "<b>第 1 天：</b>回答講座中最好的幾個問題。",
            "<b>第 2–3 天：</b>一個簡短的案例或例子。",
            "<b>截止前（如果是真的截止）：</b>提醒包含哪些內容。",
        ]),
        ("h2", "工具"),
        ("p", "直播：任何視訊會議或直播工具，加上一個報名頁。常青：需要能排程重播的工具。Systeme.io 的 Webinar 方案（每月 47 美元，2026 年 12 月查詢）包含 10 場常青講座，加上漏斗、email 和結帳；免費和 Startup 方案沒有常青講座。詳情看" + SIO_ZH + "。"),
        ("check", [
            "我有一個寫清楚 3 個學習重點的報名頁。",
            "前一天、前一小時、開始時都會寄提醒。",
            "大綱大部分時間都在教學。",
            "後續 email 有重播和方案連結。",
        ]),
        ("next", "social-media-funnel"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("social-media-funnel", None, 8, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Social media funnels: turn followers into subscribers and customers",
    "desc": "Map your posts to the funnel stages, move people from the feed to your email list, automate DMs, and use scheduling and numbers to see what actually leads to sales.",
    "blocks": [
        ("p", "Likes don't pay bills. A social media funnel is the plan that turns a stranger who saw one post into a follower, then a subscriber, then a customer. It mostly comes down to posting the right kind of content for each stage, and always having a next step."),
        ("h2", "Posts for each stage"),
        ("table", ["Stage", "Post types", "Next step you offer"], [
            ["Discover (top)", "Quick tips, trends, relatable problems, short videos", "Follow for more"],
            ["Trust (middle)", "How-tos, behind the scenes, results, answering questions", "Get the free checklist (email list)"],
            ["Buy (bottom)", "Product demos, testimonials, offers, FAQs", "Book, buy, or start a trial"],
        ]),
        ("p", "A healthy mix for most small businesses: mostly top and middle posts, with bottom posts a few times a week. If every post sells, people stop listening."),
        ("h2", "Get people off the feed and onto your list"),
        ("ul", [
            "<b>Bio link</b> to your sign-up page (or a simple link page with it at the top).",
            "<b>Comment-to-DM:</b> \"Comment GUIDE and I'll send it\". ManyChat (we use it) automates this on Instagram and Facebook.",
            "<b>Pinned post</b> explaining your freebie.",
            "<b>Story or video endings</b> that point to the bio.",
        ]),
        ("tip", "Why move people to email at all? Platforms change reach and rules overnight, and accounts get restricted. Your email list stays yours. See our guide on <a href=\"/en/guides/avoid-account-suspension/\">avoiding account suspension</a> too."),
        ("h2", "Make the content without burning out"),
        ("ul", [
            "Batch a week of posts in one sitting (our <a href=\"/en/guides/week-of-threads-posts-with-claude/\">AI writing method</a>).",
            "Use licensed music for videos (Epidemic Sound) so reach isn't hurt by muted audio or copyright claims.",
            "Outsource the parts you hate: video editors and thumbnail designers on Fiverr.",
        ]),
        ("h2", "Schedule it and watch what leads to sales"),
        ("p", "A scheduler keeps the funnel running when you're busy, and its analytics show which posts actually send people to your link. We use Metricool to plan and schedule across platforms and check the best times to post; our code gets you a free trial of a paid plan:"),
        ("promo", "metricool"),
        ("p", "Each month, compare three numbers: profile visits, link clicks, and new email subscribers. The posts that drive subscribers are the ones to make more of, even if they get fewer likes."),
        ("h2", "Where the funnel ends"),
        ("p", "The bottom of your social funnel is a sign-up page, a booking page or a sales page. If you don't have those yet, see <a href=\"/en/guides/build-your-first-sales-funnel/\">build your first sales funnel in a weekend</a>; an all-in-one tool like Systeme.io hosts the pages, emails and checkout together."),
        ("check", [
            "My posts this week cover all three stages.",
            "My bio links to my sign-up page.",
            "I have one comment-to-DM or pinned post that offers my freebie.",
            "My posts are scheduled a week ahead.",
            "I track link clicks and new subscribers monthly, not just likes.",
        ]),
        ("next", "build-your-first-sales-funnel"),
    ],
},
zh={
    "title": "社群漏斗：把粉絲變成訂閱者和客人",
    "desc": "把貼文對應到漏斗的各個階段、把人從動態帶到 email 名單、自動回私訊，再用排程和數據看出什麼真正帶來成交。",
    "blocks": [
        ("p", "按讚付不了帳單。社群漏斗，就是把看過一篇貼文的陌生人，變成粉絲、再變成訂閱者、最後變成客人的計畫。重點在於每個階段發對的內容，而且永遠有下一步。"),
        ("h2", "每個階段的貼文"),
        ("table", ["階段", "貼文類型", "你提供的下一步"], [
            ["發現（上層）", "小技巧、趨勢、大家有共鳴的問題、短影音", "追蹤看更多"],
            ["信任（中層）", "教學、幕後、成果、回答問題", "領免費檢查清單（email 名單）"],
            ["購買（下層）", "產品示範、評價、優惠、FAQ", "預約、購買或開始試用"],
        ]),
        ("p", "大部分小生意比較健康的比例：多數是上層和中層的貼文，下層貼文一週幾篇。每篇都在賣，大家就不聽了。"),
        ("h2", "把人從動態帶到你的名單"),
        ("ul", [
            "<b>簡介連結</b>放訂閱頁（或一個簡單的連結頁，訂閱放最上面）。",
            "<b>留言自動私訊：</b>「留言『指南』我就傳給你」。ManyChat（我們在用）可以在 Instagram 和 Facebook 自動做這件事。",
            "<b>置頂貼文</b>介紹你的免費資源。",
            "<b>限動或影片結尾</b>引導到簡介。",
        ]),
        ("tip", "為什麼一定要把人帶到 email？平台的觸及和規則隨時會變，帳號也可能被限制，但 email 名單一直是你的。也可以看<a href=\"/zh/guides/avoid-account-suspension/\">怎麼避免帳號被停權</a>。"),
        ("h2", "做內容又不燃燒自己"),
        ("ul", [
            "一次坐下來排好一週的貼文（我們的 <a href=\"/zh/guides/week-of-threads-posts-with-claude/\">AI 寫作方法</a>）。",
            "影片用有授權的音樂（Epidemic Sound），才不會因為被靜音或版權聲明影響觸及。",
            "把討厭的部分外包：Fiverr 上的剪輯師和封面設計師。",
        ]),
        ("h2", "排程，並看什麼帶來成交"),
        ("p", "排程工具讓你忙的時候漏斗也繼續跑，它的數據也會告訴你哪些貼文真的把人帶到連結。我們用 Metricool 跨平台規劃、排程，並查看最佳發文時間；用我們的優惠碼可以免費試用付費方案："),
        ("promo", "metricool"),
        ("p", "每個月比較三個數字：個人檔案瀏覽、連結點擊、新的 email 訂閱者。能帶來訂閱者的貼文，就算讚比較少，也要多做。"),
        ("h2", "漏斗的終點"),
        ("p", "社群漏斗的底部是訂閱頁、預約頁或銷售頁。還沒有的話，看<a href=\"/zh/guides/build-your-first-sales-funnel/\">一個週末做出你的第一個銷售漏斗</a>；Systeme.io 這類一站式工具可以把頁面、email 和結帳放在一起。"),
        ("check", [
            "這週的貼文涵蓋三個階段。",
            "我的簡介連到訂閱頁。",
            "我有一個留言自動私訊或置頂貼文，提供免費資源。",
            "貼文提前排好一週。",
            "我每月追蹤連結點擊和新訂閱者，不只看讚數。",
        ]),
        ("next", "build-your-first-sales-funnel"),
    ],
})
