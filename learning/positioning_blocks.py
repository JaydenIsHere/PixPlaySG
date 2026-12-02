"""Detailed "4 directions of brand positioning" section for workflow step 1 (3 Dec 2026, user asked for depth).

Built on standard buyer-persona practice (demographics, psychographics, buying behaviour, goals, pain points and
where to find them) and positioning-statement practice. One running example (a personal trainer for busy office
workers) is applied to every direction so readers see how it works. English and Traditional Chinese blocks have the
same structure (build.py checks this).
"""

POS_EN = [
    ("h2", "1. Think about your positioning from these 4 directions"),
    ("p", "Positioning answers four questions: <b>what you sell</b>, <b>who it's for</b>, <b>what their biggest problem is</b> and <b>why they should choose you</b>. Spend real time on each one. Everything after this, from your topics to your hooks to your thumbnails, is built on these answers."),
    ("tip", "We'll use one example all the way through: a personal trainer who wants to get clients through short videos. Swap in your own business as you read."),

    ("h3", "Direction 1 · What you sell: the result, not the feature"),
    ("p", "Customers don't buy your service; they buy what changes for them afterwards. \"12 personal training sessions\" is a feature. \"Get strong enough to stop your back hurting at work, in 30 minutes, three times a week\" is a result. Describe what you sell in terms of the result."),
    ("table", ["Write down", "Example: personal trainer"], [
        ["Your main offer, in plain words", "1-on-1 strength training near your office"],
        ["The result the customer gets", "Less back and neck pain, more energy, a body they're not embarrassed by"],
        ["How it's delivered", "30-minute sessions at a gym 10 minutes from the office, lunchtime or after work"],
        ["Price range and the first small step", "A trial session, then monthly packages"],
    ]),
    ("copy", "One-sentence offer formula", "I help [who] get [result] through [your method], without [the thing they dread]."),
    ("p", "Example: <i>I help busy office workers get rid of back pain and build strength through 30-minute lunchtime sessions, without spending hours at the gym.</i>"),

    ("h3", "Direction 2 · Who it's for: describe one real-feeling person"),
    ("p", "\"Everyone who wants to be healthy\" is nobody. The more precisely you describe one type of person, the more your videos feel like they're talking to them, and the more they think \"this is me\". Fill in these layers:"),
    ("table", ["Layer", "Questions to answer", "Example"], [
        ["Basic profile", "Age range, gender, where they live, job, income, family situation", "28–40, mostly women, live and work in the city, office job, middle income, single or young family"],
        ["Lifestyle and values", "What they care about, what they do for fun, their personality", "Values efficiency and looking put-together; likes cafés and travel; busy, a bit of a perfectionist"],
        ["Buying behaviour", "How they research, what makes them buy, what holds them back, how price-sensitive they are", "Reads reviews and watches short videos first; buys when a pain becomes hard to ignore; worried about wasting money and not sticking with it"],
        ["Media habits", "Which platforms, what time of day, what kind of content", "Instagram and Threads on the commute and before bed; likes short, practical tips"],
        ["Goals and dreams", "What they want their life to look like", "Feel energetic, look good in photos, stop worrying about their health"],
    ]),
    ("p", "<b>Then write \"a day in their life\".</b> This is where you find your best video topics, because you can see exactly when their problem shows up:"),
    ("ul", ["<b>7:30</b> Hits snooze twice, skips breakfast, rushes out the door to commute.",
            "<b>10:00</b> Third coffee. Neck stiff from the laptop.",
            "<b>13:00</b> Eats lunch at the desk while answering messages.",
            "<b>19:30</b> Too tired to cook, orders delivery, scrolls Instagram on the sofa.",
            "<b>23:30</b> Sees a gym reel, thinks \"I should start\", saves it, never goes."]),
    ("p", "<b>Where to find this information</b> (don't guess):"),
    ("check", ["Talk to 3–5 of your existing customers: why they came, what they tried before, what almost stopped them.",
               "Read the comments and DMs on your posts and on your competitors' posts.",
               "Read reviews of similar businesses, and online forums or community groups where your customers ask questions (like Reddit or Facebook groups).",
               "Look at Google's \"People also ask\" for your topic: those are real questions."]),
    ("copy", "Persona prompt", "My business: [one-sentence offer]. My customers are usually: [what you know about them].\nBuild a detailed customer persona with: basic profile, lifestyle and values, buying behaviour (how they research, what triggers a purchase, what holds them back), media habits, goals, and a timeline of a typical weekday.\nThen list 10 questions this person would type into Google or ask in a comment."),

    ("h3", "Direction 3 · Their biggest problem: in their own words"),
    ("p", "Your videos earn attention by naming a problem the viewer feels right now. Most pain points fall into four types. Check which ones your customers have:"),
    ("table", ["Type", "What it sounds like", "Example"], [
        ["Money", "\"It's too expensive\", \"I'm afraid of wasting money\"", "\"I paid for a gym membership and went three times.\""],
        ["Time and energy", "\"I don't have time\", \"I'm too tired\"", "\"After work I have zero energy left.\""],
        ["Process and hassle", "\"It's complicated\", \"I don't know where to start\"", "\"I don't know which exercises are right for me, and I'm scared of getting hurt.\""],
        ["Support and confidence", "\"Nobody understands my situation\", \"I'm embarrassed\"", "\"I feel awkward in the gym when I don't know what I'm doing.\""],
    ]),
    ("p", "<b>Go one layer deeper.</b> Under every surface problem there's a feeling. \"No time to exercise\" (surface) is really \"I'm unhappy with how I look in photos, and I'm worried my health is slipping\" (feeling). Videos that speak to the feeling get the most comments and DMs."),
    ("tip", "Write pain points in the customer's exact words, the way they'd say them to a friend, not in industry jargon. Every pain point you list is a future video topic for step 3."),

    ("h3", "Direction 4 · Why you (your USP): different, valuable, provable"),
    ("p", "Your unique selling point is the reason to choose you over every other option, including doing nothing. A good USP passes three tests:"),
    ("check", ["It matters to the customer (not just to you).",
               "Competitors don't offer it, or don't talk about it.",
               "You can prove it with results, a process, reviews or a guarantee."]),
    ("p", "<b>Where USPs usually come from:</b>"),
    ("ul", ["<b>A specific customer:</b> \"only for desk workers with back pain\" beats \"for everyone\".",
            "<b>Your method or process:</b> a named, step-by-step way of doing it.",
            "<b>Convenience or speed:</b> 30 minutes, 10 minutes from the office.",
            "<b>Proof:</b> years of experience, results, real client stories.",
            "<b>A guarantee or low-risk start:</b> a trial session, a money-back promise.",
            "<b>Your personality and style:</b> how you explain things, your energy, your story."]),
    ("table", ["Weak (everyone says it)", "Strong (specific and provable)"], [
        ["\"Professional, caring, affordable\"", "\"30-minute lunchtime sessions designed for desk workers, 10 minutes from your office\""],
        ["\"Experienced coach\"", "\"8 years helping office workers get rid of back pain, with before/after stories you can see\""],
    ]),
    ("h3", "Put it together: your positioning statement"),
    ("copy", "Positioning statement template", "For [who], who struggle with [biggest problem], [your business] is the [what you sell] that [result]. Unlike [the usual alternative], we [your USP]."),
    ("p", "Example: <i>For busy office workers who struggle with back pain and no time to exercise, [your name] is the lunchtime personal training that gets them strong in 30 minutes a session. Unlike big gyms, every session is planned for desk-related pain, 10 minutes from the office.</i>"),
]

POS_ZH = [
    ("h2", "1. 從這四個方向開始思考品牌定位"),
    ("p", "品牌定位就是回答四個問題：<b>你賣什麼</b>、<b>賣給誰</b>、<b>他最大的困擾是什麼</b>、<b>為什麼要選你</b>。每一個都值得認真花時間想。之後的題目、開頭、封面，全部都建立在這四個答案上。"),
    ("tip", "我們用同一個例子貫穿全篇：一位想用短影音接到客人的私人健身教練。讀的時候，把它換成你自己的生意。"),

    ("h3", "方向一 · 你賣什麼：賣的是結果，不是功能"),
    ("p", "客人買的不是你的服務，是買完之後他的生活會變得怎樣。「12 堂私人教練課」是功能；「每週三次、每次 30 分鐘，練到上班不再腰痠背痛」是結果。用「結果」來描述你賣的東西。"),
    ("table", ["寫下來", "例子：私人健身教練"], [
        ["你的主要服務，用白話講", "公司附近的一對一肌力訓練"],
        ["客人得到的結果", "腰痠、肩頸痛減少，比較有精神，拍照不再想躲"],
        ["怎麼提供", "每次 30 分鐘，在離公司 10 分鐘的健身房，午休或下班時段"],
        ["價格區間和第一步", "先上一堂體驗課，再買月方案"],
    ]),
    ("copy", "一句話說清楚你賣什麼", "我幫〔誰〕用〔你的方法〕得到〔結果〕，而且不用〔他最怕的事〕。"),
    ("p", "例子：<i>我幫忙碌的上班族，用午休 30 分鐘的訓練擺脫腰痠背痛、練出肌力，而且不用每天在健身房耗好幾個小時。</i>"),

    ("h3", "方向二 · 賣給誰：描述一個「像真的人」"),
    ("p", "「所有想健康的人」等於沒有人。你把一種人描述得越精準，影片就越像在跟他說話，他越會覺得「這在說我」。照下面這幾層填："),
    ("table", ["層次", "要回答的問題", "例子"], [
        ["基本資料", "年齡區間、性別、住哪裡、職業、收入、家庭狀況", "28–40 歲，以女性為主，住在市區、在辦公室上班，中等收入，單身或小家庭"],
        ["生活型態和價值觀", "他在乎什麼、喜歡做什麼、個性如何", "重視效率、想看起來有精神；喜歡咖啡廳和旅行；很忙，有點完美主義"],
        ["消費行為", "怎麼找資料、什麼時候會下手、什麼讓他猶豫、對價格多敏感", "會先看評價和短影音；痛到受不了才行動；怕花錢又半途而廢"],
        ["媒體習慣", "用哪些平台、什麼時段、喜歡什麼內容", "通勤和睡前滑 Instagram、Threads；喜歡短、實用的小技巧"],
        ["目標和夢想", "他希望生活變成什麼樣子", "每天有精神、拍照好看、不用再擔心身體"],
    ]),
    ("p", "<b>接著寫下「他的一天」。</b>最好的影片題目常常藏在這裡，因為你看得到他的困擾在什麼時候出現："),
    ("ul", ["<b>7:30</b> 鬧鐘按掉兩次，沒吃早餐，衝出門通勤。",
            "<b>10:00</b> 第三杯咖啡，盯電腦盯到肩頸僵硬。",
            "<b>13:00</b> 邊回訊息邊在座位上吃午餐。",
            "<b>19:30</b> 累到不想煮，叫外送，躺在沙發滑 IG。",
            "<b>23:30</b> 滑到健身影片，想說「我該開始了」，按了收藏，然後沒有然後。"]),
    ("p", "<b>這些資料從哪裡來</b>（不要用猜的）："),
    ("check", ["跟 3–5 位現有客人聊：為什麼來找你、之前試過什麼、差點讓他不買的原因是什麼。",
               "看你自己和同業貼文底下的留言和私訊。",
               "看同類型店家的評價，還有客人會去發問的線上論壇或社群（例如 Reddit、Facebook 社團）。",
               "看 Google 搜尋結果裡的「其他人也問了」：那些都是真實的問題。"]),
    ("copy", "客人輪廓提示詞", "我的生意：〔一句話說清楚你賣什麼〕。我的客人通常是：〔你知道的客人特徵〕。\n請幫我建立一份詳細的客人輪廓：基本資料、生活型態和價值觀、消費行為（怎麼找資料、什麼讓他下手、什麼讓他猶豫）、媒體習慣、目標，以及他平日一天的時間軸。\n最後列出 10 個這個人會在 Google 搜尋或在留言裡問的問題。請用繁體中文。"),

    ("h3", "方向三 · 他最大的困擾：用他自己的話說"),
    ("p", "影片能抓住注意力，是因為講中了觀眾「現在就有感」的問題。大部分的困擾可以分成四種，看看你的客人有哪些："),
    ("table", ["類型", "他會怎麼說", "例子"], [
        ["金錢", "「太貴了」、「怕花了錢沒效」", "「之前辦了健身房會員，結果只去三次。」"],
        ["時間和體力", "「沒時間」、「太累了」", "「下班之後真的一點力氣都沒有。」"],
        ["流程和麻煩", "「好複雜」、「不知道從哪開始」", "「不知道哪些動作適合我，怕練到受傷。」"],
        ["支持和信心", "「沒人懂我的狀況」、「會不好意思」", "「什麼都不會，在健身房會覺得很尷尬。」"],
    ]),
    ("p", "<b>再往下挖一層。</b>每個表面問題底下，都有一種感受。「沒時間運動」（表面）真正的意思是「看到照片裡的自己很不開心，也擔心身體越來越差」（感受）。講中感受的影片，留言和私訊最多。"),
    ("tip", "用客人自己會講的話寫下困擾，像他跟朋友抱怨那樣，不要用專業術語。你列出的每一個困擾，都是第 3 步的影片題目。"),

    ("h3", "方向四 · 為什麼是你（USP）：不一樣、有價值、證明得了"),
    ("p", "獨特賣點，就是客人選你、而不是選其他人（甚至選擇什麼都不做）的理由。好的 USP 要通過三個測試："),
    ("check", ["對客人重要（不是只有你覺得重要）。",
               "對手沒有，或沒在講。",
               "你證明得了：用成果、流程、評價或保證。"]),
    ("p", "<b>USP 通常從這些地方來：</b>"),
    ("ul", ["<b>很具體的客人：</b>「專門給有腰痠背痛的上班族」勝過「所有人都適合」。",
            "<b>你的方法或流程：</b>有名字、一步一步的做法。",
            "<b>方便或快速：</b>30 分鐘、離公司 10 分鐘。",
            "<b>證明：</b>年資、成果、真實的客人故事。",
            "<b>保證或低風險的開始：</b>體驗課、不滿意退費。",
            "<b>你的個性和風格：</b>你講解的方式、你的能量、你的故事。"]),
    ("table", ["弱（大家都這樣說）", "強（具體又證明得了）"], [
        ["「專業、用心、平價」", "「專為久坐上班族設計的午休 30 分鐘訓練，離你公司 10 分鐘」"],
        ["「經驗豐富的教練」", "「8 年幫上班族擺脫腰痠背痛，前後對比的真實案例都看得到」"],
    ]),
    ("h3", "把四個方向合起來：你的品牌定位"),
    ("copy", "品牌定位句型", "針對〔誰〕，他們正被〔最大的困擾〕困擾，〔你的品牌〕提供〔你賣什麼〕，幫他們〔結果〕。跟〔一般的替代選擇〕不一樣的是，我們〔你的 USP〕。"),
    ("p", "例子：<i>針對被腰痠背痛和沒時間運動困擾的上班族，〔你的名字〕提供午休時段的私人訓練，每次 30 分鐘幫他們練出肌力。跟大型健身房不一樣的是，每一堂課都針對久坐造成的痠痛設計，而且離公司只要 10 分鐘。</i>"),
]
