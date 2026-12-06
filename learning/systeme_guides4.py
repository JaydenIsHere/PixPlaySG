"""Batch 3a of the Systeme.io-inspired articles (6 Dec 2026): SEO, copywriting, pages, social media, growth.

Same rules as the earlier batches: topics inspired by systeme.io/blog, merged and rewritten in our own structure and
voice for 2026. No income promises, no made-up stories. Systeme.io isn't a tool we use ourselves, so it's described
from official facts (pricing page, 6 Dec 2026). Affiliate tools (Systeme.io, Metricool, Fiverr, Epidemic Sound) are
mentioned only where they fit; mentions are auto-linked with rel="sponsored". Mobile: tables have at most 3 short columns.
"""
from guides import guide

SIO = "https://systeme.io/?sa=sa0288205816a00d0b9029fed9bcbc1ea4490eec72"  # owner's affiliate link, verbatim


def g(lang, slug, text):
    return f'<a href="/{lang}/guides/{slug}/">{text}</a>'


# ---------------------------------------------------------------------------------------------------------------
guide("seo-basics-ai-search", None, 8, "2026-12-06", kind="workflow", mission="site",
en={
    "title": "SEO basics in the age of AI search: how to get found in 2026",
    "desc": "What still matters now that Google and AI assistants answer questions directly, what changed, and a simple routine for a small business website.",
    "blocks": [
        ("p", "SEO (search engine optimisation) means making your pages easy to find and worth showing. In 2026 people still search on Google, but many questions are now answered by AI Overviews or by assistants like ChatGPT, Claude and Perplexity, which read web pages and cite some of them. The good news: the same basics help with both."),
        ("h2", "What still matters"),
        ("ul", [
            "<b>Useful, specific pages.</b> Google's own guidance asks for helpful, reliable, people-first content. A page that fully answers one question beats a page that half-answers ten.",
            "<b>Real experience.</b> Your own photos, prices you actually paid, steps you actually took. AI can write generic text; it can't invent your experience (and shouldn't).",
            "<b>Clear structure.</b> One topic per page, a title that says what it is, headings that match the questions people ask.",
            "<b>Technical basics.</b> Fast pages, works on phones, a sitemap, and every page reachable by a link.",
            "<b>Trust signals.</b> Who wrote it, when it was updated, how to contact you, and honest disclosure of affiliate links.",
        ]),
        ("h2", "What changed with AI search"),
        ("table", ["Then", "Now"], [
            ["Rank in the top 10 blue links", "Also be the page an AI answer cites"],
            ["Short pages stuffed with keywords", "Complete answers in plain language"],
            ["Traffic was the main goal", "Visits are fewer but better: people who click want more detail"],
        ]),
        ("p", "Google has said there's no special trick for appearing in its AI features: the same SEO best practices apply. Be wary of anyone selling \"AI SEO hacks\"."),
        ("h2", "A simple monthly routine"),
        ("ol", [
            "List 10 questions your customers ask you (emails, DMs, calls). Each is a possible page.",
            "Write one complete answer per week. Add a photo, a table, or a step-by-step list.",
            "Connect your site to Google Search Console (free) and check which searches already show your pages.",
            "Update your best 3 pages every few months: new prices, new screenshots, a new date.",
            "Link related pages to each other so readers (and search engines) find the next step.",
        ]),
        ("tip", "Use AI to draft and to check gaps (\"what questions does this page not answer?\"), then add the parts only you know. Our " + g("en", "blog-posts-that-rank", "guide to blog posts that rank") + " has a full writing process."),
        ("p", "Not sure where your site stands? SEO freelancers on Fiverr offer one-off site audits that list technical problems to fix. Ask for a sample report first, and be wary of anyone promising \"page one\" rankings."),
        ("check", [
            "My site is connected to Google Search Console.",
            "Each page answers one clear question.",
            "Pages show who wrote them and when they were updated.",
            "My pages load quickly on a phone.",
        ]),
        ("next", "blog-posts-that-rank"),
    ],
},
zh={
    "title": "AI 搜尋時代的 SEO 基礎：2026 年怎麼被找到",
    "desc": "Google 和 AI 助理直接回答問題之後，哪些還重要、哪些變了，以及小生意網站可以照做的簡單流程。",
    "blocks": [
        ("p", "SEO（搜尋引擎最佳化）就是讓你的頁面容易被找到、值得被看到。2026 年大家還是會用 Google，但很多問題已經由 AI 摘要，或 ChatGPT、Claude、Perplexity 這類助理直接回答。它們會讀網頁、引用其中一些。好消息是：同一套基本功對兩邊都有用。"),
        ("h2", "還是很重要的事"),
        ("ul", [
            "<b>有用、具體的頁面。</b>Google 官方指南要的是有幫助、可信、以人為本的內容。一頁完整回答一個問題，勝過一頁回答十個問題但都只講一半。",
            "<b>真實經驗。</b>你自己拍的照片、真的付過的價格、真的走過的步驟。AI 能寫出通用的文字，但不能（也不該）捏造你的經驗。",
            "<b>清楚的結構。</b>一頁一個主題，標題直接說內容，小標對應大家會問的問題。",
            "<b>技術基本功。</b>頁面快、手機好讀、有 sitemap、每一頁都有連結可以點到。",
            "<b>信任訊號。</b>誰寫的、什麼時候更新、怎麼聯絡你，還有誠實揭露聯盟連結。",
        ]),
        ("h2", "AI 搜尋改變了什麼"),
        ("table", ["以前", "現在"], [
            ["擠進前 10 個藍色連結", "也要成為 AI 回答會引用的那一頁"],
            ["塞滿關鍵字的短頁面", "用白話寫的完整答案"],
            ["流量是主要目標", "點進來的人變少但更精準：他們是想看更多細節"],
        ]),
        ("p", "Google 說過，想出現在它的 AI 功能裡沒有特別的技巧，一樣是 SEO 的基本功。有人在賣「AI SEO 密技」，要小心。"),
        ("h2", "每月簡單流程"),
        ("ol", [
            "列出客人最常問你的 10 個問題（email、私訊、電話）。每一個都可能是一頁。",
            "每週寫一篇完整的回答。加一張照片、一個表格，或一步一步的清單。",
            "把網站連上 Google Search Console（免費），看看哪些搜尋已經會出現你的頁面。",
            "每隔幾個月更新表現最好的 3 頁：新價格、新截圖、新日期。",
            "相關的頁面互相連結，讓讀者（和搜尋引擎）找到下一步。",
        ]),
        ("tip", "用 AI 打草稿、找缺口（「這頁還有哪些問題沒回答？」），再補上只有你知道的部分。完整的寫作流程在" + g("zh", "blog-posts-that-rank", "會被搜尋到的部落格文章") + "這篇。"),
        ("p", "不確定網站現在的狀況？Fiverr 上的 SEO 自由工作者有單次的網站健檢，會列出要修的技術問題。先請對方給報告範例，承諾「保證第一頁」的人要小心。"),
        ("check", [
            "我的網站已經連上 Google Search Console。",
            "每一頁都回答一個清楚的問題。",
            "頁面上有寫作者和更新日期。",
            "我的頁面在手機上打開很快。",
        ]),
        ("next", "blog-posts-that-rank"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
PROMPT_OUTLINE_EN = """I'm writing a blog post that answers this question: [QUESTION].
My readers are: [WHO]. What I know from experience: [YOUR NOTES, PRICES, STEPS, MISTAKES].
1. List the 8–12 related questions a reader would also want answered.
2. Suggest an outline with H2 headings phrased the way people search.
3. Point out where a table, checklist or photo would help.
Don't write the article yet, and don't invent facts or experiences."""
PROMPT_OUTLINE_ZH = """我要寫一篇部落格文章，回答這個問題：[問題]。
讀者是：[誰]。我自己的經驗：[你的筆記、價格、步驟、踩過的坑]。
1. 列出讀者還會想知道的 8–12 個相關問題。
2. 建議文章大綱，小標用大家搜尋時會用的說法。
3. 指出哪裡適合放表格、清單或照片。
先不要寫全文，也不要捏造事實或經驗。"""

guide("blog-posts-that-rank", None, 9, "2026-12-06", kind="workflow", mission="site",
en={
    "title": "Keyword research and blog posts that rank (with free tools and AI)",
    "desc": "Find what people actually search for, choose topics you can win, and write posts that answer them completely, step by step.",
    "blocks": [
        ("p", "A blog post that gets found has two parts: a topic people actually search for, and an answer better than what's already there. Keyword research finds the first; good writing does the second."),
        ("h2", "Step 1: find what people search (free)"),
        ("ul", [
            "<b>Google itself:</b> type your topic and look at autocomplete, \"People also ask\" and related searches at the bottom.",
            "<b>Google Search Console:</b> once your site is connected, it shows the searches that already bring people to you. Gold for ideas.",
            "<b>Google Trends:</b> compare two phrases and see which one people in your country use.",
            "<b>Your inbox and DMs:</b> the exact words customers use are often the exact words they search.",
            "<b>AI assistants:</b> ask for the questions a beginner would have, then check them against real searches.",
        ]),
        ("h2", "Step 2: choose topics you can win"),
        ("table", ["Topic type", "Example", "Good first pick?"], [
            ["Broad", "email marketing", "No: big sites own it"],
            ["Specific question", "how to write a welcome email for a bakery", "Yes"],
            ["Comparison", "MailerLite vs Kit for a small shop", "Yes, if you're honest"],
            ["Local or language-specific", "best way to sell courses in Traditional Chinese", "Yes: less competition"],
        ]),
        ("p", "Search what you plan to write about. If the top results are huge brands answering exactly your question, go more specific."),
        ("h2", "Step 3: outline with AI, write with experience"),
        ("copy", "Prompt: outline a post", PROMPT_OUTLINE_EN),
        ("ol", [
            "Answer the main question in the first two or three sentences.",
            "Use the H2 headings from your outline; keep paragraphs short for phones.",
            "Add what only you can: a real example, your prices, a mistake you made, your own photos.",
            "Finish with a clear next step: a related post, a free download, or a product.",
            "Write a page title under about 60 characters and a one-line description that says what the reader gets.",
        ]),
        ("h2", "Step 4: after publishing"),
        ("ul", [
            "Link to the new post from 2–3 of your older related posts.",
            "Share it once on social media and in your email newsletter.",
            "Check Search Console after 4–8 weeks and improve the post for the searches it starts to appear in.",
        ]),
        ("tip", "Short on time? A freelance blog writer on Fiverr can turn your notes into a draft. Give them your outline and real details, and always edit the result yourself."),
        ("check", [
            "I picked a specific question, not a broad topic.",
            "The answer is in the first few sentences.",
            "The post includes something from my own experience.",
            "Older posts link to it.",
        ]),
        ("next", "website-without-wordpress"),
    ],
},
zh={
    "title": "關鍵字研究與會被搜尋到的部落格文章（用免費工具和 AI）",
    "desc": "找出大家真正在搜尋的東西、挑你贏得了的主題，再一步一步寫出完整回答的文章。",
    "blocks": [
        ("p", "會被找到的文章有兩個條件：大家真的會搜尋這個主題，而且你的回答比現有的更好。關鍵字研究解決第一個，好的寫作解決第二個。"),
        ("h2", "第 1 步：找出大家在搜什麼（免費）"),
        ("ul", [
            "<b>Google 本身：</b>輸入主題，看自動完成、「其他人也問了」和頁面最下面的相關搜尋。",
            "<b>Google Search Console：</b>網站連上之後，它會告訴你哪些搜尋已經把人帶到你這裡，是很好的靈感來源。",
            "<b>Google 搜尋趨勢：</b>比較兩個說法，看你的國家的人比較常用哪一個。",
            "<b>你的信箱和私訊：</b>客人用的字，常常就是他們搜尋的字。",
            "<b>AI 助理：</b>請它列出新手會有的問題，再拿去跟真實搜尋比對。",
        ]),
        ("h2", "第 2 步：挑你贏得了的主題"),
        ("table", ["主題類型", "例子", "適合當第一篇？"], [
            ["很廣", "email 行銷", "不適合：大網站已經佔據"],
            ["具體問題", "麵包店的歡迎信怎麼寫", "適合"],
            ["比較", "小商店用 MailerLite 還是 Kit", "適合，前提是誠實"],
            ["在地或特定語言", "用繁體中文賣課的最好方法", "適合：競爭比較少"],
        ]),
        ("p", "先搜尋你打算寫的主題。如果前幾名都是大品牌，而且剛好回答了你的問題，就再寫得更具體一點。"),
        ("h2", "第 3 步：用 AI 列大綱，用經驗寫內容"),
        ("copy", "提示詞：文章大綱", PROMPT_OUTLINE_ZH),
        ("ol", [
            "開頭兩三句就回答主要問題。",
            "用大綱裡的小標；段落寫短一點，手機比較好讀。",
            "加上只有你能寫的：真實例子、你的價格、你犯過的錯、你自己拍的照片。",
            "結尾給清楚的下一步：相關文章、免費下載或產品。",
            "頁面標題大約 30 個中文字以內，再寫一句說明讀者會得到什麼。",
        ]),
        ("h2", "第 4 步：發布之後"),
        ("ul", [
            "從 2–3 篇相關的舊文章連到新文章。",
            "在社群和電子報各分享一次。",
            "4–8 週後看 Search Console，針對開始出現的搜尋字詞改善文章。",
        ]),
        ("tip", "沒時間？Fiverr 上的部落格寫手可以把你的筆記變成草稿。給他們大綱和真實細節，成品一定要自己再修過。"),
        ("check", [
            "我選的是具體問題，不是很廣的主題。",
            "開頭幾句就有答案。",
            "文章裡有我自己的經驗。",
            "舊文章有連到這篇。",
        ]),
        ("next", "website-without-wordpress"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("website-without-wordpress", None, 7, "2026-12-06", kind="funnels", mission="site",
en={
    "title": "Build a small business website without WordPress",
    "desc": "The simpler options in 2026 (website builders, all-in-one platforms, link-in-bio pages), what each suits, and the pages every small site needs.",
    "blocks": [
        ("p", "WordPress is powerful, but it means hosting, plugins, updates and security to manage. Most small businesses, coaches and creators can get a good site without it, often in a weekend."),
        ("h2", "Your options"),
        ("table", ["Option", "Good for", "Watch out for"], [
            ["Website builders (Wix, Squarespace, Framer)", "A polished brochure site or portfolio", "Selling and email often cost extra"],
            ["All-in-one platforms (Systeme.io, Kajabi)", "Pages + email + checkout + courses together", "Design is simpler than a specialist builder"],
            ["Link-in-bio pages", "Creators who live on social media", "Not a real website for search"],
            ["AI site builders", "A fast first draft from a description", "Check every claim and fix generic text"],
        ]),
        ("p", "If you plan to sell, collect emails or run a course, an all-in-one platform saves stitching tools together. Systeme.io, for example, includes a blog, funnels, email and checkout on its free plan (2,000 contacts, 3 funnels; checked 6 December 2026)."),
        ("h2", "The pages every small site needs"),
        ("ol", [
            "<b>Home:</b> who you help, with what, and one main button.",
            "<b>About:</b> why you, with a real photo (see " + g("en", "write-your-about-page", "how to write an About page") + ").",
            "<b>Services or products:</b> what's included, price or \"from\" price, how to start.",
            "<b>Proof:</b> real reviews, examples or results, with permission.",
            "<b>Contact:</b> email, form or WhatsApp, and your response time.",
            "<b>Legal:</b> privacy policy, and terms if you sell.",
        ]),
        ("h2", "Quick setup checklist"),
        ("check", [
            "I bought my own domain name (not only the free subdomain).",
            "The site looks right on my phone.",
            "There's one clear action on every page.",
            "I connected Google Search Console.",
            "I added an email sign-up with something useful to give away.",
        ]),
        ("tip", "Need a logo first? Fiverr Logo Maker gives you quick options; for a full site design, Fiverr also has web designers who work on the main builders. Ask which platform they'll build on so you can edit it yourself later."),
        ("cta", "Try Systeme.io's free plan", SIO),
        ("next", "write-your-about-page"),
    ],
},
zh={
    "title": "不用 WordPress，也能做好小生意網站",
    "desc": "2026 年比較簡單的選擇（架站工具、一站式平台、連結頁）、各自適合誰，以及每個小網站都需要的頁面。",
    "blocks": [
        ("p", "WordPress 很強，但你要自己處理主機、外掛、更新和資安。大部分小生意、教練和創作者不用它也能做出好網站，常常一個週末就完成。"),
        ("h2", "你的選擇"),
        ("table", ["選項", "適合", "要注意"], [
            ["架站工具（Wix、Squarespace、Framer）", "精緻的形象網站或作品集", "賣東西和 email 常常要另外付費"],
            ["一站式平台（Systeme.io、Kajabi）", "頁面 + email + 結帳 + 課程在一起", "設計比專門的架站工具簡單"],
            ["連結頁（link in bio）", "主要在社群上活動的創作者", "對搜尋來說不算真正的網站"],
            ["AI 架站工具", "用描述快速產生初稿", "每一句都要確認，改掉空泛的文字"],
        ]),
        ("p", "如果你打算賣東西、收 email 或開課，一站式平台可以省下把工具串在一起的麻煩。例如 Systeme.io 的免費方案就包含部落格、漏斗、email 和結帳（2,000 個聯絡人、3 個漏斗；2026 年 12 月 6 日查詢）。"),
        ("h2", "每個小網站都需要的頁面"),
        ("ol", [
            "<b>首頁：</b>你幫誰、解決什麼，加一個主要按鈕。",
            "<b>關於：</b>為什麼是你，放一張真實照片（看" + g("zh", "write-your-about-page", "關於頁怎麼寫") + "）。",
            "<b>服務或產品：</b>包含什麼、價格或起價、怎麼開始。",
            "<b>證明：</b>真實評價、案例或成果，先取得同意。",
            "<b>聯絡：</b>email、表單或 WhatsApp，以及多久會回覆。",
            "<b>法律頁：</b>隱私權政策，有賣東西的話加上條款。",
        ]),
        ("h2", "快速設定清單"),
        ("check", [
            "我買了自己的網域（不只用免費子網域）。",
            "網站在手機上看起來正常。",
            "每一頁都有一個清楚的行動。",
            "我連上了 Google Search Console。",
            "我加了 email 訂閱，並送一個有用的東西。",
        ]),
        ("tip", "需要先有 Logo？Fiverr Logo Maker 可以很快給你幾個選項；要做整個網站設計，Fiverr 上也有熟悉各大架站工具的網頁設計師。先問清楚他們用哪個平台做，之後你才能自己改。"),
        ("cta", "試用 Systeme.io 免費方案", SIO),
        ("next", "write-your-about-page"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
PROMPT_COPY_EN = """Act as a direct-response copy editor. My product: [WHAT]. Customer: [WHO, THEIR PROBLEM IN THEIR WORDS].
Proof I genuinely have: [REVIEWS, NUMBERS, EXAMPLES]. Price and offer: [DETAILS].
Write 3 versions of [HEADLINE / EMAIL / AD / PRODUCT DESCRIPTION]:
A) problem-first, B) result-first, C) story-first (use only the facts above).
Plain language, short sentences, no hype words, no claims I can't prove. Then tell me which you'd test first and why."""
PROMPT_COPY_ZH = """請你當直效行銷文案編輯。我的產品：[是什麼]。客人：[誰，用他們的話描述他們的問題]。
我真的有的證明：[評價、數字、案例]。價格和優惠：[細節]。
幫我寫 3 個版本的 [標題／email／廣告／商品說明]：
A）先講問題，B）先講結果，C）先講故事（只能用上面的事實）。
用白話、短句，不要誇張的字，不要我無法證明的說法。最後告訴我你會先測試哪一個、為什麼。"""

guide("copywriting-basics-with-ai", None, 8, "2026-12-06", kind="aibiz", mission="sales",
en={
    "title": "Copywriting basics: write words that sell, with AI as your helper",
    "desc": "The few principles behind copy that works, a simple formula, a reusable AI prompt, and the editing checklist that turns an AI draft into something people trust.",
    "blocks": [
        ("p", "Copywriting is writing that asks someone to do something: buy, sign up, reply. AI can produce copy in seconds, but most of it sounds the same. The skill is knowing what to feed it and what to cut."),
        ("h2", "Five principles that matter more than any formula"),
        ("ol", [
            "<b>Know one reader.</b> Write to a specific person with a specific problem, not \"everyone\".",
            "<b>Use their words.</b> Copy phrases from reviews, DMs and questions. That's how they describe the problem.",
            "<b>Lead with the outcome.</b> People buy the result (more time, fewer mistakes), not the features.",
            "<b>Prove it.</b> Real reviews, numbers and examples. Without proof, claims sound like hype.",
            "<b>Ask clearly.</b> One action, one button, and what happens after they click.",
        ]),
        ("h2", "A simple formula: PAS"),
        ("table", ["Part", "What you write"], [
            ["Problem", "Name the problem the way the reader feels it"],
            ["Agitate", "Show what it costs them (time, money, stress), honestly"],
            ["Solve", "Your offer, the proof, and the next step"],
        ]),
        ("p", "Other formulas (AIDA, before–after–bridge) work too. They're all ways to make sure you cover the problem, the result and the proof."),
        ("h2", "Your AI prompt"),
        ("copy", "Prompt: three copy versions", PROMPT_COPY_EN),
        ("h2", "Edit the AI draft"),
        ("check", [
            "I removed hype words (revolutionary, game-changing, unlock).",
            "Every claim is true and I can show proof.",
            "It sounds like me reading it aloud.",
            "The first line works on its own (people skim on phones).",
            "There's one clear call to action.",
        ]),
        ("tip", "For a big launch, a professional copywriter can be worth it. Fiverr has sales-page and email copywriters; look for samples in your industry and ask how they research your customer."),
        ("warn", "Some claims are regulated (health, finance, income). Never promise results you can't guarantee, and follow the advertising rules for your industry and country."),
        ("next", "write-your-about-page"),
    ],
},
zh={
    "title": "文案基礎：寫出會賣的文字，讓 AI 當你的幫手",
    "desc": "好文案背後的幾個原則、一個簡單公式、可以重複使用的 AI 提示詞，以及把 AI 草稿改成讓人信任的修改清單。",
    "blocks": [
        ("p", "文案就是請別人做一件事的文字：購買、訂閱、回覆。AI 幾秒就能寫出文案，但大多讀起來都一樣。真正的功夫在於知道要餵它什麼、要刪掉什麼。"),
        ("h2", "比任何公式都重要的五個原則"),
        ("ol", [
            "<b>只寫給一個讀者。</b>寫給一個有具體問題的具體的人，不是寫給「所有人」。",
            "<b>用他們的話。</b>從評價、私訊和提問裡抄下他們的說法，那就是他們描述問題的方式。",
            "<b>先講結果。</b>大家買的是結果（更多時間、更少出錯），不是功能。",
            "<b>拿出證明。</b>真實評價、數字和案例。沒有證明，說法聽起來就像在吹。",
            "<b>清楚地請求。</b>一個行動、一個按鈕，再說明按下去之後會發生什麼。",
        ]),
        ("h2", "一個簡單公式：PAS"),
        ("table", ["部分", "要寫什麼"], [
            ["問題（Problem）", "用讀者的感受說出問題"],
            ["放大（Agitate）", "誠實地說出它讓他們付出什麼（時間、錢、壓力）"],
            ["解決（Solve）", "你的方案、證明，和下一步"],
        ]),
        ("p", "其他公式（AIDA、前後對比橋接）也可以。它們都是在確保你講到問題、結果和證明。"),
        ("h2", "你的 AI 提示詞"),
        ("copy", "提示詞：三個文案版本", PROMPT_COPY_ZH),
        ("h2", "修改 AI 草稿"),
        ("check", [
            "我刪掉了誇張的字（革命性、顛覆、解鎖）。",
            "每一個說法都是真的，而且我拿得出證明。",
            "大聲唸出來，聽起來像我會說的話。",
            "第一句單獨看也成立（大家在手機上都是快速掃過）。",
            "只有一個清楚的行動呼籲。",
        ]),
        ("tip", "大型上線活動，請專業文案可能很值得。Fiverr 上有銷售頁和 email 文案寫手；找有你這個產業作品的人，問他們會怎麼研究你的客人。"),
        ("warn", "有些說法受法規限制（健康、金融、收入）。不要承諾你無法保證的結果，並遵守你的產業和國家的廣告規範。"),
        ("next", "write-your-about-page"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("write-your-about-page", None, 6, "2026-12-06", kind="funnels", mission="site",
en={
    "title": "How to write an About page that builds trust (and isn't about you)",
    "desc": "Why the About page is one of the most-read pages on small sites, the structure that works, and a fill-in template.",
    "blocks": [
        ("p", "On small business sites, the About page is often one of the most visited pages. People check it right before deciding whether to trust you. The trick: it's about the reader first, and you second."),
        ("h2", "A structure that works"),
        ("ol", [
            "<b>Who you help and with what</b> (one or two sentences, from the reader's side).",
            "<b>Why you</b>: your relevant experience, training, or the problem you solved for yourself.",
            "<b>How you work</b>: your approach, what makes it different, what you won't do.",
            "<b>Proof</b>: a few real reviews, clients, numbers or media mentions (with permission).",
            "<b>The human part</b>: a real photo, where you're based, one personal detail.",
            "<b>Next step</b>: one button (book a call, see services, join the email list).",
        ]),
        ("h2", "Fill-in template"),
        ("copy", "About page template", "I help [WHO] [GET WHAT RESULT] without [COMMON FRUSTRATION].\n\nI started [BUSINESS] after [REAL REASON / EXPERIENCE]. Since then I've [RELEVANT, TRUE ACHIEVEMENTS].\n\nHow I work: [2–3 SENTENCES ON YOUR APPROACH].\n\nWhat clients say: \"[REAL REVIEW]\" — [NAME, WITH PERMISSION]\n\nI'm based in [PLACE]. When I'm not working, [ONE HUMAN DETAIL].\n\n[BUTTON: NEXT STEP]"),
        ("h2", "Common mistakes"),
        ("ul", [
            "Starting with \"I was born in…\". Start with the reader's problem.",
            "Stock photos of strangers. Use a real photo of you or your team.",
            "Vague words (passionate, innovative). Replace them with facts.",
            "No next step at the end.",
        ]),
        ("p", "No good photo of yourself? A local photographer for an hour is worth it; for a matching banner or brand graphics, Fiverr has designers, and Fiverr Logo Maker can give you a simple logo to go with it."),
        ("tip", "Ask AI to rewrite your draft \"from the reader's point of view\" and to flag sentences that sound like empty claims. Keep your real story; cut the filler."),
        ("check", [
            "The first sentence says who I help.",
            "There's a real photo.",
            "There's at least one piece of proof.",
            "The page ends with one clear button.",
        ]),
        ("next", "video-sales-letter-script"),
    ],
},
zh={
    "title": "關於頁怎麼寫才能建立信任（而且重點不是你）",
    "desc": "為什麼關於頁是小網站最多人看的頁面之一、有效的結構，以及一份填空範本。",
    "blocks": [
        ("p", "小生意網站上，關於頁常常是最多人看的頁面之一。大家在決定要不要信任你之前，會先點進來看。訣竅是：先講讀者，再講你。"),
        ("h2", "有效的結構"),
        ("ol", [
            "<b>你幫誰、解決什麼</b>（一兩句，從讀者的角度寫）。",
            "<b>為什麼是你</b>：相關的經驗、訓練，或你曾經幫自己解決的問題。",
            "<b>你怎麼做</b>：你的做法、哪裡不一樣、哪些事你不做。",
            "<b>證明</b>：幾則真實評價、客戶、數字或媒體報導（先取得同意）。",
            "<b>人的那一面</b>：一張真實照片、你在哪裡、一個個人小細節。",
            "<b>下一步</b>：一個按鈕（預約通話、看服務、加入電子報）。",
        ]),
        ("h2", "填空範本"),
        ("copy", "關於頁範本", "我幫助 [誰] [得到什麼結果]，不用再 [常見的困擾]。\n\n我會開始 [你的生意]，是因為 [真實的原因／經驗]。之後我 [相關、真實的成就]。\n\n我的做法：[2–3 句說明你的方法]。\n\n客戶怎麼說：「[真實評價]」— [名字，已取得同意]\n\n我在 [地點]。不工作的時候，[一個生活小細節]。\n\n[按鈕：下一步]"),
        ("h2", "常見錯誤"),
        ("ul", [
            "用「我出生在…」開頭。改成從讀者的問題開始。",
            "用陌生人的圖庫照片。放你或團隊的真實照片。",
            "空泛的字（熱情、創新）。換成事實。",
            "結尾沒有下一步。",
        ]),
        ("p", "沒有好看的個人照？花一小時請在地攝影師很值得；要搭配的橫幅或品牌圖像，Fiverr 上有設計師，Fiverr Logo Maker 也能給你一個簡單的 Logo。"),
        ("tip", "請 AI「從讀者的角度」改寫你的草稿，並標出聽起來像空話的句子。保留你的真實故事，刪掉填充的部分。"),
        ("check", [
            "第一句就說出我幫誰。",
            "有一張真實照片。",
            "至少有一個證明。",
            "頁面最後有一個清楚的按鈕。",
        ]),
        ("next", "video-sales-letter-script"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("video-sales-letter-script", None, 8, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Video sales letters (VSL): a simple script structure for small businesses",
    "desc": "What a VSL is, when it beats a written sales page, a 9-part script you can fill in, and how to film it with a phone.",
    "blocks": [
        ("p", "A video sales letter (VSL) is a sales page in video form: usually you talking to camera, or slides with your voice. It works well when people need to see and hear you before they trust you: coaching, services, courses."),
        ("h2", "VSL or written page?"),
        ("table", ["Use a VSL when…", "Use a written page when…"], [
            ["Trust in you as a person sells it", "Buyers compare details and specs"],
            ["The offer needs explaining", "The offer is simple and cheap"],
            ["You're comfortable on camera", "You'd rather write"],
        ]),
        ("p", "Many pages use both: a short video at the top and the written page below for people who'd rather read."),
        ("h2", "A 9-part script"),
        ("ol", [
            "<b>Hook (first 10 seconds):</b> the result or the problem, said plainly.",
            "<b>Who it's for</b> (and who it isn't for).",
            "<b>The problem</b> in your viewer's words.",
            "<b>Why the usual fixes don't work.</b>",
            "<b>Your approach</b>, and why you're the one teaching it.",
            "<b>Proof:</b> real results, reviews, examples.",
            "<b>The offer:</b> exactly what they get.",
            "<b>Price and guarantee</b>, if you offer one.",
            "<b>Call to action:</b> what to click and what happens next.",
        ]),
        ("p", "Keep it as short as it can be while covering all nine. For a low-priced product a few minutes is plenty; higher prices can justify longer."),
        ("h2", "Filming it simply"),
        ("ul", [
            "Phone on a tripod at eye level, facing a window for light.",
            "A clip-on microphone: clear sound matters more than a sharp picture.",
            "Read from short bullet points, not a full script, so you sound natural.",
            "Add captions: many people watch with the sound off.",
            "Light background music under the talking keeps it from feeling flat. Epidemic Sound's business plans are licensed for commercial videos like this (check which plan you're on).",
        ]),
        ("tip", "Not comfortable editing? A video editor on Fiverr can cut your raw takes, add captions and music. See our " + g("en", "wf-5-filming", "filming guide") + " for setting up at home."),
        ("next", "sales-page-structure"),
    ],
},
zh={
    "title": "影片銷售信（VSL）：小生意也能用的簡單腳本結構",
    "desc": "VSL 是什麼、什麼時候比文字銷售頁好、一份 9 段式填空腳本，以及怎麼用手機拍。",
    "blocks": [
        ("p", "影片銷售信（VSL）就是影片版的銷售頁：通常是你對著鏡頭說話，或是投影片配上你的聲音。當大家需要先看到你、聽到你才會信任你時，效果特別好：教練、服務、課程。"),
        ("h2", "VSL 還是文字頁？"),
        ("table", ["這些情況用 VSL", "這些情況用文字頁"], [
            ["靠對「你這個人」的信任來成交", "買家會比較細節和規格"],
            ["方案需要解釋", "方案簡單、便宜"],
            ["你在鏡頭前很自在", "你比較喜歡寫"],
        ]),
        ("p", "很多頁面兩個都用：上面放一支短影片，下面是給喜歡用讀的人的文字頁。"),
        ("h2", "9 段式腳本"),
        ("ol", [
            "<b>開場鉤子（前 10 秒）：</b>直接說出結果或問題。",
            "<b>適合誰</b>（以及不適合誰）。",
            "<b>問題</b>，用觀眾的話說。",
            "<b>為什麼一般的方法沒用。</b>",
            "<b>你的方法</b>，以及為什麼由你來教。",
            "<b>證明：</b>真實成果、評價、案例。",
            "<b>方案內容：</b>他們到底會拿到什麼。",
            "<b>價格和保證</b>（如果有的話）。",
            "<b>行動呼籲：</b>要點哪裡、之後會發生什麼。",
        ]),
        ("p", "在講完這九段的前提下，越短越好。便宜的產品幾分鐘就夠了；價格越高，可以講得越長。"),
        ("h2", "簡單拍攝"),
        ("ul", [
            "手機放腳架、和眼睛同高，面向窗戶取光。",
            "用領夾式麥克風：聲音清楚比畫面銳利更重要。",
            "看簡短的重點唸，不要照全文唸，聽起來比較自然。",
            "加字幕：很多人是關聲音在看。",
            "說話底下放一點輕音樂，影片才不會太乾。Epidemic Sound 的商業方案授權涵蓋這類商業影片（請確認你的方案）。",
        ]),
        ("tip", "不擅長剪輯？Fiverr 上的剪輯師可以幫你剪素材、上字幕和配樂。在家架設拍攝環境，可以看我們的" + g("zh", "wf-5-filming", "拍攝教學") + "。"),
        ("next", "sales-page-structure"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("instagram-and-facebook-for-small-business", None, 8, "2026-12-06", kind="workflow", mission="content",
en={
    "title": "Instagram and Facebook for small business: what to post and what to skip in 2026",
    "desc": "How the two Meta platforms differ, a simple weekly mix that works for small brands, and whether a Facebook page is still worth the effort.",
    "blocks": [
        ("p", "Instagram and Facebook are both run by Meta and can be managed together, but people use them differently. Instagram is for discovery through Reels, photos and Stories. Facebook is strong for groups, local communities, events and an older audience."),
        ("h2", "Which one deserves your time?"),
        ("table", ["If your customers…", "Focus on"], [
            ["Are under about 40, visual buyers (food, beauty, fashion, travel)", "Instagram"],
            ["Are local, older, or in community groups", "Facebook page + groups"],
            ["Search for you before buying", "Both, kept up to date"],
            ["Are businesses", "Consider LinkedIn first"],
        ]),
        ("h2", "Is a Facebook page still worth it?"),
        ("p", "For reach alone, often not: organic posts from pages reach few people. But a page is still useful as a business listing (reviews, hours, messages), for running Meta ads (you need a page), and for local customers who check Facebook before visiting. Keep it accurate and active, even if you post less often there."),
        ("h2", "A simple weekly mix"),
        ("table", ["Post type", "How often", "Example"], [
            ["Reel (short video)", "2–3 a week", "A tip, a before/after, behind the scenes"],
            ["Carousel", "1 a week", "Step-by-step or a mini guide"],
            ["Stories", "Most days", "Polls, questions, daily life"],
            ["Proof", "1 a week", "A customer review or result (with permission)"],
        ]),
        ("h2", "What to skip"),
        ("ul", [
            "Buying followers or using engagement groups. It hurts reach and trust.",
            "Posting the same thing everywhere without adjusting the first line and format.",
            "Chasing every trend. Pick ones that fit your message.",
            "Links in every caption: Instagram captions aren't clickable. Use your bio link and Stories.",
        ]),
        ("tip", "Batch a week of posts in one sitting, then schedule them. Metricool schedules Instagram and Facebook (plus other platforms) from one calendar and shows when your followers are online. See " + g("en", "best-time-to-post-on-social-media", "finding your best time to post") + "."),
        ("promo", "metricool"),
        ("next", "best-time-to-post-on-social-media"),
    ],
},
zh={
    "title": "小生意經營 Instagram 和 Facebook：2026 年該發什麼、可以略過什麼",
    "desc": "兩個 Meta 平台有什麼不同、小品牌適用的每週發文組合，以及粉專還值不值得經營。",
    "blocks": [
        ("p", "Instagram 和 Facebook 都是 Meta 的，可以一起管理，但大家用的方式不同。Instagram 靠 Reels、照片和限時動態被發現；Facebook 擅長社團、在地社群、活動，用戶年齡層也比較高。"),
        ("h2", "哪一個值得你花時間？"),
        ("table", ["如果你的客人…", "重心放在"], [
            ["大約 40 歲以下、重視視覺（餐飲、美妝、服飾、旅遊）", "Instagram"],
            ["在地、年紀較長，或活躍在社團", "Facebook 粉專 + 社團"],
            ["買之前會先搜尋你", "兩個都要，保持資訊正確"],
            ["是企業客戶", "先考慮 LinkedIn"],
        ]),
        ("h2", "Facebook 粉專還值得經營嗎？"),
        ("p", "如果只看觸及，常常不值得：粉專的自然貼文能觸及的人很少。但粉專還是有用：它像一份商家資料（評價、營業時間、訊息），投放 Meta 廣告也需要粉專，而且在地客人上門前常會先看 Facebook。就算在那裡發文比較少，也要讓資訊正確、看起來有在經營。"),
        ("h2", "簡單的每週組合"),
        ("table", ["貼文類型", "頻率", "例子"], [
            ["Reels（短影片）", "每週 2–3 支", "小技巧、前後對比、幕後花絮"],
            ["輪播圖", "每週 1 篇", "步驟教學或迷你指南"],
            ["限時動態", "大部分的日子", "投票、問答、日常"],
            ["證明", "每週 1 篇", "客人評價或成果（先取得同意）"],
        ]),
        ("h2", "可以略過的"),
        ("ul", [
            "買粉或加入互讚群組。這會傷害觸及和信任。",
            "每個平台貼一樣的東西，沒有調整開頭和格式。",
            "每個趨勢都追。挑跟你的訊息搭得上的就好。",
            "每篇文案都放連結：Instagram 文案的連結點不開。用個人檔案連結和限時動態。",
        ]),
        ("tip", "一次做好一週的貼文，再排程發布。Metricool 能在同一個行事曆排程 Instagram 和 Facebook（還有其他平台），也會告訴你粉絲什麼時候在線上。看" + g("zh", "best-time-to-post-on-social-media", "找出你的最佳發文時間") + "。"),
        ("promo", "metricool"),
        ("next", "best-time-to-post-on-social-media"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("best-time-to-post-on-social-media", None, 6, "2026-12-06", kind="workflow", mission="content",
en={
    "title": "How to find your best time to post on social media (ignore the generic charts)",
    "desc": "Why \"best time to post\" charts rarely fit your account, how to find your own times from your data, and a 4-week test you can run.",
    "blocks": [
        ("p", "You've seen the charts: \"post at 11am on Wednesdays\". They're averages across millions of accounts in different countries and industries. Your best time depends on when <b>your</b> followers are online, in <b>their</b> time zone."),
        ("h2", "Where to find your own data"),
        ("ul", [
            "<b>Instagram and Facebook:</b> professional account insights show when your followers are most active.",
            "<b>TikTok:</b> business or creator account analytics include follower activity by hour.",
            "<b>Threads, LinkedIn, YouTube:</b> each shows some audience and post timing data in its own analytics.",
            "<b>A scheduler:</b> Metricool suggests best times for each connected account based on your own audience, in one place.",
        ]),
        ("h2", "A 4-week test"),
        ("ol", [
            "Pick 2–3 time slots from your data (for example morning commute, lunch, evening).",
            "Rotate similar posts across those slots for 4 weeks.",
            "Compare reach and engagement per slot, not per post.",
            "Keep the winner as your default and re-check every few months.",
        ]),
        ("table", ["Metric", "What it tells you"], [
            ["Reach in the first hour", "Whether your followers were online"],
            ["Saves and shares", "Whether the content was worth keeping"],
            ["Profile visits / link clicks", "Whether it moved people towards you"],
        ]),
        ("tip", "Timing helps, but content matters more. A great post at an average time beats a weak post at the \"perfect\" time. Consistency (similar times, every week) also helps followers know when to expect you."),
        ("warn", "Audience in several countries? Check where most followers are (your analytics shows top cities or countries) and schedule for them, not for your own time zone."),
        ("promo", "metricool"),
        ("next", "influencer-and-ugc-marketing"),
    ],
},
zh={
    "title": "怎麼找出你的最佳發文時間（別管那些通用圖表）",
    "desc": "為什麼「最佳發文時間」圖表很少適合你的帳號、怎麼從自己的數據找出時間，以及可以照做的 4 週測試。",
    "blocks": [
        ("p", "你一定看過那種圖：「週三早上 11 點發文最好」。那是幾百萬個不同國家、不同產業帳號的平均。你的最佳時間取決於<b>你的</b>粉絲什麼時候在線上，而且是<b>他們</b>的時區。"),
        ("h2", "去哪裡找自己的數據"),
        ("ul", [
            "<b>Instagram 和 Facebook：</b>專業帳號的洞察報告會顯示粉絲最活躍的時段。",
            "<b>TikTok：</b>商業或創作者帳號的數據分析有粉絲每小時的活躍度。",
            "<b>Threads、LinkedIn、YouTube：</b>各自的數據分析都有一些受眾和發文時間的資料。",
            "<b>排程工具：</b>Metricool 會依照你自己的受眾，為每個連結的帳號建議最佳時間，全部在同一個地方。",
        ]),
        ("h2", "4 週測試"),
        ("ol", [
            "從數據裡挑 2–3 個時段（例如早上通勤、午餐、晚上）。",
            "連續 4 週，把類似的貼文輪流放在這幾個時段。",
            "比較每個時段的觸及和互動，不是比較單篇。",
            "把勝出的時段當預設，每隔幾個月再檢查一次。",
        ]),
        ("table", ["指標", "代表什麼"], [
            ["第一小時的觸及", "你的粉絲當時在不在線上"],
            ["收藏和分享", "內容值不值得留下來"],
            ["個人檔案瀏覽／連結點擊", "有沒有讓人更靠近你"],
        ]),
        ("tip", "時間有幫助，但內容更重要。一般時段的好貼文，勝過「完美時段」的普通貼文。固定（每週差不多的時間）也能讓粉絲知道什麼時候會看到你。"),
        ("warn", "粉絲分布在好幾個國家？看看大部分粉絲在哪裡（數據分析會列出主要城市或國家），照他們的時間排程，不是照你自己的時區。"),
        ("promo", "metricool"),
        ("next", "influencer-and-ugc-marketing"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("influencer-and-ugc-marketing", None, 8, "2026-12-06", kind="workflow", mission="content",
en={
    "title": "Influencer and UGC marketing for small brands: a practical start",
    "desc": "The difference between influencers and UGC creators, how to find and brief them on a small budget, and the disclosure rules to follow.",
    "blocks": [
        ("p", "Influencer marketing pays someone with an audience to show your product to their followers. UGC (user-generated content) pays a creator to make videos or photos that <b>you</b> post or use in ads. Both work for small brands; they solve different problems."),
        ("table", ["", "Influencer", "UGC creator"], [
            ["You pay for", "Their audience + content", "Content only"],
            ["Posted on", "Their account", "Your account or ads"],
            ["Best for", "Reach and trust", "Ads and product pages"],
        ]),
        ("h2", "Finding the right people"),
        ("ul", [
            "<b>Start small:</b> nano and micro creators (roughly 1,000–50,000 followers) often have closer audiences and are more affordable.",
            "<b>Check fit, not follower count:</b> do their followers look like your customers? Read the comments.",
            "<b>Look for fake signals:</b> sudden follower jumps, generic comments, very low engagement for the size.",
            "<b>Start with customers:</b> happy customers who already post are often the most believable creators.",
            "<b>Marketplaces:</b> Fiverr has UGC creators and video makers; check samples, reviews and usage rights before ordering.",
        ]),
        ("h2", "A brief that gets good results"),
        ("copy", "Creator brief template", "Product: [WHAT, KEY BENEFIT]\nWho it's for: [CUSTOMER]\nThe one message: [WHAT VIEWERS SHOULD REMEMBER]\nMust show: [PRODUCT IN USE, RESULT]\nAvoid: [CLAIMS YOU CAN'T MAKE, COMPETITORS]\nFormat: [LENGTH, VERTICAL, CAPTIONS]\nUsage rights: [WHERE AND HOW LONG YOU CAN USE IT, ADS OR NOT]\nDeadline and payment: [DATES, FEE OR FREE PRODUCT]"),
        ("p", "Give creators freedom in <i>how</i> they say it. Their own style is why their audience trusts them."),
        ("h2", "Disclosure rules"),
        ("warn", "Paid or gifted posts must be clearly labelled (for example the platform's paid-partnership label, or #ad). Most countries' advertising rules require it, and the platforms do too. Put it in your brief so it's never forgotten."),
        ("check", [
            "I know whether I want reach (influencer) or content (UGC).",
            "I checked each creator's audience and comments.",
            "My brief covers the message, must-shows and usage rights.",
            "Disclosure is in the brief.",
        ]),
        ("next", "build-an-online-community"),
    ],
},
zh={
    "title": "小品牌的網紅與 UGC 行銷：實際的起步方法",
    "desc": "網紅和 UGC 創作者有什麼不同、小預算怎麼找人和寫需求，以及要遵守的揭露規則。",
    "blocks": [
        ("p", "網紅行銷是付錢請有粉絲的人，把你的產品介紹給他們的粉絲。UGC（用戶生成內容）是付錢請創作者拍影片或照片，由<b>你</b>發布或用在廣告上。兩種對小品牌都有用，解決的是不同問題。"),
        ("table", ["", "網紅", "UGC 創作者"], [
            ["你付的是", "他們的受眾 + 內容", "只有內容"],
            ["發在", "他們的帳號", "你的帳號或廣告"],
            ["最適合", "觸及和信任", "廣告和商品頁"],
        ]),
        ("h2", "找到對的人"),
        ("ul", [
            "<b>從小的開始：</b>奈米和微網紅（大約 1,000–50,000 粉絲）的受眾通常比較緊密，費用也比較負擔得起。",
            "<b>看適不適合，不是看粉絲數：</b>他們的粉絲像不像你的客人？去讀留言。",
            "<b>注意造假訊號：</b>粉絲突然暴增、留言很制式、以規模來說互動低得不正常。",
            "<b>從客人開始：</b>本來就會發文的滿意客人，常常是最可信的創作者。",
            "<b>接案平台：</b>Fiverr 上有 UGC 創作者和影片製作者；下單前先看作品、評價和使用權。",
        ]),
        ("h2", "能拿到好成果的需求單"),
        ("copy", "創作者需求單範本", "產品：[是什麼、主要好處]\n給誰：[客人]\n唯一的訊息：[觀眾應該記住什麼]\n一定要拍到：[產品使用中、成果]\n避免：[不能說的話、競爭對手]\n格式：[長度、直式、字幕]\n使用權：[可以用在哪裡、多久、能不能下廣告]\n期限和費用：[日期、費用或免費產品]"),
        ("p", "<i>怎麼說</i>就交給創作者。他們的受眾信任他們，就是因為他們自己的風格。"),
        ("h2", "揭露規則"),
        ("warn", "付費或收到贈品的貼文都要清楚標示（例如平台的付費合作標籤，或 #廣告）。大部分國家的廣告規範都這樣要求，平台也是。把它寫進需求單，就不會忘記。"),
        ("check", [
            "我清楚自己要的是觸及（網紅）還是內容（UGC）。",
            "我看過每位創作者的受眾和留言。",
            "需求單寫了訊息、必拍內容和使用權。",
            "需求單裡有揭露規定。",
        ]),
        ("next", "build-an-online-community"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("build-an-online-community", None, 8, "2026-12-06", kind="courses", mission="autopilot",
en={
    "title": "How to build an online community around your business",
    "desc": "Where to host it, how to get the first 50 members talking, a weekly rhythm that keeps it alive, and when a paid community makes sense.",
    "blocks": [
        ("p", "A community is a place where your customers or followers talk to <b>each other</b>, not just to you. Done well, it builds loyalty, answers questions for you, and gives you endless content ideas. Done badly, it's an empty room you feel guilty about."),
        ("h2", "Where to host it"),
        ("table", ["Option", "Good for", "Trade-off"], [
            ["WhatsApp, LINE or Telegram group", "Small, chatty, local groups", "Messy as it grows; you don't own it"],
            ["Facebook group", "Free, people already use it", "Distractions; algorithm decides who sees posts"],
            ["Discord", "Gaming, tech, younger audiences", "Confusing for beginners"],
            ["Community inside a course platform", "Customers of a course or membership", "Usually part of a paid plan"],
        ]),
        ("p", "Many course and funnel platforms include a community area next to your courses. Systeme.io, Kajabi and others offer one, which keeps members, lessons and payments in the same place."),
        ("h2", "Getting the first 50 members talking"),
        ("ol", [
            "Invite people personally: customers, email subscribers, engaged followers.",
            "Write a welcome post that asks every new member one easy question.",
            "Reply to every post in the first weeks. Your energy sets the tone.",
            "Tag members to connect them (\"Ann, you asked about this last week\").",
            "Share wins from members (with permission), not only your own content.",
        ]),
        ("h2", "A weekly rhythm"),
        ("table", ["Day", "Post"], [
            ["Monday", "Weekly goal or question thread"],
            ["Wednesday", "A tip, a short video or a live Q&amp;A"],
            ["Friday", "Wins of the week"],
        ]),
        ("h2", "Free or paid?"),
        ("p", "Start free to learn what members value. Charge when the community delivers something specific (accountability, expert access, resources) and you can show up for it consistently."),
        ("check", [
            "I picked a platform my members already use or can learn easily.",
            "I have simple rules and a welcome post.",
            "I set a weekly rhythm I can keep.",
        ]),
        ("next", "membership-sites-explained"),
    ],
},
zh={
    "title": "怎麼圍繞你的生意，經營一個線上社群",
    "desc": "要放在哪裡、怎麼讓前 50 位成員開始聊天、讓社群持續活躍的每週節奏，以及什麼時候適合收費。",
    "blocks": [
        ("p", "社群是讓你的客人或粉絲<b>彼此</b>交流的地方，不只是跟你說話。經營得好，它會建立忠誠度、幫你回答問題，還能給你源源不絕的內容點子。經營不好，就是一個讓你有罪惡感的空房間。"),
        ("h2", "要放在哪裡"),
        ("table", ["選項", "適合", "代價"], [
            ["WhatsApp、LINE 或 Telegram 群組", "小型、愛聊天、在地的群組", "變大之後很亂；不是你的平台"],
            ["Facebook 社團", "免費，大家本來就在用", "干擾多；演算法決定誰看得到"],
            ["Discord", "遊戲、科技、年輕族群", "新手會覺得複雜"],
            ["課程平台內建社群", "課程或會員的客人", "通常要付費方案"],
        ]),
        ("p", "很多課程和漏斗平台都在課程旁邊附社群區。Systeme.io、Kajabi 等都有，讓成員、課程和付款都在同一個地方。"),
        ("h2", "讓前 50 位成員開始聊天"),
        ("ol", [
            "親自邀請：客人、電子報訂閱者、常互動的粉絲。",
            "寫一篇歡迎貼文，請每位新成員回答一個簡單的問題。",
            "前幾週每篇都回覆。你的熱度決定社群的氣氛。",
            "標記成員、幫他們牽線（「Ann，妳上週問過這個」）。",
            "分享成員的成果（先取得同意），不要只發你自己的內容。",
        ]),
        ("h2", "每週節奏"),
        ("table", ["星期", "貼文"], [
            ["週一", "本週目標或提問串"],
            ["週三", "一個技巧、一支短影片或直播問答"],
            ["週五", "本週好消息"],
        ]),
        ("h2", "免費還是收費？"),
        ("p", "先免費，了解成員重視什麼。等社群能提供具體的東西（互相督促、專家請教、資源），而且你能穩定出現，再開始收費。"),
        ("check", [
            "我選了成員本來就在用、或很容易學會的平台。",
            "我有簡單的規則和歡迎貼文。",
            "我訂了做得到的每週節奏。",
        ]),
        ("next", "membership-sites-explained"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("choose-a-niche", None, 8, "2026-12-06", kind="workflow", mission="start",
en={
    "title": "How to choose a niche (and the common reasons online businesses fail)",
    "desc": "A practical way to pick who you serve, how to test it before you build anything, and the mistakes that end most small online businesses.",
    "blocks": [
        ("p", "A niche is a specific group of people with a specific problem you help with. \"Fitness\" isn't a niche; \"strength training for busy mums over 40\" is. A clear niche makes everything easier: content ideas, pricing, word of mouth."),
        ("h2", "Three questions to find yours"),
        ("table", ["Question", "Why it matters"], [
            ["What do people already ask me for help with?", "Proof you have useful knowledge"],
            ["Who has this problem and pays to solve it?", "Proof there's a market"],
            ["Could I talk about this every week for 2 years?", "Proof you'll stay consistent"],
        ]),
        ("h2", "Test before you build"),
        ("ol", [
            "Write 10 posts or short videos for the niche and watch which get saves, shares and questions.",
            "Talk to 5–10 people in the niche. Ask about their problem, not your idea.",
            "Offer something small (a call, a template, a pre-sale) and see if anyone pays.",
            "Only then build the bigger thing: a course, a membership, a full funnel.",
        ]),
        ("h2", "Why most online businesses fail"),
        ("ul", [
            "<b>No clear customer.</b> Talking to everyone means no one feels it's for them.",
            "<b>Building before selling.</b> Months spent on a product nobody asked for.",
            "<b>Giving up too early.</b> Content and SEO usually take many months to build momentum.",
            "<b>One traffic source.</b> One algorithm change or suspension and sales stop. Build an email list.",
            "<b>Underpricing.</b> Too cheap to be worth your time, so you burn out.",
            "<b>Tool hopping.</b> Switching platforms instead of doing the work.",
        ]),
        ("tip", "Testing a niche cheaply: a one-page offer with a sign-up form or a pre-sale checkout is enough. Systeme.io's free plan covers that (3 funnels, 2,000 contacts; checked 6 December 2026), so you don't pay for tools before you have buyers."),
        ("warn", "Be wary of anyone promising quick income from a \"secret niche\". Our " + g("en", "realistic-ways-to-earn-online", "honest guide to earning online") + " covers what's realistic."),
        ("check", [
            "I can describe my customer and their problem in one sentence.",
            "I've talked to at least 5 people in this niche.",
            "Someone has paid (or pre-ordered) something small.",
        ]),
        ("next", "realistic-ways-to-earn-online"),
    ],
},
zh={
    "title": "怎麼選利基（以及網路生意失敗的常見原因）",
    "desc": "實際挑選服務對象的方法、開始做之前怎麼測試，以及讓大部分小型網路生意收掉的錯誤。",
    "blocks": [
        ("p", "利基（niche）就是一群有特定問題、而你能幫上忙的特定的人。「健身」不是利基；「40 歲以上忙碌媽媽的肌力訓練」才是。利基清楚，所有事情都變簡單：內容點子、定價、口碑。"),
        ("h2", "找出利基的三個問題"),
        ("table", ["問題", "為什麼重要"], [
            ["大家本來就會找我幫什麼忙？", "證明你有有用的知識"],
            ["誰有這個問題，而且願意花錢解決？", "證明有市場"],
            ["我能每週談這個話題，連續 2 年嗎？", "證明你能持續"],
        ]),
        ("h2", "做之前先測試"),
        ("ol", [
            "為這個利基寫 10 篇貼文或短影片，看哪些被收藏、分享、提問。",
            "跟這個利基裡的 5–10 個人聊。問他們的問題，不要問你的點子。",
            "先賣一個小東西（一次諮詢、一份範本、預購），看有沒有人付錢。",
            "這之後才做大的：課程、會員、完整漏斗。",
        ]),
        ("h2", "大部分網路生意失敗的原因"),
        ("ul", [
            "<b>沒有清楚的客人。</b>對所有人說話，等於沒有人覺得是在跟他說。",
            "<b>先做再賣。</b>花好幾個月做沒人要的產品。",
            "<b>太早放棄。</b>內容和 SEO 通常要好幾個月才會開始有動能。",
            "<b>只有一個流量來源。</b>演算法一改或帳號被停，銷售就停了。要經營 email 名單。",
            "<b>定價太低。</b>便宜到不值得你花時間，最後燃燒殆盡。",
            "<b>一直換工具。</b>換平台，而不是把事情做完。",
        ]),
        ("tip", "低成本測試利基：一頁有訂閱表單或預購結帳的頁面就夠了。Systeme.io 免費方案就做得到（3 個漏斗、2,000 個聯絡人；2026 年 12 月 6 日查詢），還沒有買家之前不用先花錢買工具。"),
        ("warn", "有人承諾「秘密利基」讓你快速賺錢，要小心。什麼是實際的，看我們" + g("zh", "realistic-ways-to-earn-online", "誠實的網路賺錢指南") + "。"),
        ("check", [
            "我能用一句話說出我的客人和他們的問題。",
            "我至少跟這個利基裡的 5 個人聊過。",
            "已經有人為一個小東西付錢（或預購）。",
        ]),
        ("next", "realistic-ways-to-earn-online"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("conversion-rate-and-ab-testing", None, 8, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Conversion rate and A/B testing: improve your pages without guessing",
    "desc": "What conversion rate means, where small businesses usually lose people, the changes worth testing first, and how to run a fair A/B test.",
    "blocks": [
        ("p", "Your conversion rate is the share of visitors who do what the page asks: sign up, book, buy. If 1,000 people visit and 30 sign up, that's 3%. Small improvements here are often cheaper than finding more visitors."),
        ("h2", "Where people usually drop off"),
        ("ul", [
            "<b>Unclear headline:</b> visitors can't tell in 5 seconds what it is and who it's for.",
            "<b>Mismatch:</b> the ad or post promised one thing, the page talks about another.",
            "<b>Too many choices:</b> several buttons, menus and links competing.",
            "<b>No proof:</b> no reviews, examples or faces.",
            "<b>Friction:</b> long forms, slow loading, a checkout that's awkward on a phone.",
        ]),
        ("h2", "What to test first"),
        ("table", ["Change", "Effort", "Typical impact"], [
            ["Headline", "Low", "Often the biggest"],
            ["Button text and position", "Low", "Medium"],
            ["Form length", "Low", "Medium to high"],
            ["Adding proof near the button", "Medium", "Medium"],
            ["Offer or price", "High", "Can be large"],
        ]),
        ("h2", "How to run a fair A/B test"),
        ("ol", [
            "Change <b>one</b> thing. Two changes at once and you won't know which worked.",
            "Split traffic evenly between version A and B, at the same time.",
            "Decide in advance how long you'll run it (usually at least 1–2 weeks, to include weekdays and weekends).",
            "Wait for enough results. With very little traffic, results swing by chance: aim for at least around 100 conversions per version before trusting a difference.",
            "Keep the winner, write down what you learned, test the next thing.",
        ]),
        ("tip", "Low traffic? Instead of A/B tests, watch 5 people use your page on their phone and ask them what's unclear. You'll find the biggest problems in an afternoon."),
        ("p", "Many funnel tools have A/B testing built in. Systeme.io, for example, lets you split-test funnel pages on its plans, so you don't need a separate tool."),
        ("check", [
            "I know my current conversion rate for my main page.",
            "My headline says what it is and who it's for.",
            "Each test changes only one thing.",
        ]),
        ("next", "ads-funnel-basics"),
    ],
},
zh={
    "title": "轉換率與 A/B 測試：不用猜，也能改善你的頁面",
    "desc": "轉換率是什麼、小生意通常在哪裡流失人、最值得先測試的改變，以及怎麼做公平的 A/B 測試。",
    "blocks": [
        ("p", "轉換率是訪客中照頁面要求做了動作的比例：訂閱、預約、購買。1,000 人來看、30 人訂閱，就是 3%。在這裡小小的改善，常常比找更多訪客還便宜。"),
        ("h2", "大家通常在哪裡離開"),
        ("ul", [
            "<b>標題不清楚：</b>訪客 5 秒內看不出這是什麼、給誰的。",
            "<b>對不上：</b>廣告或貼文說的是一件事，頁面講的是另一件事。",
            "<b>選擇太多：</b>好幾個按鈕、選單和連結互相搶。",
            "<b>沒有證明：</b>沒有評價、案例或真人。",
            "<b>阻力：</b>表單太長、載入太慢、結帳在手機上很難用。",
        ]),
        ("h2", "先測試什麼"),
        ("table", ["改變", "工作量", "通常的影響"], [
            ["標題", "低", "常常最大"],
            ["按鈕文字和位置", "低", "中"],
            ["表單長度", "低", "中到高"],
            ["在按鈕旁加證明", "中", "中"],
            ["方案或價格", "高", "可能很大"],
        ]),
        ("h2", "怎麼做公平的 A/B 測試"),
        ("ol", [
            "只改<b>一個</b>地方。一次改兩個，你不會知道是哪個有效。",
            "同一段時間內，把流量平均分給 A 版和 B 版。",
            "事先決定要跑多久（通常至少 1–2 週，平日和週末都要包含）。",
            "等結果夠多。流量很少時，結果會因為運氣大幅擺盪：每個版本大約累積 100 次轉換以上，再相信兩者的差異。",
            "留下勝出的版本，記下學到什麼，再測下一個。",
        ]),
        ("tip", "流量很少？與其做 A/B 測試，不如看 5 個人用手機瀏覽你的頁面，問他們哪裡看不懂。一個下午就能找到最大的問題。"),
        ("p", "很多漏斗工具都內建 A/B 測試。例如 Systeme.io 的方案就能對漏斗頁面做分流測試，不需要另外的工具。"),
        ("check", [
            "我知道主要頁面目前的轉換率。",
            "標題說清楚這是什麼、給誰的。",
            "每次測試只改一個地方。",
        ]),
        ("next", "ads-funnel-basics"),
    ],
})

# ---------------------------------------------------------------------------------------------------------------
guide("ads-funnel-basics", None, 8, "2026-12-06", kind="funnels", mission="sales",
en={
    "title": "Paid ads funnels for beginners: Meta and Google ads without wasting money",
    "desc": "When paid ads make sense, how an ad connects to a funnel, a small first-test budget plan, and the numbers to watch.",
    "blocks": [
        ("p", "Meta ads run on Facebook and Instagram; Google ads run on Search and YouTube. Ads don't fix a funnel that doesn't work; they make it work faster or lose money faster. Run ads once your page already converts from free traffic (social, email, word of mouth)."),
        ("h2", "Meta ads vs Google ads"),
        ("table", ["", "Meta ads", "Google ads"], [
            ["People are…", "Scrolling, not looking for you", "Searching for a solution"],
            ["Works well for", "Visual products, freebies, events", "Searched-for services, local shops"],
            ["Creative needed", "Short videos and images", "Text ads, or video on YouTube"],
        ]),
        ("h2", "A simple ads funnel"),
        ("ol", [
            "<b>Ad:</b> one clear promise, matching the page.",
            "<b>Landing page:</b> one offer, usually a free lead magnet or a low-priced product.",
            "<b>Thank-you page:</b> what happens next, maybe a small offer.",
            "<b>Email sequence:</b> builds trust and makes the main offer over the following days.",
            "<b>Retargeting:</b> a reminder ad to people who visited but didn't act.",
        ]),
        ("h2", "Your first test"),
        ("ul", [
            "Set a budget you're fine losing completely while you learn.",
            "Test 3–5 different creatives (videos or images), with one audience and one page.",
            "Give it several days before judging; platforms need data to optimise.",
            "Turn off what clearly doesn't work; put more into what does.",
        ]),
        ("table", ["Number", "What it tells you"], [
            ["Click-through rate (CTR)", "Is the ad interesting to the people seeing it?"],
            ["Cost per lead or sale", "Can you afford this customer?"],
            ["Landing page conversion", "Is the page the problem, or the ad?"],
        ]),
        ("tip", "The creative is the biggest lever on Meta. Short videos with captions and a strong first second usually do best. Fiverr has ad video editors and UGC creators; background music from Epidemic Sound is licensed for paid ads on its business plans (check your plan)."),
        ("warn", "Read each platform's ad policies before you start. Health, finance and \"make money\" offers face extra rules, and ads with unrealistic claims get rejected or accounts restricted."),
        ("next", "conversion-rate-and-ab-testing"),
    ],
},
zh={
    "title": "新手的付費廣告漏斗：Meta 和 Google 廣告不浪費錢的做法",
    "desc": "什麼時候適合下廣告、廣告怎麼接到漏斗、第一次測試的小預算規劃，以及要看的數字。",
    "blocks": [
        ("p", "Meta 廣告投放在 Facebook 和 Instagram；Google 廣告投放在搜尋和 YouTube。廣告不會修好一個沒用的漏斗；它只會讓有用的漏斗跑得更快，或讓你虧得更快。等頁面已經能從免費流量（社群、email、口碑）帶來轉換，再開始下廣告。"),
        ("h2", "Meta 廣告 vs Google 廣告"),
        ("table", ["", "Meta 廣告", "Google 廣告"], [
            ["使用者正在…", "滑手機，不是在找你", "搜尋解決方法"],
            ["適合", "重視視覺的產品、免費贈品、活動", "大家會搜尋的服務、在地店家"],
            ["需要的素材", "短影片和圖片", "文字廣告（搜尋）、影片（YouTube）"],
        ]),
        ("h2", "簡單的廣告漏斗"),
        ("ol", [
            "<b>廣告：</b>一個清楚的承諾，跟頁面一致。",
            "<b>登陸頁：</b>一個方案，通常是免費贈品或低價產品。",
            "<b>感謝頁：</b>接下來會怎樣，也許加一個小優惠。",
            "<b>Email 序列：</b>接下來幾天建立信任，再推出主要方案。",
            "<b>再行銷：</b>對來過但沒有行動的人，放一則提醒廣告。",
        ]),
        ("h2", "你的第一次測試"),
        ("ul", [
            "設定一筆就算全部虧掉、當學費也可以接受的預算。",
            "用一個受眾、一個頁面，測試 3–5 個不同的素材（影片或圖片）。",
            "跑幾天再判斷；平台需要數據才能優化。",
            "明顯沒效的關掉，有效的加碼。",
        ]),
        ("table", ["數字", "代表什麼"], [
            ["點擊率（CTR）", "看到的人覺得廣告有趣嗎？"],
            ["每個名單或每筆訂單成本", "你負擔得起這個客人嗎？"],
            ["登陸頁轉換率", "問題出在頁面，還是廣告？"],
        ]),
        ("tip", "在 Meta 上，素材是最大的槓桿。有字幕、第一秒就抓人的短影片通常表現最好。Fiverr 上有廣告影片剪輯師和 UGC 創作者；Epidemic Sound 的商業方案授權可以用在付費廣告（請確認你的方案）。"),
        ("warn", "開始之前先讀各平台的廣告政策。健康、金融和「賺錢」類的方案有額外規定，誇大不實的廣告會被拒登，帳號也可能被限制。"),
        ("next", "conversion-rate-and-ab-testing"),
    ],
})
