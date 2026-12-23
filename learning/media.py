"""Images for PixPlay Learning articles.

PHOTOS: free Unsplash photos (Unsplash License: free for commercial use, no permission needed; we credit anyway),
        served from Unsplash's image CDN with size/format parameters.
FIGS:   original illustrations drawn in HTML/SVG with labels in each language (no third-party UI copied).
MEDIA:  which cover each article uses, and where images are inserted (block index in the article, same for en/zh).
"""
import html

esc = html.escape

PHOTOS = {
    "seo_screen": {"id": "1686061594183-8c864f508b00", "by": "1981 Digital", "user": "1981digital", "en": "A search page on a computer screen", "zh": "電腦螢幕上的搜尋頁面"},
    "magnifier": {"id": "1516382799247-87df95d790b7", "by": "Agence Olloweb", "user": "olloweb", "en": "A magnifying glass beside a laptop", "zh": "筆電旁的放大鏡"},
    "tablet_site": {"id": "1781606989061-420b8dda8a17", "by": "Detail .co", "user": "detailvideo", "en": "A website displayed on a tablet", "zh": "平板上顯示的網站"},
    "typewriter": {"id": "1586943759341-be5595944989", "by": "Markus Winkler", "user": "markuswinkler", "en": "A typewriter with a page reading \"Write something\"", "zh": "打著「寫點什麼」的打字機"},
    "cafe_smile": {"id": "1765648580808-76d75e4f3833", "by": "FOTOGRAFÍA EDITORIAL", "user": "fotografiaeditorial", "en": "A smiling woman working on a laptop at a café", "zh": "在咖啡店用筆電工作、面帶笑容的女生"},
    "tripod_camera": {"id": "1607276159787-9ef4db5c0d0b", "by": "Josh Miller", "user": "joshmillerdp", "en": "A camera on a tripod", "zh": "架在腳架上的相機"},
    "insta_phone": {"id": "1595039838779-f3780873afdd", "by": "Solen Feyissa", "user": "solenfeyissa", "en": "A phone showing the Instagram app", "zh": "打開 Instagram 的手機"},
    "wall_clock": {"id": "1563861826100-9cb868fdbe1c", "by": "Ocean Ng", "user": "oceanng", "en": "A round wall clock", "zh": "圓形掛鐘"},
    "phone_tripod": {"id": "1759393852314-59dc00faeed3", "by": "Afffect", "user": "afffect", "en": "A creator recording herself on a phone tripod", "zh": "用手機腳架自拍錄影的創作者"},
    "circle_people": {"id": "1550096141-7263640aa48c", "by": "Kylie Lugo", "user": "kylielugo", "en": "People sitting together in a circle", "zh": "圍成一圈坐著的人們"},
    "darts": {"id": "1629721671030-a83edbb11211", "by": "Afif Ramdhasuma", "user": "javaistan", "en": "Darts hitting the bullseye", "zh": "射中靶心的飛鏢"},
    "two_signs": {"id": "1643727399372-ab65bd9f0473", "by": "Sophia Kunkel", "user": "sophiakunkel", "en": "Two signs hanging side by side", "zh": "並排掛著的兩個招牌"},
    "billboard": {"id": "1691480189419-b0c138c00c10", "by": "personalgraphic.com", "user": "personal_graphic", "en": "An empty billboard in a city", "zh": "城市裡的空白廣告看板"},
    "newspaper": {"id": "1495020689067-958852a7765e", "by": "Roman Kraft", "user": "iamromankraft", "en": "Reading a newspaper on a bench", "zh": "坐在長椅上看報紙"},
    "phone_hand": {"id": "1560305527-51dc8ad5a8f8", "by": "Jae Park", "user": "jaehunpark", "en": "Holding a smartphone in a bright room", "zh": "在明亮的房間裡拿著手機"},
    "texting": {"id": "1760349748488-bd2a7ef25ea0", "by": "Chidera Faustina Okeke", "user": "thefourthwxll", "en": "Typing a message on a smartphone", "zh": "在手機上打訊息"},
    "house_model": {"id": "1560518883-ce09059eeffa", "by": "Tierra Mallorca", "user": "tierramallorca", "en": "A miniature house on a table", "zh": "桌上的迷你房屋模型"},
    "coaching_chat": {"id": "1573497620053-ea5300f94f21", "by": "Christina @ wocintechchat.com", "user": "wocintechchat", "en": "Two women talking in a coaching session", "zh": "兩位女生在諮詢中交談"},
    "robot": {"id": "1737644467636-6b0053476bb2", "by": "Gabriele Malaspina", "user": "gabrielemalaspina", "en": "A small white robot", "zh": "白色小機器人"},
    "card_exchange": {"id": "1777652918682-dec5c79d1301", "by": "Vagaro", "user": "vagaro", "en": "Two hands exchanging a business card", "zh": "兩隻手交換名片"},
    "studio_mic": {"id": "1478737270239-2f02b77fc618", "by": "Jonathan Velasquez", "user": "jonathanvez", "en": "A studio microphone", "zh": "錄音室麥克風"},
    "gift_box": {"id": "1549465220-1a8b9238cd48", "by": "Ekaterina Shevchenko", "user": "shekatherine", "en": "A wrapped gift box", "zh": "包裝好的禮物盒"},
    "pencil_laptop": {"id": "1454165804606-c3d57bc86b40", "by": "Scott Graham", "user": "amstram", "en": "Working on numbers with a pencil and laptop", "zh": "用鉛筆和筆電算數字"},
    "hourglass": {"id": "1501139083538-0139583c060f", "by": "Aron Visuals", "user": "aronvisuals", "en": "An hourglass on stones", "zh": "石頭上的沙漏"},
    "video_call": {"id": "1588196749597-9ff075ee6b5b", "by": "Chris Montgomery", "user": "cwmonty", "en": "A video call with a group on a laptop", "zh": "筆電上的多人視訊會議"},
    "shop_laptop": {"id": "1753161618037-e6a8f740fd47", "by": "Vitaly Gariev", "user": "silverkblack", "en": "Running an online clothing shop from a laptop", "zh": "用筆電經營網路服飾店"},
    "envelopes": {"id": "1762427354081-26d22739d641", "by": "Cht Gsml", "user": "karepesinde", "en": "Colourful envelopes scattered on a table", "zh": "桌上散落的彩色信封"},
    "inbox_glow": {"id": "1584543515885-b8981dbf0b5d", "by": "Le Vu", "user": "xiaowuuuuuuu", "en": "Envelope-shaped lights", "zh": "信封形狀的光點"},
    "charts": {"id": "1551288049-bebda4e38f71", "by": "Luke Chesser", "user": "lukechesser", "en": "Performance charts on a laptop screen", "zh": "筆電螢幕上的數據圖表"},
    "laptop_mug": {"id": "1593425546383-260c8b86730b", "by": "Social Mode", "user": "socialmode", "en": "A laptop beside a coffee mug", "zh": "筆電旁邊的咖啡杯"},
    "packing": {"id": "1786026632781-5d580ee117c6", "by": "GB The Green Brand", "user": "gb_the_green_brand", "en": "Labelling a package for an online order", "zh": "為網購訂單貼包裹標籤"},
    "binders": {"id": "1633520833019-e34afd4b8fad", "by": "Jonas Augustin", "user": "augustinfoto", "en": "A row of coloured binders on a shelf", "zh": "架上一排彩色資料夾"},
    "sticky_board": {"id": "1503551723145-6c040742065b", "by": "Patrick Perkins", "user": "patrickperkins", "en": "Colourful sticky notes pinned to a board", "zh": "釘在板子上的彩色便利貼"},
    "arrows": {"id": "1539992190939-08f22d7ebaad", "by": "Jon Tyson", "user": "jontyson", "en": "Standing between two direction arrows", "zh": "站在兩個方向箭頭之間"},
    "notebook_pen": {"id": "1772396867158-e26d9e6256b2", "by": "Gabriel Cox", "user": "pendulumphotographs", "en": "An open notebook with a pen on a desk", "zh": "書桌上攤開的筆記本和筆"},
    "cart": {"id": "1557821552-17105176677c", "by": "Bruno Kelzer", "user": "bruno_kelzer", "en": "A small shopping cart", "zh": "小小的購物車"},
    "meeting_laptop": {"id": "1517245386807-bb43f82c33c4", "by": "Headway", "user": "headwayio", "en": "Presenting during a meeting with a laptop", "zh": "用筆電在會議中簡報"},
    "phone_social": {"id": "1724862936518-ae7fcfc052c1", "by": "Berke Citak", "user": "berctk", "en": "Holding a phone with social media apps", "zh": "拿著有社群 App 的手機"},
    "calculator": {"id": "1626266061368-46a8f578ddd6", "by": "Towfiqu barbhuiya", "user": "towfiqu999999", "en": "Using a calculator at a desk", "zh": "在書桌上用計算機"},
    "headphones_laptop": {"id": "1610484826967-09c5720778c7", "by": "Compare Fibre", "user": "comparefibre", "en": "Learning online with headphones", "zh": "戴著耳機上線上課程"},
    "hands_team": {"id": "1582213782179-e0d53f98f2ca", "by": "Hannah Busing", "user": "hannahbusing", "en": "A group stacking hands together", "zh": "一群人把手疊在一起"},
    "ereader": {"id": "1555631545-9dc21031669b", "by": "Balázs Kétyi", "user": "balazsketyi", "en": "An e-reader on a table", "zh": "桌上的電子書閱讀器"},
    "design_mac": {"id": "1553861542-15283bc1bcd2", "by": "Eugene Chystiakov", "user": "eugenechystiakov", "en": "Designing on a laptop", "zh": "在筆電上做設計"},
    "conference": {"id": "1531058020387-3be344556be6", "by": "Jakob Dalbjörn", "user": "jakobdalbjorn", "en": "People at a conference", "zh": "研討會上的人們"},
    "mic": {"id": "1625123627242-97ef1000c6d1", "by": "Vika Strawberrika", "user": "vika_strawberrika", "en": "A microphone on white paper", "zh": "白紙上的麥克風"},
    "macbook_work": {"id": "1486312338219-ce68d2c6f44d", "by": "Glenn Carstens-Peters", "user": "glenncarstenspeters", "en": "Working on a laptop", "zh": "用筆電工作"},
    # Dec 2026 batch (Systeme.io-inspired articles): new free Unsplash photos, none reused from the source blog
    "handshake": {"id": "1549923746-c502d488b3ea", "by": "Sebastian Herrmann", "user": "officestock",
                  "en": "Two people shaking hands and smiling", "zh": "兩個人握手微笑"},
    "desk_notes": {"id": "1758876203754-1bc9d3ed514c", "by": "Vitaly Gariev", "user": "silverkblack",
                   "en": "Working at a desk with a laptop and notebook", "zh": "在書桌前用筆電和筆記本工作"},
    "home_browse": {"id": "1522152302542-71a8e5172aa1", "by": "Annie Spratt", "user": "anniespratt",
                    "en": "Working on a laptop at home", "zh": "在家用筆電工作"},
    "mail_app": {"id": "1596526131083-e8c633c948d2", "by": "Brett Jordan", "user": "brett_jordan",
                 "en": "The mail app icon on a phone", "zh": "手機上的郵件 App 圖示"},
    "laptop_table": {"id": "1507206130118-b5907f817163", "by": "LinkedIn Sales Solutions", "user": "linkedinsalesnavigator",
                     "en": "Working on a laptop at a wooden table", "zh": "在木桌前用筆電工作"},
    "typing": {"id": "1515378791036-0648a3ef77b2", "by": "Christin Hume", "user": "christinhumephoto",
               "en": "Typing on a laptop", "zh": "在筆電上打字"},
    "whiteboard": {"id": "1532622785990-d2c36a76f5a6", "by": "Kaleidico", "user": "kaleidico",
                   "en": "Two people sketching a plan on a whiteboard", "zh": "兩個人在白板上畫流程"},
    "web_screen": {"id": "1547658719-da2b51169166", "by": "Daniel Korpai", "user": "danielkorpai",
                   "en": "A monitor showing a product web page", "zh": "螢幕上的產品網頁"},
    "laptop_book": {"id": "1501504905252-473c47e087f8", "by": "Nick Morrison", "user": "nickmorrison",
                    "en": "A laptop next to an open notebook", "zh": "筆電旁邊攤開的筆記本"},
    "workspace": {"id": "1499951360447-b19be8fe80f5", "by": "Domenico Loia", "user": "domenicoloia",
                  "en": "A tidy workspace with a laptop and desktop computer", "zh": "整齊的工作桌，有筆電和桌機"},
    "cafe": {"id": "1765648580572-661613d42fb9", "by": "FOTOGRAFÍA EDITORIAL", "user": "fotografiaeditorial",
             "en": "Working on a laptop at an outdoor café", "zh": "在戶外咖啡廳用筆電工作"},
    "beach": {"id": "1715210471871-590883e6a720", "by": "Johnny Africa", "user": "johnnyafrica",
              "en": "Working from a laptop on a beach in Lombok", "zh": "在龍目島海邊用筆電工作"},
    "suitcase": {"id": "1654355252504-42c1c9dd1fe0", "by": "Anastasiia Nelen", "user": "mnelen",
                 "en": "A remote worker on the beach with a suitcase", "zh": "帶著行李箱在海邊遠端工作"},
    "nomad": {"id": "1649061267116-bf9d813b3757", "by": "Samantha Eaton", "user": "nexstand",
              "en": "A digital nomad working from a café", "zh": "在咖啡廳工作的數位遊牧者"},
    "maker": {"id": "1773146916231-e6aeae932080", "by": "Filipp Romanovski", "user": "filipp_roman_photography",
              "en": "A small business owner packing orders", "zh": "正在包裝訂單的小店老闆"},
    "salon": {"id": "1556740758-90de374c12ad", "by": "Blake Wisz", "user": "blakewisz",
              "en": "A customer at a small salon's front desk", "zh": "小美髮店櫃台的客人"},
    "creator": {"id": "1520333789090-1afc82db536a", "by": "bruce mars", "user": "brucemars",
                "en": "Writing posts with a phone and laptop", "zh": "用手機和筆電寫貼文"},
    "swing": {"id": "1650047708006-227ca59f5992", "by": "Kemal Esensoy", "user": "kemalesensoy",
              "en": "Working on a laptop from a hanging chair on a tropical beach", "zh": "在熱帶海灘的吊椅上用筆電工作"},
    "designer": {"id": "1744686909434-fd158fca1c35", "by": "TourBox", "user": "tourbox",
                 "en": "A designer drawing on a pen display in her studio", "zh": "設計師在工作室用繪圖螢幕畫圖"},
    "barista": {"id": "1556742393-d75f468bfcb0", "by": "Nathan Dumlao", "user": "nate_dumlao",
                "en": "A café owner checking a tablet at the counter", "zh": "咖啡店老闆在櫃台看平板"},
    "pro_laptop": {"id": "1611095973763-414019e72400", "by": "Docusign", "user": "docusign",
                   "en": "A professional working on a laptop at a café table", "zh": "在咖啡廳用筆電工作的專業人士"},
    "dj": {"id": "1777734448523-6b441c719d8d", "by": "Keido wvtvnvbe", "user": "wvtvnvbe",
           "en": "A DJ mixing music under colourful lights", "zh": "在彩色燈光下混音的 DJ"},
    "creator_desk": {"id": "1636971828014-0f3493cba88a", "by": "TheRegisti", "user": "theregisti",
                     "en": "A creator's desk with a laptop, camera and editing controller", "zh": "創作者的桌面：筆電、相機和剪輯控制器"},
    "editing": {"id": "1528109966604-5a6a4a964e8d", "by": "Matthew Kwong", "user": "mattykwong1",
                "en": "Editing a video on a laptop timeline", "zh": "在筆電的時間軸上剪輯影片"},
    "woman_tech": {"id": "1580894908361-967195033215", "by": "ThisisEngineering", "user": "thisisengineering",
                   "en": "A woman engineer working with code on multiple screens", "zh": "在多螢幕前寫程式的女性工程師"},
    "woman_laptop": {"id": "1562071707-7249ab429b2a", "by": "Mulberry Digital", "user": "mulberrydigital",
                     "en": "A smiling woman working on her laptop in a modern space", "zh": "在現代空間用筆電工作、帶著微笑的女性"},
    "office_it": {"id": "1766066014773-0074bf4911de", "by": "BaljkanN4", "user": "baljkann4",
                  "en": "A tech professional holding a laptop in a modern office", "zh": "在現代辦公室拿著筆電的科技工作者"},
    "team": {"id": "1519389950473-47ba0277781c", "by": "Marvin Meyer", "user": "marvelous",
             "en": "A team planning content around a table", "zh": "團隊圍著桌子規劃內容"},
    "shoot": {"id": "1695408247109-3bf125ad0538", "by": "Wesley Tingey", "user": "wesleyphotography",
              "en": "Filming content in a kitchen", "zh": "在廚房拍攝內容"},
    "studio": {"id": "1673767298248-b128f17f89af", "by": "Videodeck .co", "user": "videodeck",
               "en": "Recording and editing in a content studio", "zh": "在內容工作室錄製和剪輯"},
    "stats": {"id": "1781246435700-afec19012b45", "by": "Ngital", "user": "ngital",
              "en": "Performance charts on a laptop", "zh": "筆電上的成效圖表"},
    "lock": {"id": "1584433144859-1fc3ab64a957", "by": "Dan Nelson", "user": "danny144",
             "en": "A smartphone showing a security lock", "zh": "顯示安全鎖的手機"},
    "office": {"id": "1758876201729-e60eaf5f9194", "by": "Vitaly Gariev", "user": "silverkblack",
               "en": "Checking a notice on a phone at work", "zh": "在辦公室查看手機通知"},
    "desk": {"id": "1499750310107-5fef28a66643", "by": "Andrew Neel", "user": "andrewtneel",
             "en": "A laptop, coffee and phone on a work desk", "zh": "工作桌上的筆電、咖啡和手機"},
    "planner": {"id": "1654154196885-3810c262e626", "by": "Covene", "user": "covene",
                "en": "Planning the week in a notebook", "zh": "在筆記本上規劃一整週"},
}

# Our own behind-the-scenes photos: frames from PixPlay's client shoots (Desktop/PixPlay/Behide the scene), cropped to 4:5
# and saved as static/bts-<name>-{600,900}.jpg (served from /lp/). No third-party credit needed.
LOCAL = {
    "bts_crew": {"en": "The PixPlay production crew on four client shoots: an interview set-up, a café shoot, a home tour and an on-site gimbal shoot",
                 "zh": "PixPlay 製作團隊的四個客戶拍攝現場：訪談架設、飲料店拍攝、居家導覽、現場穩定器拍攝"},
    "bts_monitor": {"en": "Behind the camera on a PixPlay shoot: the camera monitor framing the scene while the crew films",
                    "zh": "PixPlay 拍攝現場：相機螢幕上的構圖，後面團隊正在拍"},
    "bts_tripod": {"en": "A camera on a tripod, framed and ready to film a client in her living room",
                   "zh": "架好腳架、對好構圖，準備在客戶家客廳開拍"},
    "bts_script": {"en": "Going through the script with a client before filming", "zh": "開拍前和客戶一起過腳本"},
    "bts_restaurant": {"en": "Filming a hot-pot spread at a restaurant shoot", "zh": "在餐廳拍火鍋菜色"},
    "bts_worksite": {"en": "Filming on location at a client's excavator yard", "zh": "到客戶的挖土機場地出外景"},
    "bts_chef": {"en": "Filming a chef at work in a restaurant kitchen", "zh": "在餐廳廚房拍師傅備料"},
    "bts_home": {"en": "Filming a home tour with a gimbal", "zh": "用穩定器拍居家導覽"},
    "bts_street": {"en": "Filming a host outdoors with a camera on a gimbal", "zh": "在戶外用穩定器拍主持人"},
}
LOCAL_FILE = {"bts_crew": "crew", "bts_monitor": "set-monitor", "bts_tripod": "tripod-room", "bts_script": "script-review",
              "bts_restaurant": "restaurant", "bts_worksite": "worksite", "bts_chef": "chef", "bts_home": "home",
              "bts_street": "street"}
OWN = {"en": "PixPlay on set", "zh": "PixPlay 拍攝現場"}
OWN_CREW = {"en": "Our production crew on set", "zh": "PixPlay 製作團隊・拍攝現場"}


def local_src(key, w):
    return f"/lp/bts-{LOCAL_FILE[key]}-{w}.jpg"


def local_img(lang, key, sizes, extra=""):
    return (f'<img src="{local_src(key, 900)}" srcset="{local_src(key, 600)} 600w, {local_src(key, 900)} 900w" '
            f'sizes="{sizes}" width="900" height="1125" alt="{esc(LOCAL[key][lang])}" {extra} decoding="async">')


CREDIT = {"en": "Photo", "zh": "照片"}
LOAD_COVER = 'fetchpriority="high"'
LOAD_LAZY = 'loading="lazy"'


def photo_src(key, w):
    return f"https://images.unsplash.com/photo-{PHOTOS[key]['id']}?w={w}&h={round(w * 9 / 16)}&fit=crop&auto=format&q=70"


def photo(lang, key, cover=False):
    p = PHOTOS[key]
    credit = (f'{CREDIT[lang]}: <a href="https://unsplash.com/@{p["user"]}?utm_source=pixplay_learning&utm_medium=referral" '
              f'target="_blank" rel="noopener">{esc(p["by"])}</a> / <a href="https://unsplash.com/?utm_source=pixplay_learning'
              f'&utm_medium=referral" target="_blank" rel="noopener">Unsplash</a>')
    return (f'<figure class="pic{" cover" if cover else ""}"><img src="{photo_src(key, 900)}" '
            f'srcset="{photo_src(key, 600)} 600w, {photo_src(key, 900)} 900w, {photo_src(key, 1400)} 1400w" '
            f'sizes="(min-width: 800px) 760px, 100vw" width="900" height="506" alt="{esc(p[lang])}" '
            f'{LOAD_COVER if cover else LOAD_LAZY} decoding="async">'
            f'<figcaption>{credit}</figcaption></figure>')


def hero_src(key, w):
    # 4:3 crop centred on faces, so the person stays in frame on phones and desktop
    return f"https://images.unsplash.com/photo-{PHOTOS[key]['id']}?w={w}&h={round(w * 3 / 4)}&fit=crop&crop=faces,center&auto=format&q=72"


def hero(lang, key="bts_chef"):  # one photo, no collage (owner, 16 Dec 2026)
    if key in LOCAL:
        cls = "one sq" if key == "bts_script" else "one"
        img = local_img(lang, key, "(min-width: 800px) 460px, 100vw", f'class="{cls}" fetchpriority="high"')
        if key == "bts_crew":  # collage also has a 1200px version for sharp desktop/retina
            img = img.replace(f'{local_src(key, 900)} 900w"', f'{local_src(key, 900)} 900w, {local_src(key, 1200)} 1200w"')
        return (img
                + f'<span class="hero-credit">{(OWN_CREW if key == "bts_crew" else OWN)[lang]}</span>')
    p = PHOTOS[key]
    return (f'<img src="{hero_src(key, 900)}" srcset="{hero_src(key, 600)} 600w, {hero_src(key, 900)} 900w, '
            f'{hero_src(key, 1400)} 1400w" sizes="(min-width: 800px) 460px, 100vw" width="900" height="675" '
            f'alt="{esc(p[lang])}" fetchpriority="high" decoding="async">'
            f'<span class="hero-credit">{CREDIT[lang]}: {esc(p["by"])} / Unsplash</span>')


SLIDES = [
    ("bts_script", {"en": "Strategy, scripts & content planning", "zh": "策略、腳本與內容規劃"}),
    ("bts_restaurant", {"en": "Photo & short-video shoots", "zh": "拍攝：照片與短影音"}),
    ("bts_worksite", {"en": "On-location filming: shops, homes, worksites", "zh": "到現場拍：店面、居家、工地"}),
    ("editing", {"en": "Production & editing, sped up with AI", "zh": "用 AI 加速製作與剪輯"}),
    ("stats", {"en": "Posting & performance tracking", "zh": "發布與成效追蹤"}),
]


def slideshow(lang):
    slides, dots = [], []
    for i, (key, cap) in enumerate(SLIDES):
        load = LOAD_LAZY if i else ""
        if key in LOCAL:
            slides.append(f'<figure class="slide">{local_img(lang, key, "(min-width: 800px) 500px, 100vw", load)}'
                          f'<figcaption><b>{esc(cap[lang])}</b><span>{OWN[lang]}</span></figcaption></figure>')
            dots.append(f'<button type="button" class="sdot{" on" if i == 0 else ""}" aria-label="{i + 1}" data-slide="{i}"></button>')
            continue
        p = PHOTOS[key]
        slides.append(f'<figure class="slide"><img src="{tall_src(key, 900)}" srcset="{tall_src(key, 600)} 600w, '
                      f'{tall_src(key, 900)} 900w" sizes="(min-width: 800px) 500px, 100vw" '
                      f'width="900" height="1125" alt="{esc(p[lang])}" {load} decoding="async">'
                      f'<figcaption><b>{esc(cap[lang])}</b><span>{CREDIT[lang]}: {esc(p["by"])} / Unsplash</span></figcaption></figure>')
        dots.append(f'<button type="button" class="sdot{" on" if i == 0 else ""}" aria-label="{i + 1}" data-slide="{i}"></button>')
    return f'<div class="show" data-show><div class="slides">{"".join(slides)}</div><div class="sdots">{"".join(dots)}</div></div>'


def tall_src(key, w):
    return f"https://images.unsplash.com/photo-{PHOTOS[key]['id']}?w={w}&h={round(w * 5 / 4)}&fit=crop&auto=format&q=70"


def thumb(key):
    return f'<img class="acard-img" src="{photo_src(key, 600)}" width="600" height="338" alt="" loading="lazy" decoding="async">'


# ------------------------------------------------------------------------------------------------ illustrations
L = {
    "flow": {
        "en": ["You", "share a helpful post with your link", "Reader", "clicks and signs up or buys", "Company",
               "pays you a share", "Same price for the reader. The company pays you from its marketing budget."],
        "zh": ["你", "分享有幫助的內容＋專屬連結", "讀者", "點進去註冊或購買", "廠商", "分你一份佣金",
               "讀者價格一樣，廠商從行銷預算付你錢。"],
    },
    "recurring": {
        "en": ["One customer, over 12 months (example)", "One-time", "Recurring", "Month", "paid once", "paid every month",
               "Example: $20/month tool, 30% commission. Not a promise, just maths."],
        "zh": ["一個客人，12 個月內（舉例）", "一次性", "月月分潤", "月", "只付一次", "每個月都付",
               "舉例：月費 20 美元的工具、佣金 30%。只是算數，不是保證。"],
    },
    "chat": {
        "en": ["AI chat", "Here is my brief: home bakers who sell on Instagram… Give me 7 Threads post ideas: WHO + HASSLE + FIX.",
               "Here are 7 ideas:", "Home bakers: answering \"how much?\" 20 times a day? Put your price list in your bio link.",
               "Selling out on weekends? Post your order cut-off time every Thursday.",
               "Photos look dull? Shoot by the window at 10am. No ring light needed.",
               "Example of step 2: your brief + the ideas prompt."],
        "zh": ["AI 對話", "這是我的介紹：在 IG 接單的手作甜點店…請給我 7 個 Threads 貼文點子：誰＋麻煩＋解法。",
               "這是 7 個點子：", "做甜點接單的人：一天要回 20 次「多少錢？」直接把價目表放在個人簡介連結。",
               "週末總是賣完？每週四先公告這週的截單時間。", "照片看起來很暗？早上十點靠窗拍，不用買補光燈。",
               "步驟 2 的範例：你的介紹＋點子提示詞。"],
    },
    "calendar": {
        "en": [["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], "This week · Threads", "7 posts scheduled",
               ["Price list tip", "Behind the scenes", "Customer question", "Order cut-off", "Before / after",
                "Weekend menu", "Ask: what next?"], "Example of a batched week: write once, schedule all 7."],
        "zh": [["一", "二", "三", "四", "五", "六", "日"], "本週 · Threads", "已排程 7 篇",
               ["價目表小技巧", "幕後花絮", "客人問題", "截單時間", "前後對比", "週末菜單", "問大家想看什麼"],
               "一次排好一週的範例：寫一次，7 篇全部排程。"],
    },
    "tools3": {
        "en": [("Metricool", "Schedule", "posts + stats", "cal"), ("ManyChat", "Auto-reply", "comments + DMs", "chat"),
               ("Make", "Connect", "apps run by themselves", "link"), "Three different jobs. Pick by where your time goes."],
        "zh": [("Metricool", "排程", "發文＋數據", "cal"), ("ManyChat", "自動回覆", "留言＋私訊", "chat"),
               ("Make", "串接", "App 自己跑", "link"), "三件不同的工作。看你的時間花在哪裡來選。"],
    },
    "adsvscontent": {
        "en": ["Visitors over time (illustration)", "Ads", "Content", "you stop paying", "old posts keep getting found",
               "Ads are fast but stop when the budget stops. Content builds up."],
        "zh": ["流量隨時間的變化（示意）", "廣告", "內容", "停止付費", "舊文章還是一直被找到",
               "廣告快，但預算停了就沒了。內容會一直累積。"],
    },
}

ICON = {
    "cal": '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
    "chat": '<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg>',
    "link": '<svg viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
}


def fig(lang, key):
    t = L[key][lang]
    if key == "flow":
        steps = [(t[0], t[1], "#D6193D", "🙋"), (t[2], t[3], "#3B5BDB", "👀"), (t[4], t[5], "#0B8A86", "🏢")]
        nodes = '<span class="fl-arrow">→</span>'.join(
            f'<span class="fl-node" style="--c:{c}"><span class="fl-e">{e}</span><b>{esc(a)}</b><small>{esc(b)}</small></span>'
            for a, b, c, e in steps)
        return f'<figure class="fig"><div class="flow">{nodes}</div><figcaption>{esc(t[6])}</figcaption></figure>'
    if key == "recurring":
        bars = []
        for m in range(12):
            x = 72 + m * 20
            bars.append(f'<rect x="{x}" y="{150 - 36}" width="14" height="36" rx="3" fill="#0B8A86"/>')
        one = '<rect x="72" y="114" width="14" height="36" rx="3" fill="#D6193D"/>'
        months = "".join(f'<text x="{79 + m * 20}" y="168" font-size="10" text-anchor="middle" fill="#6b6f78">{m + 1}</text>' for m in range(12))
        svg = f'''<svg viewBox="0 0 330 200" role="img" aria-label="{esc(t[0])}">
<text x="10" y="18" font-size="13" font-weight="800" fill="#17181c">{esc(t[0])}</text>
<g transform="translate(0,-60)"><text x="10" y="132" font-size="11" font-weight="800" fill="#D6193D">{esc(t[1])}</text>{one}
<text x="94" y="132" font-size="10" fill="#6b6f78">{esc(t[4])}</text></g>
<g transform="translate(0,10)"><text x="10" y="132" font-size="11" font-weight="800" fill="#0B8A86">{esc(t[2])}</text>{"".join(bars)}{months}
<text x="10" y="168" font-size="10" fill="#6b6f78">{esc(t[3])}</text></g>
</svg>'''
        return f'<figure class="fig chart">{svg}<figcaption>{esc(t[6])}</figcaption></figure>'
    if key == "chat":
        ideas = "".join(f"<li>{esc(x)}</li>" for x in t[3:6])
        return f'''<figure class="fig"><div class="chatui"><div class="chat-top"><i></i><i></i><i></i><span>{esc(t[0])}</span></div>
<div class="bub me">{esc(t[1])}</div><div class="bub ai"><b>{esc(t[2])}</b><ol>{ideas}</ol><span class="more">+4…</span></div></div>
<figcaption>{esc(t[6])}</figcaption></figure>'''
    if key == "calendar":
        days, title, badge, posts, cap = t
        times = ["09:10", "13:05", "20:15", "09:30", "13:20", "20:05", "13:40"]
        cells = "".join(f'<div class="cal-d"><span>{esc(d)}</span><div class="cal-p"><small>{times[i]}</small>{esc(posts[i])}</div></div>'
                        for i, d in enumerate(days))
        return f'''<figure class="fig"><div class="calui"><div class="cal-top"><b>{esc(title)}</b><span>✓ {esc(badge)}</span></div>
<div class="cal-g">{cells}</div></div><figcaption>{esc(cap)}</figcaption></figure>'''
    if key == "tools3":
        cards = "".join(f'<div class="t3"><span class="t3-i">{ICON[ic]}</span><b>{esc(job)}</b><small>{esc(what)}</small><em>{esc(name)}</em></div>'
                        for name, job, what, ic in t[:3])
        return f'<figure class="fig"><div class="tools3">{cards}</div><figcaption>{esc(t[3])}</figcaption></figure>'
    if key == "adsvscontent":
        svg = f'''<svg viewBox="0 0 330 190" role="img" aria-label="{esc(t[0])}">
<text x="10" y="18" font-size="13" font-weight="800" fill="#17181c">{esc(t[0])}</text>
<line x1="20" y1="160" x2="320" y2="160" stroke="#ececf0" stroke-width="2"/>
<path d="M20 160 L40 80 L170 80 L178 158 L320 158" fill="none" stroke="#D6193D" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M20 158 C90 152 140 135 190 110 S280 52 320 40" fill="none" stroke="#0B8A86" stroke-width="3.5"/>
<line x1="174" y1="70" x2="174" y2="160" stroke="#D6193D" stroke-dasharray="4 4"/>
<text x="180" y="76" font-size="10.5" fill="#D6193D" font-weight="700">{esc(t[3])}</text>
<text x="44" y="72" font-size="12" font-weight="800" fill="#D6193D">{esc(t[1])}</text>
<text x="262" y="34" font-size="12" font-weight="800" fill="#0B8A86">{esc(t[2])}</text>
<text x="200" y="128" font-size="10.5" fill="#0B8A86" font-weight="700">{esc(t[4])}</text>
</svg>'''
        return f'<figure class="fig chart">{svg}<figcaption>{esc(t[5])}</figcaption></figure>'
    raise KeyError(key)


# which cover each article uses + inserts: (insert before block index, ("img"|"fig", key)) - applied to en and zh
MEDIA = {
    "what-is-affiliate-marketing": {"cover": "cafe", "insert": [(2, ("fig", "flow")), (6, ("fig", "recurring"))]},
    "week-of-threads-posts-with-claude": {"cover": "creator", "insert": [(10, ("fig", "chat"))]},
    "schedule-threads-posts-metricool": {"cover": "planner", "insert": [(10, ("fig", "calendar"))]},
    "why-take-affiliate-marketing-seriously": {"cover": "beach", "insert": [(3, ("img", "suitcase"))]},
    "make-vs-manychat-vs-metricool": {"cover": "desk", "insert": [(2, ("fig", "tools3"))]},
    "short-video-content-workflow": {"cover": "creator_desk", "insert": []},
    "wf-1-brand-positioning": {"cover": "team", "insert": []},
    "wf-2-brand-look": {"cover": "desk", "insert": []},
    "wf-3-30-foundation-videos": {"cover": "planner", "insert": []},
    "wf-4-scripting": {"cover": "creator", "insert": []},
    "wf-5-filming": {"cover": "shoot", "insert": []},
    "wf-6-editing": {"cover": "editing", "insert": []},
    "wf-7-posting-scheduling": {"cover": "stats", "insert": []},
    "how-to-use-epidemic-sound": {"cover": "dj", "insert": []},
    "how-to-find-a-logo-designer-on-fiverr": {"cover": "designer", "insert": []},
    "fiverr-price-guide": {"cover": "nomad", "insert": []},
    "hire-a-video-editor-on-fiverr": {"cover": "studio", "insert": []},
    "manychat-comment-to-dm": {"cover": "office", "insert": []},
    "manychat-for-salons-and-cafes": {"cover": "salon", "insert": []},
    "manychat-for-tutors-and-coaches": {"cover": "handshake", "insert": []},
    "manychat-vs-meta-business-agent": {"cover": "whiteboard", "insert": []},
    "hire-an-ai-video-creator-on-fiverr": {"cover": "editing", "insert": []},
    "is-affiliate-marketing-passive-income": {"cover": "swing", "insert": []},
    "what-is-metricool": {"cover": "stats", "insert": []},
    "metricool-integrations": {"cover": "creator_desk", "insert": []},
    "metricool-google-business-profile": {"cover": "barista", "insert": []},
    "metricool-team-access": {"cover": "team", "insert": []},
    "metricool-linkedin": {"cover": "pro_laptop", "insert": []},
    "avoid-account-suspension": {"cover": "lock", "insert": [(9, ("img", "office"))]},
    "affiliate-marketing-step-by-step": {"cover": "desk_notes", "insert": []},
    "how-to-choose-affiliate-programs": {"cover": "handshake", "insert": []},
    "realistic-ways-to-earn-online": {"cover": "home_browse", "insert": []},
    "email-marketing-basics": {"cover": "mail_app", "insert": []},
    "build-an-email-list": {"cover": "laptop_table", "insert": []},
    "welcome-email-sequence-with-ai": {"cover": "typing", "insert": []},
    "what-is-a-sales-funnel": {"cover": "whiteboard", "insert": []},
    "landing-page-with-ai": {"cover": "web_screen", "insert": []},
    "create-an-online-course": {"cover": "laptop_book", "insert": []},
    "marketing-tools-small-business": {"cover": "workspace", "insert": []},
    "email-subject-lines-and-copy": {"cover": "envelopes", "insert": []},
    "email-deliverability": {"cover": "inbox_glow", "insert": []},
    "email-marketing-metrics": {"cover": "charts", "insert": []},
    "choose-an-email-marketing-tool": {"cover": "laptop_mug", "insert": []},
    "emails-for-online-shops": {"cover": "packing", "insert": []},
    "email-segmentation": {"cover": "binders", "insert": []},
    "build-your-first-sales-funnel": {"cover": "sticky_board", "insert": []},
    "landing-vs-sales-vs-squeeze-page": {"cover": "arrows", "insert": []},
    "sales-page-structure": {"cover": "notebook_pen", "insert": []},
    "upsell-downsell-cross-sell": {"cover": "cart", "insert": []},
    "webinar-funnel": {"cover": "meeting_laptop", "insert": []},
    "social-media-funnel": {"cover": "phone_social", "insert": []},
    "how-to-price-an-online-course": {"cover": "calculator", "insert": []},
    "online-course-platforms-compared": {"cover": "headphones_laptop", "insert": []},
    "membership-sites-explained": {"cover": "hands_team", "insert": []},
    "sell-digital-products": {"cover": "ereader", "insert": []},
    "ai-image-tools-for-marketing": {"cover": "design_mac", "insert": []},
    "find-leads-with-ai": {"cover": "conference", "insert": []},
    "ai-for-course-creation": {"cover": "mic", "insert": []},
    "funnel-builders-compared": {"cover": "macbook_work", "insert": []},
    "content-marketing-small-business": {"cover": "maker", "insert": [(3, ("fig", "adsvscontent")), (6, ("img", "salon"))]},
    "seo-basics-ai-search": {"cover": "seo_screen", "insert": []},
    "blog-posts-that-rank": {"cover": "magnifier", "insert": []},
    "website-without-wordpress": {"cover": "tablet_site", "insert": []},
    "copywriting-basics-with-ai": {"cover": "typewriter", "insert": []},
    "write-your-about-page": {"cover": "cafe_smile", "insert": []},
    "video-sales-letter-script": {"cover": "tripod_camera", "insert": []},
    "instagram-and-facebook-for-small-business": {"cover": "insta_phone", "insert": []},
    "best-time-to-post-on-social-media": {"cover": "wall_clock", "insert": []},
    "influencer-and-ugc-marketing": {"cover": "phone_tripod", "insert": []},
    "build-an-online-community": {"cover": "circle_people", "insert": []},
    "choose-a-niche": {"cover": "darts", "insert": []},
    "conversion-rate-and-ab-testing": {"cover": "two_signs", "insert": []},
    "ads-funnel-basics": {"cover": "billboard", "insert": []},
    "write-a-newsletter-people-read": {"cover": "newspaper", "insert": []},
    "mobile-friendly-email-design": {"cover": "phone_hand", "insert": []},
    "email-vs-sms-vs-whatsapp": {"cover": "texting", "insert": []},
    "email-marketing-for-real-estate-agents": {"cover": "house_model", "insert": []},
    "email-marketing-for-coaches": {"cover": "coaching_chat", "insert": []},
    "automate-business-tasks": {"cover": "robot", "insert": []},
    "crm-basics-small-business": {"cover": "card_exchange", "insert": []},
    "summits-and-podcasts-for-leads": {"cover": "studio_mic", "insert": []},
    "affiliate-bonuses-and-email": {"cover": "gift_box", "insert": []},
    "pricing-marketing-services": {"cover": "pencil_laptop", "insert": []},
    "how-long-should-an-online-course-be": {"cover": "hourglass", "insert": []},
    "webinar-software-compared": {"cover": "video_call", "insert": []},
    "ecommerce-platforms-compared": {"cover": "shop_laptop", "insert": []},
}


def apply(guides):
    """Set each guide's cover and insert image blocks (highest index first so positions stay valid)."""
    for slug, m in MEDIA.items():
        g = guides[slug]
        g["cover"] = m["cover"]
        for lang in ("en", "zh"):
            blocks = list(g[lang]["blocks"])
            for pos, block in sorted(m["insert"], key=lambda x: -x[0]):
                blocks.insert(pos, block)
            g[lang]["blocks"] = blocks


# Home hero (owner, 19 Dec 2026): replaces the on-set photo with a "content plan" board built from the site's own
# frameworks: what you sell x who buys (64 Video Topics), hooks tested A vs B (Hook Maker), and a planned week.
BOARD = {
    "en": {"title": "Content plan", "tag": "Week 1", "grid": "Who it's for", "sell": "What you sell",
           "rows": ["Birthday cakes", "Egg-free cakes", "Cupcake boxes"], "cols": ["Busy parents", "Allergy families", "Offices"],
           "pick": "Egg-free cake × allergy family", "hooks": "Hook test", "a": "Curiosity", "b": "Loss aversion",
           "a_line": "“The one thing we never put in our cakes.”", "b_line": "“Most party cakes aren't safe for her. This one is.”",
           "win": "keep the winner", "days": ["M", "T", "W", "T", "F", "S", "S"],
           "plan": ["Problem", "", "How we fix it", "", "Mistake to avoid", "", "Result"], "label": "A content plan: a what-you-sell by who-buys grid, two hooks tested against each other, and a week of planned posts"},
    "zh": {"title": "內容企劃", "tag": "第 1 週", "grid": "給誰看", "sell": "你賣什麼",
           "rows": ["生日蛋糕", "無蛋蛋糕", "杯子蛋糕禮盒"], "cols": ["忙碌爸媽", "過敏家庭", "辦公室"],
           "pick": "無蛋蛋糕 × 過敏家庭", "hooks": "開頭測試", "a": "好奇心", "b": "損失規避",
           "a_line": "「我們的蛋糕，永遠不放這一樣。」", "b_line": "「大部分派對蛋糕她都不能吃，這個可以。」",
           "win": "留下表現好的", "days": ["一", "二", "三", "四", "五", "六", "日"],
           "plan": ["痛點", "", "怎麼解決", "", "常見錯誤", "", "成果"], "label": "內容企劃板：你賣什麼 × 誰會買的表格、兩個開頭互相測試、一週的發文計畫"},
}


def strategy_board(lang):
    b = BOARD[lang]
    head = "".join(f"<span>{esc(c)}</span>" for c in b["cols"])
    rows = ""
    for r, name in enumerate(b["rows"]):
        cells = "".join(f'<i class="{"on" if (r, c) == (1, 1) else ""}"></i>' for c in range(3))
        rows += f'<div class="sb-row"><b>{esc(name)}</b>{cells}</div>'
    week = "".join(f'<div class="sb-day{" on" if p else ""}"><small>{esc(d)}</small>{f"<span>{esc(p)}</span>" if p else ""}</div>'
                   for d, p in zip(b["days"], b["plan"]))
    return (f'<div class="sboard" role="img" aria-label="{esc(b["label"])}">'
            f'<div class="sb-top"><strong>📋 {esc(b["title"])}</strong><em>{esc(b["tag"])}</em></div>'
            f'<div class="sb-card"><div class="sb-cap">{esc(b["sell"])} × {esc(b["grid"])}</div>'
            f'<div class="sb-grid"><div class="sb-row sb-h"><b></b>{head}</div>{rows}</div>'
            f'<div class="sb-pick">🎯 {esc(b["pick"])}</div></div>'
            f'<div class="sb-card"><div class="sb-cap">🪝 {esc(b["hooks"])}</div>'
            f'<div class="sb-ab"><div><em>A · {esc(b["a"])}</em><p>{esc(b["a_line"])}</p><div class="sb-bar"><span style="width:46%"></span></div></div>'
            f'<div class="win"><em>B · {esc(b["b"])}</em><p>{esc(b["b_line"])}</p><div class="sb-bar"><span style="width:78%"></span></div></div></div>'
            f'<div class="sb-note">✓ {esc(b["win"])}</div></div>'
            f'<div class="sb-week">{week}</div></div>')
