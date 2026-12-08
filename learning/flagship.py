"""Flagship expansion (8 Dec 2026): the 10 money pages get deeper sections so each one fully answers its question.

New blocks are inserted before each guide's closing blocks (next / mission / cta), and the guide is marked as updated.
Same rules as every guide: facts only, no invented personal stories, no promised income, rates "check the current terms".
This file: the 4 affiliate-marketing guides. flagship_tools.py: Metricool x2 + Epidemic Sound.
flagship_email.py: email list, first funnel, choosing an email tool.
"""
from guides import GUIDES

UPDATED = "2026-12-08"
TAIL = ("next", "mission", "cta")


def expand(slug, en, zh, updated=UPDATED):
    g = GUIDES[slug]
    for lang, extra in (("en", en), ("zh", zh)):
        blocks = g[lang]["blocks"]
        cut = len(blocks)
        while cut > 0 and blocks[cut - 1][0] in TAIL:
            cut -= 1
        g[lang]["blocks"] = blocks[:cut] + extra + blocks[cut:]
    g["updated"] = updated


# ------------------------------------------------------------------------------------- what-is-affiliate-marketing
expand("what-is-affiliate-marketing", en=[
    ("h2", "How a click turns into a commission"),
    ("p", "Behind every affiliate link is a simple chain. It helps to know it, because most \"why didn't I get paid?\" questions come from one of these steps."),
    ("ol", [
        "<b>You share your link.</b> It looks like a normal link, with a code that says it came from you.",
        "<b>Someone clicks it.</b> The company's site saves a small note in their browser (a cookie) that says \"this visitor came from you\".",
        "<b>They buy or sign up within the tracking window.</b> Windows range from one day to a year or more, depending on the programme.",
        "<b>The sale is confirmed.</b> Many programmes wait until the refund period ends, so a sale today may be confirmed weeks later.",
        "<b>You get paid</b> once your confirmed earnings pass the programme's minimum payout, on its payment schedule.",
    ]),
    ("tip", "This is why you sometimes see clicks but no sales for a while: people often click, think about it, and come back later. As long as they use the same browser within the tracking window, the sale is still yours."),
    ("h2", "The words you'll see in every dashboard"),
    ("table", ["Term", "What it means"], [
        ["Commission rate", "The share of the sale you earn, e.g. 30%. Some programmes pay a fixed amount instead."],
        ["Cookie / tracking window", "How long after a click a purchase still counts for you."],
        ["Recurring commission", "You earn on every renewal while the customer keeps paying, not just the first payment."],
        ["Conversion rate", "Of the people who clicked, how many bought. Low traffic + good fit can still convert well."],
        ["Payout threshold", "The minimum balance before the programme pays you."],
        ["Excluded products", "Items that earn 0% or a lower rate. Always check the list before you recommend something."],
    ]),
    ("h2", "Where affiliate links fit (and where they don't)"),
    ("p", "Links work best where someone is already trying to solve a problem: a how-to guide, a comparison, a \"what I use for X\" page, or a reply to someone who asked. They work worst dropped into posts with no context, because nobody wakes up wanting to click a link."),
    ("table", ["Type of content", "Why it works for affiliate links"], [
        ["How-to guide", "The reader needs a tool to follow the steps; your link is the next step."],
        ["Comparison (A vs B)", "The reader is about to choose and wants an honest tiebreaker."],
        ["\"Tools I use\" page", "Easy to point people to whenever they ask."],
        ["Problem post on social media", "Solve part of it in the post, then point to the full guide."],
    ]),
    ("h2", "A realistic first year"),
    ("p", "Results vary too much to give numbers, but the shape is common. The first few months are mostly learning what your readers want. Small, irregular commissions usually appear once you have a handful of genuinely useful guides. Growth after that comes from more helpful content, better-matched recommendations, and people who trust you coming back."),
    ("ul", [
        "<b>Months 1–3:</b> pick a topic, publish consistently, join 2–3 programmes, learn which posts people save and share.",
        "<b>Months 4–6:</b> turn your best-performing topics into proper guides and comparisons; start an email list.",
        "<b>Months 7–12:</b> update and improve what works, drop what doesn't, add a programme only when readers ask about a tool.",
    ]),
    ("h2", "Who affiliate marketing is (and isn't) for"),
    ("ul", [
        "<b>Good fit:</b> you enjoy explaining things, you already use and compare tools, and you're fine building slowly alongside a job or study.",
        "<b>Poor fit:</b> you need money this month, or you don't want to create content regularly. Freelancing or tutoring gets you paid faster; see <a href=\"/en/guides/realistic-ways-to-earn-online/\">realistic ways to earn online</a>.",
    ]),
    ("faq", [
        ("Do I need a website to start affiliate marketing?", "No. Many people start on a social platform or with an email list. A simple website helps later because guides on it can be found on Google for years, and you control it if a platform changes its rules."),
        ("Do I need many followers?", "No. A small audience that trusts you on one topic is worth more than a large, mixed one. Some programmes ask about your audience when you apply, but many approve beginners."),
        ("Does the buyer pay more because of my link?", "Normally no. The company pays your commission from its marketing budget, so the buyer pays the usual price."),
        ("How do I get paid?", "Each programme pays on its own schedule (often monthly) by bank transfer, PayPal or similar, once you pass its minimum payout. Check the payment section of the programme's terms."),
        ("Do I have to pay tax on affiliate income?", "In most countries, yes, it counts as income even when it's small. Check your local rules or ask an accountant."),
    ]),
], zh=[
    ("h2", "一次點擊，怎麼變成一筆佣金？"),
    ("p", "每個推薦連結背後都是同一條流程。搞懂它很有用，因為大部分「為什麼我沒拿到佣金？」的問題，都卡在其中一步。"),
    ("ol", [
        "<b>你分享連結。</b>看起來跟一般連結一樣，只是多了一段代表「從你這裡來」的代碼。",
        "<b>有人點進去。</b>對方網站會在他的瀏覽器存一個小紀錄（cookie），記住「這位訪客是你帶來的」。",
        "<b>他在追蹤期內購買或註冊。</b>追蹤期從一天到一年以上都有，看各家計畫規定。",
        "<b>訂單確認。</b>很多計畫要等退款期過了才算數，所以今天的訂單，可能幾週後才確認。",
        "<b>拿到佣金。</b>確認的金額超過最低出款門檻後，依照計畫的付款時間發放。",
    ]),
    ("tip", "這也是為什麼有時候有點擊、卻一陣子沒有成交：很多人點進去看看、想一想，過幾天才回來買。只要是同一個瀏覽器、在追蹤期內，這筆還是算你的。"),
    ("h2", "後台一定會看到的幾個名詞"),
    ("table", ["名詞", "意思"], [
        ["佣金比例", "你分到的比例，例如 30%。有些計畫是固定金額。"],
        ["Cookie／追蹤期", "點擊之後，多久內購買還算你的。"],
        ["月月分潤（recurring）", "客人每續訂一次你就分一次，不只第一筆。"],
        ["轉換率", "點擊的人裡面，有多少人真的買。流量不大但很對味，轉換率一樣可以很好。"],
        ["出款門檻", "累積到多少金額，計畫才會付款給你。"],
        ["排除商品", "佣金 0% 或比較低的商品。推薦之前一定先查清單。"],
    ]),
    ("h2", "推薦連結放哪裡最有用？"),
    ("p", "連結放在「對方正在解決問題」的地方效果最好：教學文、比較文、「我用什麼做 X」的頁面，或回覆有人問的問題。最沒用的是沒頭沒尾地丟在貼文裡，因為沒有人一早起來就想點連結。"),
    ("table", ["內容類型", "為什麼適合放推薦連結"], [
        ["教學文", "讀者要照著做就需要工具，你的連結就是下一步。"],
        ["比較文（A vs B）", "讀者正在二選一，需要一個誠實的參考。"],
        ["「我在用的工具」頁", "有人問的時候，直接丟這一頁就好。"],
        ["社群上的問題貼文", "貼文裡先解決一部分，再帶到完整教學。"],
    ]),
    ("h2", "第一年比較實際的樣子"),
    ("p", "每個人的結果差很多，所以我們不給數字，但大致的節奏很常見：前幾個月主要在摸索讀者想要什麼；累積幾篇真正有用的教學之後，才會開始出現零星的小額佣金；之後的成長，來自更多有幫助的內容、更對味的推薦，以及信任你、會回來的人。"),
    ("ul", [
        "<b>第 1–3 個月：</b>選定主題、穩定發文、加入 2–3 個計畫，觀察哪些內容大家會收藏、分享。",
        "<b>第 4–6 個月：</b>把表現最好的主題寫成完整教學和比較文，開始經營 email 名單。",
        "<b>第 7–12 個月：</b>更新、強化有效的內容，砍掉沒用的；讀者真的在問某個工具時，才加入新的計畫。",
    ]),
    ("h2", "適合誰？不適合誰？"),
    ("ul", [
        "<b>適合：</b>喜歡解釋東西、平常就會用工具也會比較，願意一邊上班或上學一邊慢慢累積的人。",
        "<b>不太適合：</b>這個月就需要錢，或不想固定做內容的人。接案或家教拿到錢比較快，可以看<a href=\"/zh/guides/realistic-ways-to-earn-online/\">在家賺錢的實際方法</a>。",
    ]),
    ("faq", [
        ("做聯盟行銷一定要有網站嗎？", "不用。很多人從社群平台或 email 名單開始。之後有個簡單的網站會很有幫助：網站上的教學可以在 Google 被找到好幾年，平台改規則時也不怕。"),
        ("一定要很多粉絲嗎？", "不用。一小群在某個主題上信任你的人，比一大群什麼都看的粉絲更有價值。有些計畫申請時會問你的受眾，但很多計畫也接受新手。"),
        ("透過我的連結買，對方會比較貴嗎？", "一般不會。佣金是廠商從行銷預算付的，買家付的是原本的價格。"),
        ("佣金怎麼領？", "每個計畫有自己的付款時間（常見是每月一次），超過最低門檻後用銀行轉帳、PayPal 等方式付款。細節看計畫條款裡的付款說明。"),
        ("聯盟收入要繳稅嗎？", "大部分國家都要，金額小也算收入。請查你所在地的規定，或問會計師。"),
    ]),
])


# ------------------------------------------------------------------------------------- affiliate-marketing-step-by-step
expand("affiliate-marketing-step-by-step", en=[
    ("h2", "A worked example: one topic, start to finish"),
    ("p", "To make the plan concrete, here's how the six steps could look for one made-up but realistic topic: <b>\"simple tools for home tutors\"</b>. Swap in your own topic; the shape stays the same."),
    ("table", ["Step", "What it looks like for this topic"], [
        ["1 · Topic and reader", "Home tutors (primary and secondary) who want to look professional online and save admin time."],
        ["2 · Home", "Threads for quick tips, plus a simple page that collects the full guides."],
        ["3 · Tools already used", "A scheduling app, a design tool for worksheets, an email tool for parent updates."],
        ["4 · Programmes", "The 2–3 of those tools that have affiliate programmes with fair terms."],
        ["5 · Posts", "\"How I plan a term of lessons in an hour\" (no link) · \"5 worksheet layouts parents like\" (no link) · \"The tool I use to send parent updates\" (link + disclosure)."],
        ["6 · Review at 90 days", "Notice that admin-time posts get saved most, so next month leans into admin."],
    ]),
    ("h2", "Your first month, week by week"),
    ("table", ["Week", "Focus", "Done when…"], [
        ["1", "Topic, reader, home", "You can say \"I help [reader] with [problem]\" in one sentence."],
        ["2", "Tool list + programme applications", "You've applied to 2–3 programmes and saved your links in one note."],
        ["3", "First 6 posts (4 help, 2 recommendation)", "They're scheduled, not just drafted."],
        ["4", "First guide page", "One longer how-to exists that your posts can point to."],
    ]),
    ("tip", "Scheduling the posts is what makes week 3 stick. If you use Threads, our guide to <a href=\"/en/guides/schedule-threads-posts-metricool/\">scheduling a week of Threads posts</a> shows the whole batch-in-one-sitting routine."),
    ("h2", "How to write a recommendation post that doesn't feel like an ad"),
    ("ol", [
        "<b>Start with the problem</b>, in the reader's words: \"Sending the same update to 20 parents every week?\"",
        "<b>Show your fix</b> in 2–3 concrete steps, so the post is useful even if nobody clicks.",
        "<b>Name the tool</b> and say honestly who it's for and who doesn't need it.",
        "<b>Link once</b>, with the disclosure next to it, and invite questions in the replies.",
    ]),
    ("copy", "Template: recommendation post", "[Problem in one line, in the reader's words]\n\nWhat works for me:\n1. [step]\n2. [step]\n3. [step]\n\nI do step [x] with [tool]. Good if [who it suits]. Skip it if [who doesn't need it].\n\nFull guide: [link] (affiliate link: I may earn a commission at no extra cost to you)"),
    ("h2", "How to know what's working"),
    ("ul", [
        "<b>Use each programme's dashboard</b> for clicks and sales. Many let you add a label to links (often called a sub-ID), so you can tell which post or page a click came from.",
        "<b>Track your own pages</b> with simple analytics, so you can see which guides people actually read.",
        "<b>Keep one sheet:</b> date, post, link used, clicks, sales. Ten minutes a month is enough to spot patterns.",
    ]),
    ("h2", "Common mistakes (and the fix)"),
    ("table", ["Mistake", "Fix"], [
        ["Joining 15 programmes on day one", "Two or three you can talk about naturally."],
        ["Linking a product you haven't checked", "Read the terms and the excluded-products list first."],
        ["Copying other people's \"best of\" lists", "Recommend what you use, and say why."],
        ["Only posting on one platform you don't control", "Add an email list or a simple site early."],
    ]),
    ("faq", [
        ("How many hours a week does this take?", "A steady beginner pace is around 3–5 hours a week: one evening to write and schedule posts, plus short daily check-ins to reply. Less is fine; consistency matters more than volume."),
        ("Can I do this without showing my face?", "Yes. Written guides, screenshots, screen recordings and templates all work without being on camera."),
        ("What if a programme rejects me?", "It's common for new channels. Keep publishing, then reapply in a couple of months, or start with programmes that approve anyone."),
        ("Should I buy a course to learn affiliate marketing?", "You don't need one to start. If you do buy, avoid anyone who sells mainly with income screenshots or promises fast passive income."),
    ]),
], zh=[
    ("h2", "實際走一遍：同一個主題，從頭到尾"),
    ("p", "為了讓計畫更具體，我們用一個虛構但很真實的主題示範六個步驟：<b>「家教老師用的簡單工具」</b>。換成你自己的主題，結構都一樣。"),
    ("table", ["步驟", "放在這個主題上的樣子"], [
        ["1 · 主題和讀者", "國小、國高中的家教老師，想在網路上看起來專業一點，也想少花時間在行政上。"],
        ["2 · 內容的家", "用 Threads 分享小技巧，再加一個整理完整教學的簡單頁面。"],
        ["3 · 已經在用的工具", "排程 App、做講義的設計工具、寄家長通知的 email 工具。"],
        ["4 · 推廣計畫", "上面這些工具裡，有推廣計畫、條件也合理的 2–3 個。"],
        ["5 · 發文", "「我怎麼一小時排好一整學期的課」（不放連結）·「家長最喜歡的 5 種講義版面」（不放連結）·「我用來寄家長通知的工具」（放連結＋揭露）。"],
        ["6 · 90 天後檢查", "發現「省行政時間」的貼文最多人收藏，下個月就多寫這類。"],
    ]),
    ("h2", "第一個月，一週一週來"),
    ("table", ["週", "重點", "完成的標準"], [
        ["1", "主題、讀者、內容的家", "可以用一句話說出「我幫 [讀者] 解決 [問題]」。"],
        ["2", "列工具＋申請計畫", "已經申請 2–3 個計畫，連結都存在同一個筆記裡。"],
        ["3", "前 6 篇貼文（4 篇幫忙、2 篇推薦）", "已經排程好，不只是草稿。"],
        ["4", "第一篇教學頁", "有一篇比較完整的教學，讓貼文可以帶過去。"],
    ]),
    ("tip", "第 3 週能不能撐下去，關鍵在「排程」。用 Threads 的話，可以看<a href=\"/zh/guides/schedule-threads-posts-metricool/\">一次排好一週 Threads 貼文</a>，一次坐下來就搞定一整週。"),
    ("h2", "推薦貼文怎麼寫，才不像廣告？"),
    ("ol", [
        "<b>從問題開始</b>，用讀者自己的話：「每週都要寄一樣的通知給 20 位家長？」",
        "<b>寫出你的解法</b>，2–3 個具體步驟，讓沒點連結的人也有收穫。",
        "<b>說出工具名稱</b>，誠實講適合誰、誰其實不需要。",
        "<b>連結只放一次</b>，揭露放在旁邊，再邀請大家在留言發問。",
    ]),
    ("copy", "範本：推薦貼文", "[一句話講問題，用讀者的口吻]\n\n我的做法：\n1. [步驟]\n2. [步驟]\n3. [步驟]\n\n第 [x] 步我用 [工具]。適合 [誰]，如果你是 [誰] 就不需要。\n\n完整教學：[連結]（推薦連結：透過它購買我可能獲得佣金，你不用多付錢）"),
    ("h2", "怎麼知道什麼有效？"),
    ("ul", [
        "<b>看各計畫的後台</b>的點擊和成交。很多計畫可以在連結加標籤（常叫 sub-ID），分得出是哪篇貼文、哪個頁面帶來的。",
        "<b>自己的頁面</b>裝簡單的流量分析，看大家真的在讀哪些教學。",
        "<b>做一張表：</b>日期、貼文、用的連結、點擊、成交。一個月花十分鐘，就看得出規律。",
    ]),
    ("h2", "常見錯誤和解法"),
    ("table", ["錯誤", "解法"], [
        ["第一天就加入 15 個計畫", "先選 2–3 個你聊得自然的。"],
        ["推薦沒查過的商品", "先看條款和排除商品清單。"],
        ["照抄別人的「推薦清單」", "推薦你自己在用的，說出原因。"],
        ["只經營一個你控制不了的平台", "早點開始 email 名單或簡單的網站。"],
    ]),
    ("faq", [
        ("一週要花多少時間？", "新手穩定的步調大約一週 3–5 小時：一個晚上寫好、排好貼文，加上每天幾分鐘回留言。少一點也沒關係，持續比量重要。"),
        ("不露臉可以做嗎？", "可以。文字教學、截圖、螢幕錄影、模板，都不用上鏡頭。"),
        ("申請計畫被拒絕怎麼辦？", "新帳號很常見。繼續發文，過一兩個月再申請，或先從不用審核的計畫開始。"),
        ("要不要買課學聯盟行銷？", "開始不需要。真的要買，避開主要拿收入截圖賣課、或保證快速被動收入的人。"),
    ]),
])


# ------------------------------------------------------------------------------------- how-to-choose-affiliate-programs
expand("how-to-choose-affiliate-programs", en=[
    ("h2", "Read the terms in 10 minutes: what to look for"),
    ("p", "Every programme has a terms page. Most of it is standard, but a few lines decide whether it's worth your time. Search the page for these:"),
    ("table", ["Look for", "Why it matters"], [
        ["Commission rate by category", "Rates often differ by product type. Some categories pay much less."],
        ["Excluded or special-rate products", "Popular items are sometimes excluded (0%) or paid at a lower rate. Recommend those and you earn little or nothing."],
        ["Tracking window", "Longer windows give you credit when people take time to decide."],
        ["Last-click or first-click", "Most programmes credit the last affiliate link clicked before the purchase."],
        ["Refunds and cancellations", "Commissions on refunded orders are usually reversed."],
        ["Payout threshold and method", "A high threshold can mean months before your first payment."],
        ["Where you may promote", "Some ban paid ads on the brand's name, coupon sites, or links in emails."],
    ]),
    ("warn", "Check the excluded and special-rate lists before every recommendation, not just when you join. Programmes update them, and a product you promoted last month may earn nothing today."),
    ("h2", "Compare programmes side by side"),
    ("p", "Before you choose, put your shortlist in one simple table. Here's the template we use; fill it from each programme's own terms page:"),
    ("table", ["", "Programme A", "Programme B", "Programme C"], [
        ["Fits my readers' problem?", "", "", ""],
        ["I've used it / would use it", "", "", ""],
        ["Commission type and rate", "", "", ""],
        ["Excluded products to avoid", "", "", ""],
        ["Tracking window", "", "", ""],
        ["Free trial or free plan for readers", "", "", ""],
        ["Payout threshold and method", "", "", ""],
    ]),
    ("tip", "A free plan or free trial on the reader's side matters more than it looks. People sign up much more easily when they can try first, so a lower rate on a tool with a free plan often earns more than a high rate on one without."),
    ("h2", "When to add (or drop) a programme"),
    ("ul", [
        "<b>Add one</b> when readers keep asking about a tool, or when you already use it in a guide you're writing.",
        "<b>Drop one</b> when you'd no longer recommend the product, its terms got worse, or readers report problems with it.",
        "<b>Review twice a year:</b> rates, excluded lists and the product itself change.",
    ]),
    ("h2", "Disclose every programme the same way"),
    ("p", "Whatever programmes you join, say clearly on your page that it contains affiliate links, close to the link and in the language of the page. One honest, consistent sentence is better than a hidden disclaimer at the bottom."),
    ("faq", [
        ("Is a higher commission rate always better?", "No. A product your readers actually want, with a free trial and a good reputation, usually earns more than a high-rate product nobody needs."),
        ("How many programmes should a beginner join?", "Two or three that fit your topic. You can add more once you know what your readers ask for."),
        ("Can I promote competing products?", "Usually yes, and comparisons are useful to readers. Check each programme's terms for any restrictions."),
        ("What's the difference between an affiliate network and a programme?", "A programme is run by the brand itself. A network hosts many brands' programmes in one dashboard with combined payouts."),
    ]),
], zh=[
    ("h2", "10 分鐘看懂條款：要找哪幾行？"),
    ("p", "每個計畫都有條款頁，大部分是制式內容，但有幾行決定了值不值得做。在頁面上搜尋這些："),
    ("table", ["找什麼", "為什麼重要"], [
        ["各類別的佣金比例", "不同商品類型的比例常常不一樣，有些類別低很多。"],
        ["排除商品或特殊比例商品", "熱門商品有時候是 0%（排除）或比較低的比例。推了它們，可能幾乎拿不到。"],
        ["追蹤期", "追蹤期越長，考慮比較久才買的人也算你的。"],
        ["最後點擊或第一次點擊", "大部分計畫算給購買前最後一個被點的推薦連結。"],
        ["退款和取消", "被退款的訂單，佣金通常會被扣回。"],
        ["出款門檻和方式", "門檻太高，可能好幾個月才領得到第一筆。"],
        ["可以在哪裡推廣", "有些禁止用品牌名稱下廣告、放在折扣碼網站或 email 裡。"],
    ]),
    ("warn", "每次推薦之前都要查排除和特殊比例清單，不是只有加入時看一次。計畫會更新清單，上個月推的商品，今天可能變成 0%。"),
    ("h2", "把計畫放在一起比"),
    ("p", "決定之前，把候選名單放進同一張表。這是我們用的範本，照每個計畫的官方條款填："),
    ("table", ["", "計畫 A", "計畫 B", "計畫 C"], [
        ["符合讀者的問題？", "", "", ""],
        ["我用過／願意用", "", "", ""],
        ["佣金類型和比例", "", "", ""],
        ["要避開的排除商品", "", "", ""],
        ["追蹤期", "", "", ""],
        ["讀者有免費方案或試用？", "", "", ""],
        ["出款門檻和方式", "", "", ""],
    ]),
    ("tip", "讀者那邊有沒有免費方案或試用，比你想的重要。能先試用，大家註冊的意願高很多；所以有免費方案、比例低一點的工具，常常比比例高但沒得試的賺得多。"),
    ("h2", "什麼時候加入、什麼時候退出？"),
    ("ul", [
        "<b>加入：</b>讀者一直在問某個工具，或你正在寫的教學本來就會用到它。",
        "<b>退出：</b>你不會再推薦這個產品、條件變差了，或讀者回報它有問題。",
        "<b>一年檢查兩次：</b>比例、排除清單和產品本身都會變。",
    ]),
    ("h2", "每個計畫都用同樣的方式揭露"),
    ("p", "不管加入哪些計畫，都在頁面上清楚寫出這裡有推薦連結，放在連結附近、用頁面的語言。一句誠實、一致的話，比藏在頁尾的免責聲明好得多。"),
    ("faq", [
        ("佣金比例越高越好嗎？", "不一定。讀者真的需要、有免費試用、評價好的產品，通常比比例高但沒人要的產品賺得多。"),
        ("新手要加入幾個計畫？", "先選 2–3 個跟主題相符的。知道讀者在問什麼之後，再慢慢加。"),
        ("可以推廣互相競爭的產品嗎？", "通常可以，而且比較文對讀者很有幫助。記得查每個計畫的條款有沒有限制。"),
        ("聯盟網絡和推廣計畫差在哪？", "推廣計畫是品牌自己經營的；聯盟網絡則是把很多品牌的計畫放在同一個後台，合併付款。"),
    ]),
])


# ------------------------------------------------------------------------------------- realistic-ways-to-earn-online
expand("realistic-ways-to-earn-online", en=[
    ("h2", "Your first 30 days on each path"),
    ("p", "Picking a path is easier when you can see the first month. These are starting plans, not guarantees; adjust the pace to your week."),
    ("table", ["Path", "Week 1", "Weeks 2–4"], [
        ["Freelancing", "Choose one narrow service and make 3 samples.", "List it on a marketplace, set a starter price, reply fast, ask early buyers for reviews."],
        ["Tutoring / coaching", "Decide subject, level and format (online or in person).", "Tell your network, list on a tutoring platform, prepare a reusable lesson template."],
        ["Virtual assistant", "List 3 tasks you do well (inbox, scheduling, data entry).", "Offer a small trial package to a local business or a creator you follow."],
        ["Digital product", "Ask 10 people in your niche what they're stuck on.", "Make the smallest useful version (a checklist or template), sell it, collect feedback."],
        ["Affiliate content", "Pick a topic and list the tools you already use.", "Publish helpful posts 3 times a week, join 2–3 programmes, start one guide page."],
    ]),
    ("h2", "What it costs to start"),
    ("ul", [
        "<b>Money:</b> most paths can start at or near zero with free plans: a free marketplace profile, a free email tool, a free design tool.",
        "<b>Time:</b> the real cost. Plan for a few focused hours a week for at least three months before you judge the result.",
        "<b>Skills:</b> you can learn as you go, but pick a path that starts from something you're already decent at.",
    ]),
    ("h2", "Combining paths (the usual long-term shape)"),
    ("p", "Many people who earn steadily online end up with two or three paths that feed each other. A freelancer writes guides about their tools and earns affiliate commissions on them. A tutor turns their best lessons into a template pack. The questions clients ask become the content; the content brings new clients."),
    ("tip", "Start with one. Add the second only when the first runs without much thought, usually after a few months."),
    ("h2", "How to protect your time and money"),
    ("ul", [
        "<b>Keep a simple record</b> of income and costs from day one. It makes tax time much easier.",
        "<b>Use the platform's own payment system</b> on marketplaces; requests to pay or be paid outside it are a common scam pattern.",
        "<b>Don't quit a job</b> on the strength of one good month. Wait until income is steady over several months.",
    ]),
    ("faq", [
        ("What is the fastest realistic way to earn online?", "Usually a service you can already do: freelancing, tutoring or assistant work. Clients pay for results now, so it doesn't need an audience first."),
        ("Can I earn online with no skills?", "Most paths need some skill, but many can be learned in weeks. Start with something close to what you already do well, and learn the rest while you work."),
        ("Is affiliate marketing passive income?", "Not at the start. It takes regular work to build helpful content. Some of that content can keep earning later, which is where the \"passive\" part comes from."),
        ("How do I spot an online income scam?", "Big promises, upfront fees, pressure to decide fast, income screenshots as the main proof, and money that mainly comes from recruiting others are all warning signs."),
    ]),
], zh=[
    ("h2", "每條路的第一個 30 天"),
    ("p", "看得到第一個月長什麼樣子，比較好選路。下面是起步計畫，不是保證，照你自己的時間調整節奏。"),
    ("table", ["路線", "第 1 週", "第 2–4 週"], [
        ["接案", "選一項很具體的服務，做 3 個作品範例。", "上架到接案平台、訂一個起步價、訊息回快一點，請早期客人留評價。"],
        ["家教／教練", "決定科目、程度和形式（線上或實體）。", "告訴身邊的人、上家教平台、準備一份可以重複用的教案範本。"],
        ["虛擬助理", "列出 3 件你很擅長的事（信箱整理、排行程、資料輸入）。", "對一間在地小店或你追蹤的創作者，提供小小的試用方案。"],
        ["數位商品", "問 10 個同領域的人，他們卡在哪裡。", "做出最小但有用的版本（清單或模板），開始賣，收集回饋。"],
        ["聯盟內容", "選一個主題，列出你已經在用的工具。", "一週發 3 篇有幫助的貼文、加入 2–3 個計畫、做出第一篇教學頁。"],
    ]),
    ("h2", "開始要花多少成本？"),
    ("ul", [
        "<b>錢：</b>大部分路線都能用免費方案起步，接近零成本：免費的接案平台帳號、免費的 email 工具、免費的設計工具。",
        "<b>時間：</b>真正的成本。至少規劃三個月、每週幾個小時專心做，再來評估結果。",
        "<b>技能：</b>可以邊做邊學，但最好從你本來就還不錯的事情開始。",
    ]),
    ("h2", "多條路一起走（長期常見的樣子）"),
    ("p", "很多在網路上穩定有收入的人，最後都是兩三條路互相帶動。接案的人寫自己用的工具教學，賺聯盟佣金；家教把最好的課變成一套模板。客人問的問題變成內容，內容再帶來新客人。"),
    ("tip", "先從一條開始。等第一條不太需要花腦筋就能運作（通常是幾個月後），再加第二條。"),
    ("h2", "保護你的時間和錢"),
    ("ul", [
        "<b>從第一天就記帳</b>，收入、支出都記，報稅時會輕鬆很多。",
        "<b>在接案平台上用平台自己的付款系統</b>；要求在平台外付款或收款，是很常見的詐騙手法。",
        "<b>不要因為一個月賺得不錯就辭職</b>，等收入連續幾個月都穩定再說。",
    ]),
    ("faq", [
        ("最快、又實際的網路賺錢方式是什麼？", "通常是你本來就會的服務：接案、家教、助理工作。客人為了眼前的結果付錢，不需要先有粉絲。"),
        ("沒有技能也能在網路上賺錢嗎？", "大部分路線需要一點技能，但很多幾週就學得會。從接近你擅長的事開始，其他的邊做邊學。"),
        ("聯盟行銷是被動收入嗎？", "一開始不是。要持續做出有幫助的內容。之後有些內容能一直帶來收入，「被動」指的是這一段。"),
        ("怎麼分辨網路賺錢詐騙？", "誇大的承諾、要先付費、催你快點決定、主要拿收入截圖當證明、收入主要來自拉人，都是警訊。"),
    ]),
])

import flagship_tools  # noqa: E402,F401
import flagship_email  # noqa: E402,F401
