"""Flagship expansion (8 Dec 2026): build an email list, first sales funnel, choosing an email tool.
General, checkable facts only; laws described in general terms with "check your local rules"."""
from flagship import expand

# ------------------------------------------------------------------------------------- build-an-email-list
expand("build-an-email-list", en=[
    ("h2", "Your welcome email: the most-opened email you'll send"),
    ("p", "People open the first email right after signing up, while they still remember why. Use it well:"),
    ("ol", [
        "<b>Deliver the freebie</b> in the first lines, with one clear link or button.",
        "<b>Say who you are</b> in two sentences and what they'll get from your emails.",
        "<b>Say how often you'll write</b>, so they expect you.",
        "<b>Ask one easy question</b> (\"What are you stuck on right now?\"). Replies help your deliverability and give you content ideas.",
    ]),
    ("copy", "Template: welcome email", "Subject: Your [freebie name] is here\n\nHi [first name],\n\nHere's your [freebie]: [link]\n\nI'm [name], and I help [type of reader] with [problem]. Every [week/two weeks] I'll send one short, practical email: [what they'll get].\n\nQuick question: what's the one thing you're stuck on with [topic] right now? Just hit reply. I read every answer.\n\n[name]"),
    ("h2", "What to send after the welcome"),
    ("table", ["Email type", "What it does", "How often"], [
        ["Quick tip", "One useful idea they can use today", "Most of your emails"],
        ["New guide", "Links to something new you made", "When you publish"],
        ["Answer to a reader question", "Shows you listen, gives content ideas", "Often"],
        ["Recommendation", "A tool or product that solves their problem, with disclosure", "Occasionally, not every email"],
    ]),
    ("tip", "A simple rule: most emails help, a few recommend. If every email sells, people stop opening them."),
    ("h2", "The rules that apply to every list"),
    ("p", "Email laws differ by country, but the common basics are the same almost everywhere:"),
    ("ul", [
        "<b>Only add people who asked to join.</b> Never add contacts you collected for something else, or buy a list.",
        "<b>Every email needs an unsubscribe link</b> that works.",
        "<b>Say who you are</b> clearly. Many laws and email tools require a physical or business address in the footer.",
        "<b>Keep records of consent</b>; most email tools do this automatically.",
    ]),
    ("warn", "Check the rules where you and your subscribers live. This is a general overview, not legal advice."),
    ("h2", "Growing faster without spending money"),
    ("ul", [
        "<b>Content upgrades:</b> add a matching freebie inside your most-read guides (\"Get the checklist version of this guide\").",
        "<b>A resources page</b> listing your freebies, linked from your bio.",
        "<b>Swaps with similar creators:</b> recommend each other's freebie to your lists.",
        "<b>Ask in your best posts:</b> the posts people save most are the best place to mention your freebie.",
    ]),
    ("faq", [
        ("How many subscribers do I need before emailing?", "None. Start writing from your first subscriber. It builds the habit, and early readers often become your most loyal ones."),
        ("How often should I email my list?", "Whatever you can keep up: weekly or every two weeks works for most. Consistency matters more than frequency."),
        ("Single or double opt-in?", "Double opt-in (confirming by email) gives a cleaner list and fewer spam complaints; single opt-in grows faster. Many creators start with double opt-in."),
        ("Which email tool should I use?", "See our guide to choosing an email marketing tool. If you also need sign-up pages, a course or checkout, an all-in-one platform saves juggling several tools."),
    ]),
], zh=[
    ("h2", "歡迎信：你寄出開信率最高的一封"),
    ("p", "大家剛訂閱時，還記得自己為什麼訂，所以第一封信的開信率最高。好好利用它："),
    ("ol", [
        "<b>前幾行就給免費資源</b>，放一個清楚的連結或按鈕。",
        "<b>兩句話介紹你是誰</b>，以及他們會收到什麼內容。",
        "<b>說清楚多久寫一次</b>，讓對方有心理準備。",
        "<b>問一個好回答的問題</b>（「你現在最卡的是什麼？」）。回信能幫助送達率，也能給你內容靈感。",
    ]),
    ("copy", "範本：歡迎信", "主旨：你的 [免費資源名稱] 來了\n\n嗨 [名字]，\n\n這是你的 [免費資源]：[連結]\n\n我是 [名字]，幫 [讀者類型] 解決 [問題]。每 [一週／兩週] 我會寄一封簡短、實用的信：[他們會收到什麼]。\n\n想問你一個問題：關於 [主題]，你現在最卡的是哪一點？直接回信就好，每封我都會看。\n\n[名字]"),
    ("h2", "歡迎信之後要寄什麼？"),
    ("table", ["信件類型", "作用", "頻率"], [
        ["小技巧", "一個今天就能用的實用點子", "大部分的信"],
        ["新教學", "分享你剛做好的內容", "有新內容時"],
        ["回答讀者問題", "讓大家知道你有在聽，也給你靈感", "常常"],
        ["推薦", "能解決他們問題的工具或產品，附上揭露", "偶爾，不是每封"],
    ]),
    ("tip", "簡單原則：大部分的信在幫忙，少數幾封才推薦。每封都在賣，大家就不開了。"),
    ("h2", "每份名單都要遵守的規則"),
    ("p", "各國的 email 法規不同，但基本原則幾乎到處都一樣："),
    ("ul", [
        "<b>只加主動訂閱的人。</b>不要把為了別的目的收集的聯絡人加進來，也不要買名單。",
        "<b>每封信都要有能用的退訂連結。</b>",
        "<b>清楚說明你是誰。</b>很多法規和 email 工具都要求頁尾放實體或公司地址。",
        "<b>保留訂閱同意的紀錄</b>，大部分 email 工具會自動處理。",
    ]),
    ("warn", "請查你和訂閱者所在地的規定。這裡是一般說明，不是法律建議。"),
    ("h2", "不花錢，讓名單長更快"),
    ("ul", [
        "<b>內容升級：</b>在最多人看的教學裡，加一個搭配的免費資源（「下載這篇的檢查清單版」）。",
        "<b>做一個資源頁</b>，列出所有免費資源，放在自介連結。",
        "<b>跟同類型的創作者互換：</b>互相把對方的免費資源推薦給自己的名單。",
        "<b>在表現最好的貼文提：</b>收藏最多的貼文，最適合提你的免費資源。",
    ]),
    ("faq", [
        ("要有多少訂閱者才開始寫信？", "零個就可以開始。從第一位訂閱者開始寫，養成習慣，早期讀者常常是最忠實的。"),
        ("多久寄一次比較好？", "你能持續的頻率就好：大部分人一週或兩週一次。穩定比頻繁重要。"),
        ("單次確認還是雙重確認？", "雙重確認（訂閱後點 email 確認）名單比較乾淨、被檢舉的機率較低；單次確認長得比較快。很多創作者從雙重確認開始。"),
        ("要用哪個 email 工具？", "可以看我們的 email 行銷工具選擇指南。如果你也需要訂閱頁、課程或結帳，一站式平台可以少管好幾個工具。"),
    ]),
])


# ------------------------------------------------------------------------------------- build-your-first-sales-funnel
expand("build-your-first-sales-funnel", en=[
    ("h2", "A complete example: a funnel for a template seller"),
    ("p", "Here's the four pieces filled in for one made-up but typical case: someone selling a social media content planner template."),
    ("table", ["Piece", "In this example"], [
        ["Freebie", "\"One-week content plan\" template (Google Sheets), a small slice of the full planner."],
        ["Sign-up page", "Headline: \"Plan a week of posts in 30 minutes.\" Three bullets, name + email, button: \"Send me the template.\""],
        ["Email sequence", "Day 0: the template. Day 1: how to fill it in. Day 3: 5 post ideas for the week. Day 5: how to batch and schedule. Day 7: the full 90-day planner, with the offer."],
        ["Offer page", "A sales page for the full planner: what's inside, who it's for, screenshots, price, checkout."],
    ]),
    ("h2", "The numbers to watch"),
    ("p", "Every funnel has the same four checkpoints. Write them down weekly; they tell you which piece to fix."),
    ("table", ["Checkpoint", "How to calculate", "If it's low, fix…"], [
        ["Visitors", "People who reached the sign-up page", "Where you share it, and how often"],
        ["Sign-up rate", "Sign-ups ÷ visitors", "The headline, the freebie, or fewer form fields"],
        ["Email click rate", "Clicks ÷ emails delivered", "Subject lines, and one clear link per email"],
        ["Sales rate", "Sales ÷ people who saw the offer page", "The offer page, proof, price or the fit between freebie and offer"],
    ]),
    ("tip", "Don't compare yourself to numbers you read online; every audience and offer is different. Compare this month with last month, and change one thing at a time."),
    ("h2", "Common funnel mistakes"),
    ("ul", [
        "<b>The freebie doesn't lead to the offer.</b> A generic \"10 tips\" freebie attracts people who won't buy the specific thing you sell.",
        "<b>Selling in the first email.</b> Deliver and help first; recommend once they've had a result.",
        "<b>Too many choices on a page.</b> One page, one goal, one button.",
        "<b>Never testing on a phone.</b> Most visitors arrive from social media on their phones.",
        "<b>Building for weeks before anyone sees it.</b> A simple funnel live this weekend beats a perfect one next quarter.",
    ]),
    ("h2", "Funnels for affiliate marketers"),
    ("p", "You can use the same four pieces without your own product. The freebie solves the first part of the problem, the emails teach the rest, and the \"offer\" is your honest guide or comparison of the tool that solves it, with your affiliate link and disclosure."),
    ("faq", [
        ("Do I need a website to build a sales funnel?", "No. Funnel builders and all-in-one platforms host the pages for you. You can add your own domain later."),
        ("How much does a first funnel cost?", "It can start at $0 on free plans. Systeme.io's free plan, for example, includes funnels, sign-up pages, an email campaign and checkout (check current limits on its pricing page)."),
        ("How long until a funnel works?", "Give it a few weeks of steady traffic before judging. Early on, the goal is to learn where people drop off, not to hit a number."),
        ("What's the difference between a funnel and a website?", "A website has many pages and goals. A funnel is a short, focused path with one goal: from visitor to subscriber to customer."),
    ]),
], zh=[
    ("h2", "完整例子：賣模板的漏斗"),
    ("p", "用一個虛構但很典型的例子，把四個環節填起來：有人在賣社群內容企劃模板。"),
    ("table", ["環節", "在這個例子裡"], [
        ["免費資源", "「一週內容企劃」模板（Google 試算表），是完整企劃表的一小部分。"],
        ["訂閱頁", "標題：「30 分鐘排好一週貼文。」三個重點、名字＋email、按鈕：「把模板寄給我」。"],
        ["Email 序列", "第 0 天：寄模板。第 1 天：怎麼填。第 3 天：這週的 5 個貼文點子。第 5 天：怎麼一次寫好、排好。第 7 天：完整 90 天企劃表，附上方案。"],
        ["方案頁", "完整企劃表的銷售頁：內容、適合誰、截圖、價格、結帳。"],
    ]),
    ("h2", "要盯的數字"),
    ("p", "每個漏斗都有同樣四個檢查點。每週記下來，它會告訴你該修哪一段。"),
    ("table", ["檢查點", "怎麼算", "偏低的話，修…"], [
        ["訪客", "來到訂閱頁的人數", "在哪裡分享、分享的頻率"],
        ["訂閱率", "訂閱人數 ÷ 訪客", "標題、免費資源，或減少表單欄位"],
        ["信件點擊率", "點擊 ÷ 成功送達的信", "主旨，以及每封信只放一個清楚的連結"],
        ["成交率", "成交 ÷ 看過方案頁的人", "方案頁、證明、價格，或免費資源和方案之間的關聯"],
    ]),
    ("tip", "不要跟網路上看到的數字比，每個讀者群和方案都不同。跟上個月的自己比，一次只改一件事。"),
    ("h2", "漏斗常見錯誤"),
    ("ul", [
        "<b>免費資源跟方案沒關係。</b>很籠統的「10 個技巧」，吸引到的人不會買你賣的那個具體東西。",
        "<b>第一封信就開始賣。</b>先送資源、先幫忙，對方有成果之後再推薦。",
        "<b>一頁裡選項太多。</b>一頁、一個目標、一個按鈕。",
        "<b>從沒用手機測過。</b>大部分訪客是從社群用手機點進來的。",
        "<b>做了好幾週才給人看。</b>這週末上線的簡單漏斗，勝過下一季才完成的完美漏斗。",
    ]),
    ("h2", "給做聯盟行銷的人"),
    ("p", "沒有自己的產品，一樣可以用這四個環節：免費資源解決問題的第一步，email 教剩下的部分，「方案」就是你對解決這個問題的工具寫的誠實教學或比較，附上推薦連結和揭露。"),
    ("faq", [
        ("做銷售漏斗一定要有網站嗎？", "不用。漏斗工具和一站式平台會幫你放頁面，之後再接自己的網域就好。"),
        ("第一個漏斗要花多少錢？", "用免費方案可以從 0 元開始。例如 Systeme.io 免費版就包含漏斗、訂閱頁、一組 email 序列和結帳（最新限制看官方價格頁）。"),
        ("漏斗多久會有效果？", "先穩定帶幾週流量再判斷。一開始的目標是找出大家在哪裡流失，不是衝數字。"),
        ("漏斗和網站差在哪？", "網站有很多頁、很多目標；漏斗是一條短而集中的路，只有一個目標：從訪客變訂閱者，再變客人。"),
    ]),
])


# ------------------------------------------------------------------------------------- choose-an-email-marketing-tool
expand("choose-an-email-marketing-tool", en=[
    ("h2", "Five questions that pick the tool for you"),
    ("ol", [
        "<b>Do you need sign-up pages, a course or checkout too?</b> Yes → look at all-in-one platforms first. No → a dedicated email tool is simpler.",
        "<b>How big will your list be in 12 months?</b> Check each tool's price at that size, not just today's.",
        "<b>Do you need automations (welcome sequences, tags)?</b> Make sure the plan you'll actually use includes them.",
        "<b>How do you like to write?</b> Some editors are plain-text friendly, others are drag-and-drop designers. Try writing one email in each.",
        "<b>Does it connect to what you already use?</b> Your website, shop, forms or AI tools.",
    ]),
    ("h2", "Set up your sending domain (whichever tool you pick)"),
    ("p", "Big inbox providers now expect bulk senders to prove who they are. Most email tools guide you through this; it usually means adding a few records at the company where you bought your domain:"),
    ("table", ["Record", "What it does"], [
        ["SPF", "Lists which services may send email for your domain."],
        ["DKIM", "Adds a signature that proves the email wasn't changed and really came from you."],
        ["DMARC", "Tells inboxes what to do with emails that fail those checks, and sends you reports."],
    ]),
    ("tip", "Sending from a free address (like a Gmail address) through an email tool often lands in spam. A cheap domain of your own is one of the best investments for a list. See our <a href=\"/en/guides/email-deliverability/\">deliverability guide</a> for the steps."),
    ("h2", "Moving tools later"),
    ("ul", [
        "<b>Export your contacts</b> (with their tags) as a CSV file before you cancel anything.",
        "<b>Only import people who opted in</b>; your new tool may ask you to confirm this.",
        "<b>Rebuild your welcome sequence</b> and forms, and update every sign-up link (bio, website, pinned posts).",
        "<b>Warm up slowly:</b> send to your most engaged subscribers first for the first few emails.",
    ]),
    ("h2", "All-in-one or best-of-breed?"),
    ("table", ["", "All-in-one platform", "Separate specialised tools"], [
        ["Setup", "One account, everything connected", "Several accounts you connect yourself"],
        ["Cost", "Often lower while you're starting", "Can add up as you add tools"],
        ["Depth", "Good enough for most beginners", "Deeper features in each area"],
        ["Best for", "Solo creators and small businesses selling online", "Teams with specific needs in one area"],
    ]),
    ("faq", [
        ("What's the best free email marketing tool?", "It depends on what you need. Compare free-plan subscriber limits, whether automations are included, and whether you need pages or checkout too. The table above summarises the main options."),
        ("Can I switch email tools later?", "Yes. Most tools let you export your contacts. Plan an afternoon to rebuild forms and sequences, and update your sign-up links."),
        ("Do I need my own domain to send emails?", "It's strongly recommended. Emails from your own authenticated domain are more likely to reach the inbox than those from a free address."),
        ("Is Systeme.io good for email marketing?", "It covers email campaigns, newsletters and automations alongside pages, courses and checkout, which suits people who sell online. If you only need a newsletter, a dedicated email tool may feel simpler."),
    ]),
], zh=[
    ("h2", "回答 5 個問題，工具就選好了"),
    ("ol", [
        "<b>你也需要訂閱頁、課程或結帳嗎？</b>需要 → 先看一站式平台。不需要 → 專門的 email 工具比較單純。",
        "<b>12 個月後名單大概多大？</b>看每個工具在那個人數的價格，不只看現在。",
        "<b>需要自動化（歡迎信序列、標籤）嗎？</b>確認你真正會用的方案有包含。",
        "<b>你喜歡怎麼寫信？</b>有的編輯器適合純文字，有的是拖拉式設計。每個都試寫一封看看。",
        "<b>能不能串你已經在用的東西？</b>網站、商店、表單或 AI 工具。",
    ]),
    ("h2", "設定寄件網域（不管選哪個工具）"),
    ("p", "大型信箱服務現在會要求大量寄信的人證明身分。大部分 email 工具都會帶你設定，通常就是到你買網域的地方，加幾筆紀錄："),
    ("table", ["紀錄", "作用"], [
        ["SPF", "列出哪些服務可以用你的網域寄信。"],
        ["DKIM", "加上簽章，證明信件沒被改過、真的是你寄的。"],
        ["DMARC", "告訴收件方沒通過檢查的信要怎麼處理，並寄報告給你。"],
    ]),
    ("tip", "用免費信箱（例如 Gmail）透過 email 工具寄信，很常被分到垃圾郵件。花一點錢買自己的網域，是經營名單最值得的投資之一。步驟可以看我們的<a href=\"/zh/guides/email-deliverability/\">送達率指南</a>。"),
    ("h2", "之後要換工具怎麼辦？"),
    ("ul", [
        "<b>取消任何東西之前</b>，先把聯絡人（連同標籤）匯出成 CSV。",
        "<b>只匯入主動訂閱的人</b>；新工具可能會請你確認這點。",
        "<b>重建歡迎信序列和表單</b>，更新每一個訂閱連結（自介、網站、置頂貼文）。",
        "<b>慢慢暖身：</b>前幾封信先寄給最活躍的訂閱者。",
    ]),
    ("h2", "一站式平台，還是各自最強的工具？"),
    ("table", ["", "一站式平台", "分開的專門工具"], [
        ["設定", "一個帳號，全部串好", "好幾個帳號，自己串"],
        ["費用", "剛起步時通常比較低", "工具越加越多，費用會累積"],
        ["深度", "對大部分新手夠用", "每個領域的功能更深"],
        ["適合", "在網路上賣東西的個人創作者和小店家", "某個領域有特定需求的團隊"],
    ]),
    ("faq", [
        ("最好的免費 email 行銷工具是哪個？", "看你的需求。比較免費版的訂閱人數上限、有沒有自動化、需不需要頁面或結帳。上面的表格整理了主要選項。"),
        ("之後可以換 email 工具嗎？", "可以，大部分工具都能匯出聯絡人。預留一個下午重建表單和序列，記得更新訂閱連結。"),
        ("寄信一定要有自己的網域嗎？", "非常建議。用經過驗證的自有網域寄信，比用免費信箱更容易進到收件匣。"),
        ("Systeme.io 適合做 email 行銷嗎？", "它有 email 序列、電子報和自動化，加上頁面、課程和結帳，適合在網路上賣東西的人。如果你只需要電子報，專門的 email 工具可能更單純。"),
    ]),
])
