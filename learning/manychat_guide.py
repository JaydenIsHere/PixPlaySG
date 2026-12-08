"""ManyChat comment-to-DM guide (8 Dec 2026), written for the owner's "wealth + relationship" angle.

Facts from ManyChat's partner promo kit (how comment-to-DM works, the set-up steps, keyword advice, the DM examples,
their own figures: links in DMs ~46% click-through vs ~1% for "link in bio") and ManyChat's 2026 creator report
"from algorithm fatigue" (83% of social media users don't expect creators to reply to comments/DMs).
Both figures are ManyChat's own and are labelled as such. Pricing changed in March 2026 (free plan with a small
active-contact limit; paid plans from about $14/month on the pricing page): we name no exact plan limits beyond
"check the pricing page". ManyChat does not work on Threads (said plainly). Link: owner's partner link via tools_data.
"""
from guides import guide
from tools_data import GUIDE_TOOLS

MC = next(t["ref"] for t in GUIDE_TOOLS if t["key"] == "manychat")
SLUG = "manychat-comment-to-dm"
UPDATED = "2026-12-08"

DM_EN = """Hi {first name}! Thanks for commenting 🙌
Here's the [price list / guide / booking link] you asked for:

[Button: Get it here]

Quick question so I can help better: are you looking for [option A] or [option B]?"""

DM_ZH = """嗨 {名字}！謝謝你的留言 🙌
這是你要的 [價目表 / 教學 / 預約連結]：

[按鈕：點這裡拿]

想多了解一下，好給你更準確的建議：你比較需要 [選項 A] 還是 [選項 B]？"""

EMAIL_EN = """Want the full checklist sent to your inbox too (so you don't lose it in your DMs)?
Just reply with your email address 📩"""

EMAIL_ZH = """要不要我把完整清單也寄到你的信箱（才不會被私訊洗掉）？
直接回覆你的 email 就可以 📩"""

CAPTION_EN = """[Your post or Reel caption]

Want my [price list / free checklist / booking link]?
Comment PRICE and I'll send it to your DMs 👇"""

CAPTION_ZH = """[你的貼文或 Reels 文案]

想要 [價目表 / 免費清單 / 預約連結]？
留言「價格」，我私訊傳給你 👇"""

guide(SLUG, None, 9, UPDATED, kind="tools", mission="autopilot",
en={
    "title": "Reply to every customer in seconds: set up ManyChat comment-to-DM (step by step)",
    "desc": "Customers who comment \"price?\" and never hear back are lost sales. Here's how to answer every comment with a DM automatically on Instagram, Facebook or TikTok, with ready-to-copy messages.",
    "blocks": [
        ("p", "Someone comments \"how much?\" on your post at 11pm. You see it the next afternoon, reply, and... nothing. By then they've asked three other shops. Multiply that by every post and you can see where sales quietly leak away."),
        ("p", "There's also a relationship side. ManyChat's 2026 creator report found that <b>83% of social media users don't expect creators to reply</b> to comments or DMs. That's exactly why a fast, personal-feeling reply stands out: it's the difference between \"another account\" and \"the shop that actually answered me\"."),
        ("p", "<b>Comment-to-DM</b> fixes both. Someone comments a keyword, and they get a private message straight away with the link, price list or booking page they wanted. You set it up once."),
        ("promo", "manychat"),
        ("h2", "What it does (in plain words)"),
        ("ol", ["You post as usual and end the caption with: \"Comment PRICE and I'll DM you the price list\".",
                "Someone comments PRICE.",
                "ManyChat instantly sends them a DM with your message and a button to your link.",
                "Optional: it publicly replies to their comment (\"Sent! Check your DMs 📩\"), asks a follow-up question, or asks for their email so they join your list."]),
        ("p", "ManyChat's own numbers say links sent in DMs get around <b>46%</b> click-through, compared with about <b>1%</b> for \"link in bio\". Treat that as their figure, not a promise, but the logic is simple: a link that lands in someone's inbox, right after they asked for it, is much easier to tap than a link they have to go and find."),
        ("tip", "Where it works: Instagram, Facebook Messenger and TikTok, with WhatsApp and Telegram too (some channels need a paid plan). It does <b>not</b> work on Threads. If Threads is your main platform, use this on your Instagram, which is the same audience."),
        ("h2", "Who it's for (and who it's not for)"),
        ("table", ["Good fit", "Probably not yet"],
         [["Shops and services that get the same questions again and again (price, location, booking)", "Accounts that get one or two comments a week"],
          ["Coaches, tutors and creators with a freebie, guide or booking link", "Anyone without a link or offer to send yet"],
          ["Anyone who wants to grow an email list from Instagram", "If you only post on Threads (not supported)"]]),
        ("h2", "Set it up in 7 steps (about 20 minutes)"),
        ("ol", ["<b>Create a free ManyChat account</b> and connect your Instagram professional account (Business or Creator). It uses Meta's official connection; ManyChat is a Meta Business Partner.",
                "<b>Pick one goal</b> for your first automation: send a price list, a freebie, or a booking link. Just one.",
                "<b>Choose a keyword.</b> Make it specific so it doesn't fire on normal comments: PRICE, GUIDE, BOOK, or something unusual like LIST1.",
                "<b>Create the automation</b>: choose the comment trigger, pick \"a specific post or Reel\" (or any post), and type your keyword.",
                "<b>Write the DM</b> with a button to your link (template below). Keep it short and friendly; sound like you, not a robot.",
                "<b>Turn on the public reply</b> to the comment (\"Sent! Check your DMs\") so others see it works and comment too.",
                "<b>Test it from a second account</b>, then set it live and add the keyword line to your caption."]),
        ("copy", "Caption call-to-action", CAPTION_EN),
        ("copy", "DM message with a button", DM_EN),
        ("h2", "Turn it into a relationship, not just a link"),
        ("p", "The link is the start. The follow-up question in the template is what turns a comment into a conversation: you learn what they need, and they feel looked after. Three ways to deepen it:"),
        ("ul", ["<b>Ask one question</b> with 2–3 tap buttons (\"Haircut / Colour / Not sure yet\"). Their answer tells you what to offer.",
                "<b>Ask for their email</b> so you can keep in touch even if your account has problems one day. Followers belong to the platform; your list belongs to you.",
                "<b>Hand over to a human</b> for real questions. Automation handles the first reply in seconds; you step in for the personal part."]),
        ("copy", "Ask for an email (follow-up DM)", EMAIL_EN),
        ("h2", "5 ideas you can copy this week"),
        ("table", ["Business", "Keyword", "What the DM sends"],
         [["Café or restaurant", "MENU", "This month's menu and a booking link"],
          ["Salon or beauty", "BOOK", "Price list and the booking page"],
          ["Tutor or coach", "FREE", "A free checklist, then asks for their email"],
          ["Online shop", "LINK", "The product page from the Reel, plus a size guide"],
          ["Real estate agent", "TOUR", "The listing details and a viewing request form"]]),
        ("h2", "Mistakes to avoid"),
        ("ul", ["<b>A keyword that's too common</b> (\"yes\", \"nice\"): the bot fires on normal comments and annoys people.",
                "<b>A wall of text in the DM:</b> one short message, one button, one question.",
                "<b>Never checking the inbox:</b> automation answers the first message; real questions still need you.",
                "<b>Promising something you don't send:</b> test the automation from another account before every new post."]),
        ("h2", "What it costs"),
        ("p", "ManyChat has a free plan to start, with a limit on how many active contacts you can reach each month, and paid plans for more contacts, more channels and AI replies. ManyChat changed its pricing in March 2026, so check the current plans on their pricing page before you choose. Start free with one automation on one post and see if people use it. When you're ready to upgrade, the offers on this page get you your first month free or 50% off your first 2 months."),
        ("check", ["My Instagram is a professional (Business or Creator) account.",
                   "I picked one goal and one specific keyword.",
                   "My DM is short, has one button and one question.",
                   "I turned on the public reply to comments.",
                   "I tested it from a second account.",
                   "My caption tells people exactly what to comment."]),
        ("promo", "manychat"),
        ("faq", [("Is ManyChat safe for my Instagram account?", "ManyChat is an official Meta Business Partner and uses Meta's approved connection. Stay within Instagram's normal rules (no spam, no misleading messages) and keep your messages useful."),
                 ("Does ManyChat work on Threads?", "No. Use it on Instagram, Facebook or TikTok. If your audience is on Threads, they're usually on Instagram too."),
                 ("Do I need to know how to code?", "No. You pick a trigger, type a keyword and write a message. The first automation takes about 20 minutes."),
                 ("Is the free plan enough?", "To test one automation, usually yes. If it starts bringing in lots of conversations, the paid plans add more contacts and features. Check the pricing page for current limits."),
                 ("Will it feel robotic to my customers?", "Only if the message sounds like a robot. Write it the way you'd reply yourself, keep it short, and step in personally when someone asks a real question.")]),
        ("next", "make-vs-manychat-vs-metricool"),
        ("next", "build-an-email-list"),
    ],
},
zh={
    "title": "每一則留言都秒回客人：ManyChat 留言自動私訊設定教學",
    "desc": "客人留言「多少錢？」卻等不到回覆，就是流失的生意。教你在 Instagram、Facebook、TikTok 自動用私訊回覆每一則留言，附可以直接複製的訊息。",
    "blocks": [
        ("p", "晚上 11 點，有人在你的貼文留言「多少錢？」。你隔天下午才看到，回了，然後……沒下文。那時候他早就問了另外三家。每一篇貼文都這樣漏掉一點，生意就是這樣悄悄流走的。"),
        ("p", "還有關係的那一面。ManyChat 的 2026 創作者報告發現，<b>83% 的社群使用者不期待創作者會回覆</b>留言或私訊。正因為大家不期待，一個又快、又像真人的回覆才特別突出：這就是「又一個帳號」和「那家真的有回我的店」的差別。"),
        ("p", "<b>留言自動私訊</b>（comment-to-DM）兩個問題一起解決：有人留言關鍵字，馬上就收到一則私訊，裡面有他要的連結、價目表或預約頁。你只要設定一次。"),
        ("promo", "manychat"),
        ("h2", "它在做什麼（白話版）"),
        ("ol", ["照平常一樣發文，文案最後加一句：「留言『價格』，我私訊傳價目表給你」。",
                "有人留言「價格」。",
                "ManyChat 立刻傳一則私訊給他，附上你的訊息和連結按鈕。",
                "也可以：公開回覆他的留言（「已傳！看一下私訊 📩」）、再問一個問題，或請他留 email 加入你的名單。"]),
        ("p", "ManyChat 自己的數據說，私訊裡的連結點擊率大約 <b>46%</b>，「連結在個人檔案」大約只有 <b>1%</b>。這是他們的數字，不是保證，但道理很簡單：對方剛開口要，連結就直接出現在他的私訊裡，比要他自己去找方便太多了。"),
        ("tip", "可以用在哪裡：Instagram、Facebook Messenger、TikTok，還有 WhatsApp 和 Telegram（部分管道要付費方案）。<b>Threads 不支援</b>。如果你主要經營 Threads，就用在你的 Instagram，通常是同一群觀眾。"),
        ("h2", "適合誰（和還不適合誰）"),
        ("table", ["適合", "可能還不需要"],
         [["一直被問同樣問題的店家和服務（價格、地址、預約）", "一週只有一兩則留言的帳號"],
          ["有免費資源、教學或預約連結的教練、家教、創作者", "還沒有任何連結或商品可以給的人"],
          ["想從 Instagram 累積 email 名單的人", "只經營 Threads 的人（不支援）"]]),
        ("h2", "7 個步驟設定好（大約 20 分鐘）"),
        ("ol", ["<b>註冊免費的 ManyChat 帳號</b>，連結你的 Instagram 專業帳號（商業或創作者帳號）。它用的是 Meta 官方的連結方式；ManyChat 是 Meta 的官方商業合作夥伴。",
                "<b>第一個自動化只選一個目標</b>：傳價目表、傳免費資源，或傳預約連結。只選一個。",
                "<b>選一個關鍵字。</b>要夠特別，才不會被一般留言觸發：價格、教學、預約，或是像 LIST1 這種不常見的字。",
                "<b>建立自動化</b>：選留言觸發，選「特定貼文或 Reels」（或所有貼文），輸入你的關鍵字。",
                "<b>寫私訊</b>，加一個連結按鈕（範本在下面）。簡短、親切，像你本人說話，不要像機器人。",
                "<b>打開公開回覆留言</b>（「已傳！看一下私訊」），別人看到有用，也會跟著留言。",
                "<b>用第二個帳號測試</b>，沒問題再上線，並把關鍵字那句加進文案。"]),
        ("copy", "文案的行動呼籲", CAPTION_ZH),
        ("copy", "附按鈕的私訊範本", DM_ZH),
        ("h2", "讓它變成關係，而不只是一個連結"),
        ("p", "連結只是開始。範本裡那個追問，才會讓一則留言變成一段對話：你知道他需要什麼，他也覺得被照顧到。三個讓關係更深的方法："),
        ("ul", ["<b>問一個問題</b>，給 2–3 個按鈕選（「剪髮／染髮／還不確定」）。他的回答會告訴你該推薦什麼。",
                "<b>請他留 email</b>，就算哪天帳號出狀況，你們還是聯絡得到。粉絲是平台的，名單才是你的。",
                "<b>真的問題交給真人。</b>自動化幾秒內回第一則，個人化的部分由你接手。"]),
        ("copy", "請對方留 email（追問私訊）", EMAIL_ZH),
        ("h2", "這週就能照抄的 5 個點子"),
        ("table", ["生意類型", "關鍵字", "私訊會傳什麼"],
         [["咖啡廳或餐廳", "菜單", "這個月的菜單和訂位連結"],
          ["美髮或美容", "預約", "價目表和預約頁面"],
          ["家教或教練", "免費", "一份免費清單，再請他留 email"],
          ["網路商店", "連結", "影片裡那個商品的頁面，加上尺寸表"],
          ["房仲", "看房", "物件資料和預約看房的表單"]]),
        ("h2", "要避免的錯誤"),
        ("ul", ["<b>關鍵字太常見</b>（「好」「讚」）：一般留言也會觸發，讓人覺得很煩。",
                "<b>私訊寫成一大段：</b>一則短訊息、一個按鈕、一個問題就好。",
                "<b>從來不看收件匣：</b>自動化只回第一則，真正的問題還是要你回。",
                "<b>答應了卻沒傳：</b>每次新貼文之前，都用另一個帳號測試一次。"]),
        ("h2", "要花多少錢"),
        ("p", "ManyChat 有免費方案可以開始，每月能互動的活躍聯絡人有上限；付費方案有更多聯絡人、更多管道和 AI 回覆。ManyChat 在 2026 年 3 月改過價格，選方案前請看他們官網的最新價格。先用免費版，在一篇貼文上做一個自動化，看看大家會不會用。準備升級時，用這頁的優惠：第一個月免費，或前 2 個月 5 折。"),
        ("check", ["我的 Instagram 是專業帳號（商業或創作者）。",
                   "我選好一個目標和一個特別的關鍵字。",
                   "私訊很短，有一個按鈕和一個問題。",
                   "我打開了公開回覆留言。",
                   "我用第二個帳號測試過。",
                   "文案清楚寫了要留言什麼。"]),
        ("promo", "manychat"),
        ("faq", [("ManyChat 會不會害我的 IG 帳號出問題？", "ManyChat 是 Meta 的官方商業合作夥伴，用的是 Meta 核准的連結方式。只要遵守 Instagram 一般的規則（不洗版、不誤導），訊息有幫助就好。"),
                 ("ManyChat 可以用在 Threads 嗎？", "不行。用在 Instagram、Facebook 或 TikTok。你在 Threads 的觀眾，通常也在 Instagram。"),
                 ("需要會寫程式嗎？", "不用。選觸發方式、輸入關鍵字、寫訊息就好，第一個自動化大約 20 分鐘。"),
                 ("免費版夠用嗎？", "測試一個自動化通常夠。如果開始帶來很多對話，付費方案有更多聯絡人和功能。最新的上限請看官網價格頁。"),
                 ("客人會不會覺得很像機器人？", "只有訊息寫得像機器人才會。用你自己回覆的語氣寫、寫短一點，有人問真正的問題時親自接手。")]),
        ("next", "make-vs-manychat-vs-metricool"),
        ("next", "build-an-email-list"),
    ],
})
