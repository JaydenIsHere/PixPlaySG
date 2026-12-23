"""How to hire an AI video creator on Fiverr (23 Dec 2026).

Checked 23 Dec 2026. Prices: live Fiverr gig titles seen in search ($10-$50 for a short clip) and jameskosloff.com's guide, updated
7 Dec 2026 (freelancers about $5-$200 a gig, done-for-you studio $100-$200 a video, app $6-$11 a render, filmed creator $150-$300).
Copyright: coverr.co, 25 Aug 2026 (US position on purely AI-made work). Labels: TikTok's rule as quoted by Hootsuite; Meta's wording is
"may require". Fiverr's own terms page blocks automated reading, so rights are described as "usually" + "ask before you order".
No Fiverr rule on sellers disclosing AI was found: the guide tells buyers to ask. No first-hand claims.
"""
from brand_links import BRANDS
from guides import guide

FV = BRANDS["Fiverr"]["ref"]  # used exactly as given by the owner
COST = "https://jameskosloff.com/guides/ai-ugc-ad-cost"
RIGHTS = "https://coverr.co/blog/is-ai-generated-video-copyright-free-2026"
LABEL = "https://blog.hootsuite.com/ai-disclosure-policy-for-tiktok/"


def a(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


BRIEF_EN = """Product or service: [one line + link]
Who should watch: [e.g. parents buying a birthday cake in the next 2 weeks]
The one thing they should remember: [...]
What they should do next: [visit the page / send a message / book]

Type: [AI presenter / AI product video / animated scenes / my own footage + AI shots]
Length and size: [15-20 seconds], 9:16 vertical
First 3 seconds: [the line or the picture]
Script: [attached / please write it, I approve before you generate anything]
Voice and language: [English, Singapore accent / Taiwan Mandarin]
Must be exact: [product shape, logo, colour, price, name pronunciation]
Please avoid: [fake customers, before/after claims, famous faces, music without a licence]

What I need back: MP4 without watermark, a version without captions, the script, and a list of tools and music used
Budget: [range]   Deadline: [date]   Revisions: [2 rounds]"""

BRIEF_ZH = """產品或服務：[一句話＋連結]
想給誰看：[例如：兩週內要買生日蛋糕的爸媽]
看完只要記得一件事：[...]
下一步要做什麼：[看網頁／傳訊息／預約]

類型：[AI 主持人／AI 產品影片／動畫場景／我的素材＋AI 畫面]
長度和尺寸：[15–20 秒]，9:16 直式
前 3 秒：[第一句話或畫面]
腳本：[附上／請你寫，生成影片前先給我確認]
聲音和語言：[台灣華語／新加坡口音英文]
一定要正確：[產品外型、Logo、顏色、價格、名字的唸法]
請避免：[假客人、誇大的前後對比、名人的臉、沒有授權的音樂]

我需要收到：無浮水印 MP4、一個沒有字幕的版本、腳本，以及使用的工具和音樂清單
預算：[範圍]　截止日：[日期]　修改：[2 次]"""

ASK_EN = """Hi! I like your [specific video in your portfolio].
I need [one 15-second AI product video] for [my business, one line]. Before I order:

1. Which AI tools do you use, and does your plan allow commercial use and paid ads?
2. Can you show me one video where the product had to look exactly right?
3. Will I approve the script and a still image before you generate the video?
4. If hands, text or my logo look wrong, is fixing that included?
5. Where do the voice, face and music come from?
6. Will I get full rights to use the final video, and is that in the order?

Thanks!"""

ASK_ZH = """你好！我很喜歡你作品集裡的 [某支影片]。
我需要 [一支 15 秒的 AI 產品影片]，用在 [我的生意，一句話]。下單前想先請教：

1. 你用哪些 AI 工具？你的方案可以商用和投放廣告嗎？
2. 可以看一支「產品必須完全正確」的作品嗎？
3. 生成影片之前，我可以先確認腳本和一張靜態圖嗎？
4. 如果手、文字或 Logo 有錯，修正有包含在內嗎？
5. 聲音、人臉和音樂是從哪裡來的？
6. 我可以完整使用最後的影片嗎？會寫在訂單裡嗎？

謝謝！"""

FIX_EN = """Thanks for the first version! Please change:
0:02 - the bottle label is misspelled. It should read "[...]"
0:05 - her left hand has an extra finger. Please regenerate or cut away
0:09 - the voice says "[...]" but the name is pronounced "[...]"
0:12 - the cake looks bigger than the real one. Please match photo 3
Ending - hold on the price for one more second
The opening is great, please keep it."""

FIX_ZH = """謝謝第一版！請幫我修改：
0:02 瓶身的字拼錯了，應該是「[...]」
0:05 左手多一根手指，請重新生成或換個畫面
0:09 旁白唸成「[...]」，正確唸法是「[...]」
0:12 蛋糕看起來比實際大，請對照第 3 張照片
結尾：價格多停留一秒
開場很棒，請保留。"""

guide("hire-an-ai-video-creator-on-fiverr", None, 10, "2026-12-23", kind="workflow", mission="content",
en={
    "title": "How to hire an AI video creator on Fiverr (without paying for a video you can't use)",
    "desc": "What AI video creators really do, what it costs, when to hire a person instead, the questions to ask before you order, and a brief you can copy.",
    "blocks": [
        ("p", "You've tried making an AI video yourself. The first clip looked amazing. Then your logo melted, the hand had six fingers, and the bottle changed shape halfway through. Three evenings later you still had nothing to post."),
        ("p", "That's why people hire AI video creators. The tools are easy to open, but getting 15 seconds that look right, sound right and actually sell something still takes skill. This guide shows you what to order, what to ask, and when to spend your money on something else."),
        ("tip", "We may earn a commission if you order through our Fiverr links. The price you pay stays the same."),
        ("h2", "First, know which type you need"),
        ("table", ["Type", "What it is", "Good for", "Be careful"],
         [["AI presenter", "A computer-made person speaks your script", "Explaining a service, several languages", "Can feel stiff. Never present them as a real customer"],
          ["AI product video", "Your product photo becomes a moving scene", "Online shops, launches", "Shape, label and size must match the real thing"],
          ["AI ad in a \"creator\" style", "Looks like a phone review", "Testing several ad ideas", "A fake review is still a fake review"],
          ["AI scenes and animation", "Places or stories that would be costly to film", "Brand stories, explainers", "Style can drift from shot to shot"],
          ["Your footage + AI shots", "You on camera, AI fills the gaps", "Personal brands", "Needs a real editor as well"]]),
        ("p", "If you're building a personal brand, start with the last one. People follow you for your face, your voice and your opinions. AI can add the scenes you couldn't film. It shouldn't replace you."),
        ("h2", "When not to use AI video"),
        ("ul", ["<b>You need proof.</b> Real results, real food, real rooms and real customers should be filmed.",
                "<b>The detail is the product.</b> Jewellery, nails, hair colour and property need accurate pictures.",
                "<b>Trust is the sale.</b> For health, money or childcare, a real person on camera does more.",
                "<b>You don't know what to say yet.</b> A beautiful video with a weak message is still weak. Fix the message first."]),
        ("p", "In those cases, a good editor working on your own phone clips is better value. See our " + '<a href="/en/guides/hire-a-video-editor-on-fiverr/">guide to hiring a video editor on Fiverr</a>.'),
        ("h2", "What it costs"),
        ("table", ["Option", "Rough price", "What you're paying for"],
         [["Do it yourself in an app", "About $6–$11 a video", "The render only. You write, direct and fix"],
          ["Budget gig", "From about $10–$20", "A short clip, few changes, often your script"],
          ["Mid-range freelancer", "About $50–$200", "Script help, several shots, voice, captions, fixes"],
          ["Done-for-you studio", "About $100–$200 a video", "Script and a finished ad"],
          ["Filmed by a real creator", "About $150–$300", "A real person using your product"]]),
        ("p", f"These ranges come from {a(COST, 'a December 2026 price comparison')} (written by someone who sells this service) and from Fiverr listings we saw on 23 December 2026. Prices change, so use them to spot offers that look far too cheap or too expensive."),
        ("p", "Two things often cost extra: a longer video and commercial rights. Read the package table on the gig, not only the \"from\" price."),
        ("h2", "How to choose a seller in 15 minutes"),
        ("ol", ["<b>Search for the exact job:</b> \"AI product video\", \"AI spokesperson\", \"AI UGC ad\". Avoid just \"AI video\".",
                "<b>Watch three samples with the sound on.</b> Look at hands, teeth, text on packaging, and whether the product stays the same shape.",
                "<b>Look for a business like yours.</b> Beautiful fantasy scenes don't prove they can show a $30 candle.",
                "<b>Read the 3-star reviews.</b> They tell you what goes wrong: late, no changes, different from the sample.",
                "<b>Shortlist three and send the same questions.</b> The one who asks about your customer is usually the one to pick."]),
        ("copy", "Ask this before you order", ASK_EN),
        ("p", f'<a href="{FV}" target="_blank" rel="sponsored noopener">Browse AI video creators on Fiverr</a> and send the message to three of them before you choose.'),
        ("h2", "Warning signs"),
        ("ul", ["Every sample looks like the same template with a different product.",
                "They won't say which tools they use.",
                "\"100% viral\" or \"guaranteed sales\". Nobody can promise that.",
                "They offer to copy a celebrity, or use a competitor's video.",
                "They ask you to pay outside Fiverr. You lose its protection if something goes wrong."]),
        ("h2", "The brief: 10 minutes that save you a round of changes"),
        ("p", "AI fills every gap you leave with a guess. The more exact you are about what must not change, the fewer surprises you'll get. Attach 5 to 8 clear product photos from different sides."),
        ("copy", "Brief for an AI video", BRIEF_EN),
        ("h2", "Order in small steps"),
        ("ol", ["<b>Order one video</b>, not ten.",
                "<b>Approve the script first.</b> Changing a sentence is free. Changing a finished shot isn't.",
                "<b>Approve a still picture</b> of the person or product before it moves.",
                "<b>Check the first version on your phone</b>, with sound and without.",
                "<b>Show it to someone who doesn't know your business.</b> Ask what's being sold. If they can't tell, fix that before anything else.",
                "<b>Then ask for a bundle price</b> if you want more."]),
        ("copy", "Feedback that gets fixed the first time", FIX_EN),
        ("h2", "Rights, labels and the law in plain words"),
        ("ul", [f"<b>Being allowed to use a video isn't the same as owning it.</b> In the US, a video made only by AI probably can't be protected by copyright, so someone could copy it ({a(RIGHTS, 'summary, August 2026')}). Human scripting and real editing help your position.",
                "<b>Ask for commercial use in writing.</b> On Fiverr, the buyer usually gets the rights once the order is paid, unless the gig says otherwise, and some sellers charge extra. Check the gig page and Fiverr's current terms.",
                "<b>The seller's AI tool matters too.</b> Some free plans don't allow commercial work. That's why it's question 1.",
                f"<b>Label it.</b> TikTok requires a label on realistic AI images, sound and video ({a(LABEL, 'Hootsuite’s explanation')}). Meta may also require one for realistic AI video. If you're unsure, switch the label on.",
                "<b>Real faces and voices need permission.</b> That includes yours: agree what the seller may do with your face and voice after the job."]),
        ("warn", "Don't use an AI person to say \"I bought this and loved it\". Nobody bought it. Let the presenter explain the product, and use real customers for reviews. Rules differ by country, so ask a professional before a big ad campaign."),
        ("h2", "Did it work? Compare it with your own phone video"),
        ("p", "Post the AI video and a simple phone video with the same message, a few days apart. Compare how many people messaged you or clicked, not only views. If the phone video wins, you've saved a lot of money. If the AI one wins, order three new first lines for the same video before you order a new idea."),
        ("check", ["I know which type of AI video I need.",
                   "I've checked that this doesn't need real footage.",
                   "I asked three sellers the same questions.",
                   "The brief says what must be exactly right.",
                   "I approved the script and a still picture first.",
                   "Commercial rights are written in the order.",
                   "I'll add an AI label when I post it."]),
        ("cta", "Find an AI video creator on Fiverr", FV),
        ("faq", [("Is it cheaper to do it myself?", "In money, yes. If you enjoy it and post often, learn one tool well. If you need one good video for a launch, hiring usually costs less than your evenings."),
                 ("How long does it take?", "Listings we saw ranged from a few days to about a week. Add time for one round of changes."),
                 ("Can they use my face?", "Yes, some make a digital version of you. Only do it with a seller you trust, and write down where it may be used and that it must be deleted afterwards."),
                 ("Can I run the video as an ad?", "Only if the seller's tools, the music and your order all allow it. Ask before you pay."),
                 ("Do sellers have to tell me they used AI?", "We couldn't find a clear Fiverr rule on this. Always ask, even when you order a normal video.")]),
        ("next", "hire-a-video-editor-on-fiverr"),
    ]},
zh={
    "title": "怎麼在 Fiverr 找 AI 影片創作者（不花冤枉錢買到不能用的影片）",
    "desc": "AI 影片創作者到底在做什麼、大概多少錢、什麼時候該找真人拍、下單前要問什麼，附可以直接複製的需求單。",
    "blocks": [
        ("p", "你自己試過做 AI 影片。第一個畫面超驚豔，接著 Logo 糊掉、手多一根指頭、瓶子拍到一半變形。三個晚上過去，還是沒有一支能發。"),
        ("p", "這就是有人會花錢找 AI 影片創作者的原因。工具誰都能打開，但要做出 15 秒畫面對、聲音對、又真的能賣東西的影片，還是需要功力。這篇教你該買哪一種、下單前問什麼，還有什麼時候錢應該花在別的地方。"),
        ("tip", "你透過我們的 Fiverr 連結下單，我們可能會拿到佣金，你付的價格不變。"),
        ("h2", "先搞清楚你要哪一種"),
        ("table", ["類型", "是什麼", "適合", "要注意"],
         [["AI 主持人", "電腦做出來的人，唸你的腳本", "介紹服務、需要多種語言", "容易僵硬，絕對不要說成真實客人"],
          ["AI 產品影片", "把產品照變成動態畫面", "網路商店、新品上市", "外型、標籤、大小要跟實物一樣"],
          ["「素人開箱感」的 AI 廣告", "看起來像用手機拍的心得", "測試不同的廣告方向", "假心得還是假心得"],
          ["AI 場景和動畫", "實拍很貴的場景或故事", "品牌故事、概念說明", "每個鏡頭的風格可能不一致"],
          ["你的素材＋AI 畫面", "你本人入鏡，AI 補畫面", "個人品牌", "還是需要會剪輯的人"]]),
        ("p", "如果你在經營個人品牌，從最後一種開始。大家追蹤你，是因為你的臉、你的聲音、你的想法。AI 可以補上你拍不到的畫面，但不該取代你。"),
        ("h2", "什麼時候不要用 AI 影片"),
        ("ul", ["<b>你需要證明的時候。</b>真實成果、真的餐點、真的空間、真的客人，都應該實拍。",
                "<b>細節就是商品的時候。</b>飾品、美甲、髮色、房子，畫面都要準確。",
                "<b>靠信任成交的時候。</b>健康、金錢、托育相關的服務，真人出鏡更有說服力。",
                "<b>你還不知道要說什麼的時候。</b>畫面再美，訊息不清楚還是沒用。先把要說的話想好。"]),
        ("p", "這些情況，找個好剪輯師處理你自己用手機拍的素材更划算。可以看我們的 " + '<a href="/zh/guides/hire-a-video-editor-on-fiverr/">Fiverr 找剪輯師教學</a>。'),
        ("h2", "大概多少錢"),
        ("table", ["選擇", "大概價格（美元）", "這筆錢買到什麼"],
         [["自己用 App 做", "每支約 $6–$11", "只有生成，腳本、導演、修正都自己來"],
          ["便宜的服務", "約 $10–$20 起", "一小段影片、修改很少，通常要自己給腳本"],
          ["中價位接案者", "約 $50–$200", "協助寫腳本、多個鏡頭、配音、字幕、修正"],
          ["全包的工作室", "每支約 $100–$200", "腳本加完整廣告"],
          ["真人創作者實拍", "約 $150–$300", "真人實際使用你的產品"]]),
        ("p", f"這些範圍來自 {a(COST, '2026 年 12 月的價格比較')}（作者本身也在賣這項服務），以及我們 2026 年 12 月 23 日看到的 Fiverr 服務頁。價格會變，拿來判斷哪個報價便宜或貴得不合理就好。"),
        ("p", "有兩樣東西常常要加錢：影片長度和商用權。要看服務頁上的方案表，不要只看「起」的價格。"),
        ("h2", "15 分鐘選出賣家"),
        ("ol", ["<b>搜尋要精準：</b>用「AI product video」「AI spokesperson」「AI UGC ad」，不要只打「AI video」。",
                "<b>打開聲音，看三支作品。</b>注意手、牙齒、包裝上的字，還有產品會不會變形。",
                "<b>找跟你類似的生意。</b>奇幻場景做得再美，也不代表他拍得好一個 30 美元的蠟燭。",
                "<b>看 3 星評價。</b>那裡會寫真正的問題：遲交、不肯改、跟作品差很多。",
                "<b>選三位，問一樣的問題。</b>會反問「你的客人是誰」的那位，通常就是對的人。"]),
        ("copy", "下單前先問這些", ASK_ZH),
        ("p", f'<a href="{FV}" target="_blank" rel="sponsored noopener">到 Fiverr 看 AI 影片創作者</a>，先傳給三位，再決定找誰。'),
        ("h2", "看到這些就要小心"),
        ("ul", ["每支作品都像同一個模板換產品。",
                "不願意說用什麼工具。",
                "「保證爆紅」「保證成交」。沒有人能保證這種事。",
                "說可以模仿名人，或拿競爭對手的影片來改。",
                "要你在 Fiverr 以外付款。出問題時，你就沒有平台的保障了。"]),
        ("h2", "需求單：花 10 分鐘，少改一輪"),
        ("p", "你沒寫清楚的地方，AI 都會自己猜。哪些東西絕對不能變，寫得越清楚，意外就越少。記得附上 5 到 8 張不同角度的清楚產品照。"),
        ("copy", "AI 影片需求單", BRIEF_ZH),
        ("h2", "分小步驟下單"),
        ("ol", ["<b>先訂一支</b>，不要一次訂十支。",
                "<b>先確認腳本。</b>改一句話不用錢，改做好的畫面就要。",
                "<b>先確認一張靜態圖</b>，人物或產品沒問題，再讓它動起來。",
                "<b>用手機看第一版</b>，有聲音、沒聲音各看一次。",
                "<b>給不了解你生意的人看</b>，問他這支在賣什麼。答不出來，就先修這個。",
                "<b>滿意了再問打包價。</b>"]),
        ("copy", "一次就改對的修改意見", FIX_ZH),
        ("h2", "版權、標示和規定，白話說明"),
        ("ul", [f"<b>可以用，不等於你擁有它。</b>在美國，完全由 AI 做出來的影片很可能沒有著作權保護，別人可以照抄（{a(RIGHTS, '2026 年 8 月整理')}）。有真人寫腳本、真人剪輯，對你比較有利。",
                "<b>商用權要寫下來。</b>在 Fiverr，付款後權利通常歸買家，除非服務頁另有說明，也有賣家要另外收費。請看服務頁和 Fiverr 目前的條款。",
                "<b>賣家用的 AI 工具也有關係。</b>有些免費方案不能商用，所以才放在第 1 題。",
                f"<b>要標示。</b>TikTok 要求看起來很真實的 AI 圖片、聲音和影片都要標示（{a(LABEL, 'Hootsuite 的說明')}）。Meta 也可能要求逼真的 AI 影片加上標示。不確定的話，就把標示打開。",
                "<b>真人的臉和聲音要經過同意。</b>你自己的也一樣：先講好合作結束後，賣家可以怎麼處理你的臉和聲音。"]),
        ("warn", "不要讓 AI 人物說「我買了，超喜歡」，因為根本沒有人買。AI 主持人可以介紹產品，心得就留給真正的客人。各地規定不同，要投放大型廣告之前，先問專業人士。"),
        ("h2", "有沒有效？跟你的手機影片比一比"),
        ("p", "同樣的內容，發一支 AI 影片、一支簡單的手機影片，中間隔幾天。比的是有多少人傳訊息或點連結，不要只看觀看數。手機影片贏了，你省下一大筆錢；AI 影片贏了，先請對方幫同一支影片換三種開場，再考慮做新的主題。"),
        ("check", ["我知道自己需要哪一種 AI 影片。",
                   "我確認過這個內容不需要實拍。",
                   "我用同樣的問題問了三位賣家。",
                   "需求單寫清楚哪些地方一定要正確。",
                   "我先確認了腳本和靜態圖。",
                   "商用權有寫在訂單裡。",
                   "發布時我會加上 AI 標示。"]),
        ("cta", "到 Fiverr 找 AI 影片創作者", FV),
        ("faq", [("自己做會不會比較便宜？", "以錢來說，會。如果你喜歡做、又常常發影片，值得把一個工具學好。如果只是新品上市需要一支好影片，找人通常比賠上好幾個晚上划算。"),
                 ("要多久？", "我們看到的服務從幾天到大約一週都有，再多留一輪修改的時間。"),
                 ("可以用我的臉嗎？", "可以，有些人會做你的數位分身。只找你信任的賣家，並寫清楚能用在哪裡、用完要刪除。"),
                 ("可以拿來投廣告嗎？", "賣家的工具、音樂和你的訂單都允許才可以。付款前先問清楚。"),
                 ("賣家一定要告訴我他用了 AI 嗎？", "我們沒有找到 Fiverr 對這點的明確規定。就算是訂一般影片，也請主動問。")]),
        ("next", "hire-a-video-editor-on-fiverr"),
    ]})
