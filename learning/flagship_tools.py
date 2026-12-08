"""Flagship expansion (8 Dec 2026): Metricool beginner tour, Threads scheduling with Metricool, Epidemic Sound how-to.
Facts come from the existing guides and the tools' own pages; anything plan-related says to check current pricing."""
from flagship import expand

# ------------------------------------------------------------------------------------- what-is-metricool
expand("what-is-metricool", en=[
    ("h2", "A typical week in Metricool"),
    ("p", "Features are easier to judge when you see them in a routine. This is how a small business or creator usually uses it, in about two hours a week:"),
    ("table", ["When", "What you do in Metricool", "Time"], [
        ["Monday", "Look at last week's analytics: which 2 posts did best, and on which platform.", "15 min"],
        ["Monday", "Write and schedule the week's posts in the planning calendar, using the best-time suggestions.", "60 min"],
        ["Daily", "Open the inbox once or twice and reply to comments and messages from all networks.", "10 min"],
        ["Month end", "Generate a report for yourself or a client.", "15 min"],
    ]),
    ("h2", "Metricool vs posting inside each app"),
    ("table", ["", "Each app on its own", "Metricool"], [
        ["Scheduling", "Some apps have it, each works differently", "One calendar for all connected platforms"],
        ["Comments and messages", "Check every app separately", "One inbox for several networks"],
        ["Analytics", "Different numbers in different places", "One place, comparable across platforms, with reports"],
        ["Cost", "Free", "Free plan, paid plans for more brands and features"],
        ["Best for", "One platform, posting occasionally", "Two or more platforms, posting regularly"],
    ]),
    ("h2", "Getting the most from the free plan"),
    ("ul", [
        "<b>Use it for one brand properly</b> rather than spreading thin; the free plan is built for trying one brand.",
        "<b>Schedule your most important posts</b> first, since the free plan has a monthly limit on scheduled posts.",
        "<b>Check analytics weekly</b> while your history is short, and note your best posts somewhere you keep.",
        "<b>Upgrade only when a limit actually blocks you</b>: more brands, LinkedIn, longer history or team features.",
    ]),
    ("h2", "Mistakes people make in the first week"),
    ("ul", [
        "<b>Connecting the wrong account type.</b> Instagram needs a business or creator account for full features; switch in Instagram's settings first.",
        "<b>Scheduling a month on day one.</b> Start with one week, check how posts look on each platform, then scale up.",
        "<b>Automating replies.</b> Scheduling saves time; replying yourself is what builds the relationship.",
        "<b>Ignoring the preview.</b> Each platform crops and formats differently. Check the preview before scheduling.",
    ]),
    ("h2", "Who it's not for"),
    ("p", "If you post on one platform a few times a month, the app's own tools are probably enough and you don't need another account to manage. If you need deep social listening or enterprise approval chains across many teams, look at the Advanced or Custom plans, or a tool built for large companies."),
    ("faq", [
        ("Is Metricool free?", "Yes, there's a free plan for one brand, with a monthly limit on scheduled posts and a short analytics history. Paid plans add brands, unlimited scheduling and more. Check Metricool's pricing page for current limits."),
        ("Can Metricool post to Threads?", "Yes, Threads is one of the supported networks for scheduling. For Threads, Metricool currently focuses on publishing, so check its site for the latest on analytics."),
        ("Does scheduling with a tool hurt reach?", "Posts scheduled through official connections are published like any other post. What usually affects reach is the content and how people respond to it, so keep replying to comments yourself."),
        ("Can I manage clients' accounts?", "Yes. Each client is a separate brand. For team members and client approvals, see our guide to team access."),
        ("Is there a discount?", "With our promo code PIXPLAYSG, new accounts can try a paid plan free for 30 days (for accounts that have never had a paid plan)."),
    ]),
], zh=[
    ("h2", "用 Metricool 的一週長這樣"),
    ("p", "功能放進日常流程裡比較好判斷。小店家或創作者通常這樣用，一週大約兩小時："),
    ("table", ["時間", "在 Metricool 做什麼", "花多久"], [
        ["週一", "看上週數據：哪 2 篇表現最好、在哪個平台。", "15 分鐘"],
        ["週一", "在排程行事曆寫好、排好這週貼文，參考建議的最佳時段。", "60 分鐘"],
        ["每天", "打開收件匣一兩次，回覆各平台的留言和私訊。", "10 分鐘"],
        ["月底", "產出一份報告，給自己或客戶。", "15 分鐘"],
    ]),
    ("h2", "Metricool vs 在各個 App 裡發文"),
    ("table", ["", "各自用 App", "Metricool"], [
        ["排程", "有的 App 有，用法都不一樣", "所有連結的平台用同一個行事曆"],
        ["留言和私訊", "每個 App 分開看", "多個平台集中在一個收件匣"],
        ["數據", "數字散在不同地方", "集中在一處，可以跨平台比較，還能出報告"],
        ["費用", "免費", "有免費版，付費版有更多品牌和功能"],
        ["適合", "只經營一個平台、偶爾發文", "兩個以上平台、固定發文"],
    ]),
    ("h2", "把免費版用到最好"),
    ("ul", [
        "<b>專心經營一個品牌</b>，不要分散；免費版本來就是設計給一個品牌試用。",
        "<b>先排最重要的貼文</b>，因為免費版每月排程數量有上限。",
        "<b>每週看一次數據</b>，免費版的歷史紀錄比較短，把表現最好的貼文記在自己的地方。",
        "<b>真的被限制卡住才升級</b>：要更多品牌、LinkedIn、更長的數據紀錄或團隊功能時。",
    ]),
    ("h2", "第一週最常犯的錯"),
    ("ul", [
        "<b>連錯帳號類型。</b>Instagram 要是商業或創作者帳號才能用完整功能，先在 Instagram 設定裡切換。",
        "<b>第一天就排一整個月。</b>先排一週，看看每個平台呈現的樣子，再慢慢加量。",
        "<b>自動回覆留言。</b>排程是為了省時間；自己回留言才是建立關係的地方。",
        "<b>沒看預覽。</b>每個平台的裁切和格式都不同，排程前先看預覽。",
    ]),
    ("h2", "不適合誰？"),
    ("p", "如果你只經營一個平台、一個月發幾篇，App 自己的功能大概就夠了，不需要再多管一個帳號。如果你需要很深入的社群聆聽，或跨很多團隊的企業級審核流程，可以看 Advanced 或 Custom 方案，或專為大公司設計的工具。"),
    ("faq", [
        ("Metricool 免費嗎？", "有免費版，可以管一個品牌，每月排程數量有上限，數據歷史也比較短。付費版有更多品牌、無限排程等功能。最新限制以 Metricool 價格頁為準。"),
        ("Metricool 可以排程 Threads 嗎？", "可以，Threads 是支援排程的平台之一。Threads 的部分目前以發文為主，數據功能請看官網最新說明。"),
        ("用工具排程會影響觸及嗎？", "透過官方串接排程的貼文，發出去跟一般貼文一樣。真正影響觸及的通常是內容本身和大家的互動，所以留言還是要自己回。"),
        ("可以幫客戶管帳號嗎？", "可以，每個客戶是一個獨立的品牌。要加團隊成員或讓客戶審核，可以看我們的團隊權限教學。"),
        ("有優惠嗎？", "用我們的優惠碼 PIXPLAYSG，新帳號可以免費試用付費方案 30 天（限從沒用過付費方案的帳號）。"),
    ]),
])


# ------------------------------------------------------------------------------------- schedule-threads-posts-metricool
expand("schedule-threads-posts-metricool", en=[
    ("h2", "What a good week of Threads posts looks like"),
    ("p", "Scheduling only helps if the posts are worth reading. A simple mix that keeps an account useful without feeling like ads:"),
    ("table", ["Day", "Post type", "Example (for a café owner audience)"], [
        ["Mon", "Quick tip", "\"Put your opening hours in the first line of your bio. People check it before they visit.\""],
        ["Tue", "Question", "\"What's the one thing you wish customers asked you about?\""],
        ["Wed", "Mini how-to (3 steps)", "\"Answer Google reviews in 3 lines: thank, address, invite back.\""],
        ["Thu", "Myth vs fact", "\"Myth: you need to post every day. Fact: a steady rhythm matters more.\""],
        ["Fri", "Recommendation with link", "\"The tool I use to schedule a week of posts\" + guide link + disclosure."],
        ["Sat", "Behind the scenes (true, from your work)", "A photo of your actual setup or process."],
        ["Sun", "Poll or A/B question", "\"Which sign would make you walk in? A or B?\""],
    ]),
    ("tip", "Keep links to one or two posts a week. On most platforms, link-heavy accounts look like ads and often get less reach; the other posts build the trust that makes the link post work."),
    ("h2", "Threads-specific tips when scheduling"),
    ("ul", [
        "<b>Stay under 500 characters</b> per post. If you have more to say, add replies yourself after it goes live.",
        "<b>Vary your times by a few minutes</b> rather than posting at exactly the same minute every day.",
        "<b>Don't schedule and disappear.</b> Be around in the first hour to reply; that's when conversations start.",
        "<b>Recycle your best posts</b> after a few weeks with a new hook instead of writing everything from scratch.",
    ]),
    ("h2", "Troubleshooting"),
    ("table", ["Problem", "What to check"], [
        ["A post didn't go out", "Is the Threads connection still active in your brand settings? Reconnect if it expired, and check the post's status in the calendar."],
        ["The connection keeps dropping", "Changing your password or logging out of Threads can end the connection. Reconnect after any account security change."],
        ["The image looks cropped", "Check the preview before scheduling and use the sizes Threads displays well (square or vertical work for most)."],
        ["You hit the free plan limit", "Prioritise your most important posts, or upgrade if you post daily on several platforms."],
    ]),
    ("faq", [
        ("Can I schedule Threads posts for free?", "Yes, Metricool's free plan supports Threads scheduling, with a monthly limit on scheduled posts. Check the current limit on Metricool's pricing page."),
        ("Can I schedule replies or threads of several posts?", "Tools and features change often, so check Metricool's current Threads options. If a feature isn't available, post the main hook by schedule and add replies yourself."),
        ("What's the best time to post on Threads?", "It depends on your audience. Start with Metricool's suggested best times, keep a steady rhythm, and compare results after a few weeks."),
        ("How many Threads posts a day is safe?", "Quality and a natural rhythm matter more than volume. For most accounts a few posts a day is plenty, with links in only some of them."),
    ]),
], zh=[
    ("h2", "一週好的 Threads 貼文長怎樣？"),
    ("p", "排程只有在貼文值得看的時候才有用。這是一個簡單的組合，讓帳號有料、又不像廣告："),
    ("table", ["星期", "貼文類型", "例子（讀者是咖啡店老闆）"], [
        ["一", "小技巧", "「營業時間放在自介第一行，客人來之前都會先看。」"],
        ["二", "提問", "「你最希望客人問你什麼？」"],
        ["三", "迷你教學（3 步驟）", "「回 Google 評論 3 句話：謝謝、回應、邀請再來。」"],
        ["四", "迷思 vs 事實", "「迷思：一定要每天發文。事實：穩定的節奏更重要。」"],
        ["五", "推薦＋連結", "「我用來排一整週貼文的工具」＋教學連結＋揭露。"],
        ["六", "幕後（真實的工作畫面）", "你真正的工作環境或流程照片。"],
        ["日", "投票或二選一", "「哪個招牌會讓你想走進來？A 還是 B？」"],
    ]),
    ("tip", "連結一週放一兩篇就好。在大部分平台上，連結太多的帳號看起來像廣告，觸及常常會變少；其他貼文累積的信任，才讓有連結的那篇有效。"),
    ("h2", "排 Threads 時的小技巧"),
    ("ul", [
        "<b>每篇控制在 500 字以內</b>。想說更多，發出去之後自己在下面補留言。",
        "<b>每天的時間錯開幾分鐘</b>，不要每天都在同一分鐘發。",
        "<b>不要排完就消失。</b>發文後第一個小時在線上回留言，對話都是從那時候開始的。",
        "<b>重複利用表現最好的貼文</b>，幾週後換個開頭再發，不用每篇都從零開始寫。",
    ]),
    ("h2", "常見問題排解"),
    ("table", ["問題", "檢查什麼"], [
        ["貼文沒發出去", "品牌設定裡的 Threads 連結還有效嗎？過期就重新連結，再到行事曆看這篇的狀態。"],
        ["連結一直斷掉", "改密碼或登出 Threads 都可能讓連結失效。帳號安全設定有變動後，記得重新連結。"],
        ["圖片被裁掉", "排程前看預覽，用 Threads 顯示得好的尺寸（大多數用正方形或直式都可以）。"],
        ["免費版額度用完了", "先排最重要的貼文；如果每天都在好幾個平台發文，再考慮升級。"],
    ]),
    ("faq", [
        ("可以免費排程 Threads 嗎？", "可以，Metricool 免費版支援 Threads 排程，每月排程數量有上限，最新額度看 Metricool 價格頁。"),
        ("可以排程留言或串文嗎？", "工具的功能常常更新，請看 Metricool 目前 Threads 支援哪些選項。如果沒有，就排程主文，留言自己補。"),
        ("Threads 幾點發最好？", "看你的讀者。先用 Metricool 建議的最佳時段，保持穩定節奏，幾週後再比較成效。"),
        ("Threads 一天發幾篇比較安全？", "內容品質和自然的節奏比數量重要。大部分帳號一天幾篇就很夠，連結只放在其中幾篇。"),
    ]),
])


# ------------------------------------------------------------------------------------- how-to-use-epidemic-sound
expand("how-to-use-epidemic-sound", en=[
    ("h2", "Picking music that fits the video"),
    ("p", "The right track makes a video feel finished. A quick guide to matching music to what you're making:"),
    ("table", ["Video type", "Try searching", "Tip"], [
        ["Talking-head tips", "\"calm\", \"minimal\", \"lo-fi\"", "Low and steady under your voice; avoid tracks with vocals."],
        ["Product or food showcase", "\"upbeat\", \"happy\", \"acoustic\"", "Cut your shots on the beat for a polished feel."],
        ["Travel or lifestyle", "\"cinematic\", \"chill\", \"indie\"", "Use Adapt so the track ends with the video."],
        ["Before/after or reveal", "\"build up\", \"hype\", \"drop\"", "Place the reveal on the track's biggest moment."],
        ["Tutorial / screen recording", "\"background\", \"corporate\", \"ambient\"", "Keep it quiet; clarity of your voice comes first."],
    ]),
    ("h2", "Audio settings that make videos sound better"),
    ("ul", [
        "<b>Music under speech:</b> keep it clearly quieter than your voice, so every word is easy to hear, even on a phone speaker.",
        "<b>Fade in and out</b> instead of starting or stopping abruptly.",
        "<b>Remove vocals with stems</b> when you're talking over a track.",
        "<b>Check on a phone</b> before posting: most viewers will hear it there, not on studio speakers.",
    ]),
    ("h2", "Personal or business use: which subscription?"),
    ("p", "Epidemic Sound has different plans for creators publishing on their own channels and for businesses, brands and client work. What each plan covers (for example, ads or client productions) is set out on its pricing and licence pages, so check which one matches how you'll use the music before you choose."),
    ("warn", "If you make videos for a business, for paid ads or for clients, read the plan details carefully. Using a plan outside what it covers can lead to claims later."),
    ("h2", "If you still get a copyright claim"),
    ("ol", [
        "<b>Check the channel is connected</b> (safelisted) in your Epidemic Sound account.",
        "<b>Check the video was published while your subscription was active.</b>",
        "<b>Use Epidemic Sound's help pages</b> on clearing claims; they explain the current steps from your account.",
    ]),
    ("h2", "Who it's not for"),
    ("p", "If you only post a few quick trend videos using each app's built-in sounds, you may not need a subscription. It's most useful when you post regularly, use the same video on several platforms, or need music you can rely on for business content."),
    ("faq", [
        ("Can I use Epidemic Sound music on YouTube and earn money?", "Epidemic Sound is built for creators who publish on their own channels, including monetised ones, once the channels are connected. Check that your plan covers how you publish."),
        ("What happens to my videos if I cancel?", "According to Epidemic Sound, videos published while your subscription was active stay cleared after you cancel. New videos after cancelling aren't covered."),
        ("Can I use it for client videos?", "Client productions can be safelisted on the right plan. Check the plan details for business and client use."),
        ("Is there a free trial?", "Yes, there's a free trial. The length and what's included are shown on the sign-up screen."),
    ]),
], zh=[
    ("h2", "挑一首跟影片搭的音樂"),
    ("p", "對的音樂會讓影片有完成感。依照影片類型，可以這樣找："),
    ("table", ["影片類型", "可以搜尋", "小技巧"], [
        ["講話型的小技巧", "「calm」「minimal」「lo-fi」", "小聲、穩定地墊在人聲下面，避開有人聲的歌。"],
        ["商品或美食展示", "「upbeat」「happy」「acoustic」", "畫面跟著節拍切，看起來比較精緻。"],
        ["旅遊或生活", "「cinematic」「chill」「indie」", "用 Adapt 讓音樂跟影片一起結束。"],
        ["前後對比或揭曉", "「build up」「hype」「drop」", "把揭曉放在音樂最強的那一拍。"],
        ["教學／螢幕錄影", "「background」「corporate」「ambient」", "音樂放小聲，人聲清楚最重要。"],
    ]),
    ("h2", "讓影片聲音更好聽的設定"),
    ("ul", [
        "<b>有人聲時：</b>音樂要明顯比人聲小，就算用手機喇叭也能聽清楚每個字。",
        "<b>淡入淡出</b>，不要突然開始或突然停掉。",
        "<b>用 stems 拿掉人聲</b>，你要在音樂上講話的時候特別好用。",
        "<b>發文前用手機聽一次</b>：大部分觀眾是用手機聽，不是用專業喇叭。",
    ]),
    ("h2", "個人用還是商業用？選哪種方案"),
    ("p", "Epidemic Sound 給「在自己頻道發片的創作者」和「企業、品牌、接案」的方案不一樣。每個方案涵蓋什麼（例如廣告或客戶的影片），寫在它的價格頁和授權說明裡，選之前先確認哪個方案符合你使用音樂的方式。"),
    ("warn", "如果你幫企業做影片、投放付費廣告，或接案做客戶的影片，要仔細看方案說明。超出方案範圍使用，之後可能會收到版權聲明。"),
    ("h2", "如果還是收到版權聲明"),
    ("ol", [
        "<b>確認頻道已經連結</b>（加入白名單）到你的 Epidemic Sound 帳號。",
        "<b>確認影片是在訂閱有效期間發布的。</b>",
        "<b>看 Epidemic Sound 說明中心</b>關於解除版權聲明的頁面，裡面有從帳號操作的最新步驟。",
    ]),
    ("h2", "不適合誰？"),
    ("p", "如果你只是偶爾用 App 內建音樂拍幾支跟風影片，可能不需要訂閱。它最有用的情況是：固定發片、同一支影片要發好幾個平台，或做商業內容需要可靠的音樂來源。"),
    ("faq", [
        ("Epidemic Sound 的音樂可以用在 YouTube 營利嗎？", "Epidemic Sound 是為了在自己頻道發片的創作者設計的，頻道連結之後，營利頻道也可以用。請確認你的方案涵蓋你發布的方式。"),
        ("取消訂閱之後，舊影片會怎樣？", "根據 Epidemic Sound 的說明，訂閱期間發布的影片，取消後仍然有授權。取消之後新發的影片就不包含在內。"),
        ("可以用在客戶的影片嗎？", "用對的方案，客戶的影片也能加入白名單。商業和接案用途請看方案細節。"),
        ("有免費試用嗎？", "有，試用多久、包含什麼，註冊畫面上會寫。"),
    ]),
])
