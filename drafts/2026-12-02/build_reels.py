"""Builds drafts/2026-12-02/reel_01.json (fa) and reel_02.json (en) from one shared visual plan."""
import json, pathlib

D = "2026-12-02"
HERE = pathlib.Path(__file__).parent
AI = "AI-generated object (Figma, gemini-3.1-flash-lite-image)"
AI_FULL = "AI-generated object (Figma, gemini-3.1-flash-image)"
R = "2026-12-01 evening (stage 1); re-checked 2026-12-02 morning"
R1 = "2026-12-01 evening (stage 1); morning re-fetch blocked, corroborated by search results 2026-12-02"

EV = {
 "tt": {"url": "https://www.sec.gov/Archives/edgar/data/0000946581/000162828026075217/exhibit9918k.htm", "publisher": "Take-Two Interactive (Form 8-K press release)", "event_date": "2026-11", "retrieved_at": "2026-12-02 morning",
   "claim": "Day one retail sales reached $3.79 billion, a new record for entertainment across any medium; 'biggest entertainment launch in history'; company estimates through end of day 19 Nov worldwide."},
 "abc": {"url": "https://abcnews.com/GMA/Culture/grand-theft-auto-vi-breaks-1st-day-sales-record/story?id=138328412", "publisher": "ABC News", "event_date": "2026-11-20", "retrieved_at": R1,
   "claim": "Per Take-Two: $3.79B first-day retail sales, record for entertainment across any medium."},
 "boom": {"url": "https://www.creativeboom.com/insight/why-gta-6-is-the-years-biggest-campaign-for-a-brand-that-refuses-to-sell-ad-space/", "publisher": "Creative Boom (Katy Cowan)", "event_date": "2026-11-18", "retrieved_at": "2026-12-02 morning",
   "claim": "'Rockstar refuses product placement, yet brands everywhere are copying Vice City.' Take-Two CEO Strauss Zelnick reportedly: 'all the brands are made up.' In-game parody brands designed in-house."},
 "cbq_tj": {"url": "https://www.creativebloq.com/news/from-burger-king-to-shrek-gta-vi-trend-jacking-is-out-of-control", "publisher": "Creative Bloq", "event_date": "2026-10-22", "retrieved_at": "2026-12-02 morning",
   "claim": "Brands from Burger King to Hyundai, JBL and Axe dressed posts in GTA VI's style; 'lazy trendjacking that's more likely to attract ridicule'."},
 "dr_ss": {"url": "https://news.designrush.com/specsavers-gta-vi-launch-gta-transport-partnership-marketing-stunt", "publisher": "DesignRush", "event_date": "2026-11-19", "retrieved_at": "2026-12-02 morning",
   "claim": "Specsavers' 'Biggest Partnership of All Time' with GTA Transport Ltd, a haulage company in Leicester; free eye test for every GTA Transport driver; plays on 'Should've gone to Specsavers'; Neil Liddle: 'It might not be the GTA partnership I originally had in mind, but a deal's a deal.'"},
 "cbq_ss": {"url": "https://www.creativebloq.com/news/the-specsavers-gta-6-campaign-is-hilariously-on-brand", "publisher": "Creative Bloq (Joe Foley)", "event_date": "2026-11-19", "retrieved_at": R1,
   "claim": "Specsavers x GTA Transport; 'rises above most of the GTA VI trendjacking'."},
 "inc": {"url": "https://www.inc.com/annabel-burba/kfc-fake-funeral-gta-vi-release-marketing-stunt/91438945", "publisher": "Inc. (Annabel Burba)", "event_date": "2026-11-18", "retrieved_at": "2026-12-02 morning",
   "claim": "KFC Australia fake funeral for 'Ann Alibi', 19 Nov, 11 a.m.; proof of attendance via Instagram channel 'Kentucky Fried Yapping'; free nationwide delivery; 'Any resemblance to a certain launch date is purely coincidental and deeply respectful.'"},
 "mw": {"url": "https://www.mediaweek.com.au/kfc-stages-funeral-gta-vi-fans-alibi", "publisher": "Mediaweek", "event_date": "2026-11-16", "retrieved_at": R1,
   "claim": "Funeral at KFC Robina, Gold Coast, livestreamed; 'no official partnership with Rockstar Games or Grand Theft Auto VI'."},
 "ent": {"url": "https://www.entrepreneur.com/business-news/14-billion-tech-company-is-giving-a-game-day-to-all-of-its-7000-employees", "publisher": "Entrepreneur", "event_date": "2026-11-11", "retrieved_at": "2026-12-02 morning",
   "claim": "Logitech 'Logi Game Day': each of 7,000 employees, interns included, gets one paid day to game; Hanneke Faber: 'It's time to retire the stereotype that gaming is a waste of time.'"},
 "fortune": {"url": "https://fortune.com/2026/11/10/logitech-gaming-day-off-ahead-of-grand-theft-auto-six-release-ceo-hanneke-faber-boost-productivity/", "publisher": "Fortune (Preston Fore)", "event_date": "2026-11-10", "retrieved_at": R1,
   "claim": "Logitech gives 7,000 employees a day off to game; CEO plans to play on launch day."},
}

def obj(key, src, x, y, w, credit=AI_FULL, **kw):
    o = {"key": key, "src": src, "x": x, "y": y, "w": w, "credit": credit}
    o.update(kw); return o

N = f"assets/objects/{D}/"
CTRL, TRUCK, GLASS, LILY, CAL, DOOR = (N + x + ".png" for x in ["controller", "truck", "glasses", "lily", "calendar", "door"])
LOCK = "assets/objects/2026-11-28/padlock.png"
MASK = "assets/objects/2026-11-08/mask.png"
KEY = "assets/objects/2026-10-24/key.png"
MAG = "assets/objects/2026-10-22/magnifier.png"
OLD = {LOCK: AI_FULL, MASK: AI_FULL, KEY: AI, MAG: AI}
def cr(p): return OLD.get(p, AI_FULL)

PLAN = [
 ("S1", "graphite", "fact", ["tt", "boom"], {
    "objects": [obj("ctrl", CTRL, 540, 1300, 620, anim="rise"),
                obj("lock", LOCK, 700, 1180, 230, cr(LOCK), anim="drop", delay=0.7, rot=8, z=2)],
    "spot_y": 1280, "shake": [0.95, 8]},
  "دسته‌ی بازی = بزرگ‌ترین عرضه‌ی سرگرمی؛ قفلی که رویش می‌افتد = در به روی برندها بسته است"),
 ("S2", "paper", "fact", ["tt", "abc"], {
    "fx": [{"type": "counter", "x": 540, "y": 1210, "size": 190, "acc": True, "t": 0.4, "dur": 1.4,
            "from": 0, "to": 3.79, "dec": 2, "prefix": "$", "label": "LBL2", "label_size": 52}]},
  "شمارنده‌ای که تا ۳٫۷۹ میلیارد دلار بالا می‌رود = مقیاس رکورد روز اول؛ تنها عدد ریل"),
 ("S3", "graphite", "fact", ["boom"], {
    "objects": [obj("lock", LOCK, 540, 1300, 420, cr(LOCK), anim="zoom", vibrate=2)],
    "spot_y": 1300},
  "همان قفل نزدیک می‌آید = بازی برند واقعی را راه نمی‌دهد؛ همه‌ی برندهای داخلش ساختگی‌اند"),
 ("S4", "paper", "fact", ["cbq_tj"], {
    "fx": [{"type": "words", "mode": "pop", "words": "WORDS4", "box": [110, 1010, 970, 1520], "size": 56, "seed": 11}]},
  "کلمه‌های تکراری پست‌های ترند (نئون، نخل، غروب) شلوغ و هم‌شکل می‌جوشند = همه یک لباس قرضی پوشیدند"),
 ("S5", "graphite", "interpretation", ["dr_ss", "inc", "ent"], {
    "objects": [obj("door", DOOR, 540, 1290, 380, anim="rise", push=0.05)],
    "spot_y": 1290, "flash": True, "wipe": "iris", "shake": [0.05, 8]},
  "چرخش ریل: دری نیمه‌باز با نوری از لایش = برنده‌ها از درِ خودشان وارد شدند"),
 ("S6", "paper", "fact", ["dr_ss", "cbq_ss"], {
    "objects": [obj("truck", TRUCK, 540, 1330, 800, anim="slide_r")]},
  "کامیون باری = GTA Transport، شرکت باربری؛ «GTA»ی اشتباهی که اسپکسیورز با آن قرارداد بست"),
 ("S7", "graphite", "fact", ["dr_ss"], {
    "objects": [obj("truck", TRUCK, 540, 1400, 640, anim="fade"),
                obj("glasses", GLASS, 560, 1220, 520, anim="drop", delay=0.5, rot=-4, z=2)],
    "spot_y": 1300},
  "عینک روی کامیون = معاینه‌ی چشم رایگان برای راننده‌ها؛ شوخی همیشگی اسپکسیورز با ابزار خودش"),
 ("S8", "paper", "fact", ["inc", "mw"], {
    "objects": [obj("lily", LILY, 540, 1320, 620, anim="fade", float=3)]},
  "سوسن سفید روی کارت تسلیت = مراسم ختمِ ساختگیِ «اَن الیبای»"),
 ("S9", "graphite", "interpretation", ["inc", "mw"], {
    "fx": [{"type": "words", "mode": "lens", "words": "WORDS9", "keep": "KEEP9", "keep_at": [560, 1290],
            "box": [110, 1000, 970, 1500], "size": 54, "seed": 3, "r": 150, "lens": MAG, "lens_w": 520, "hit_t": 2.3,
            "path": [[0, 300, 1060], [1.2, 780, 1150], [2.2, 560, 1290]]}]},
  "ذره‌بین از میان کلمه‌های مراسم رد می‌شود و روی «بهانه» می‌ایستد = کی‌اف‌سی بهانه را فروخت، نه بازی را"),
 ("S10", "paper", "fact", ["ent", "fortune"], {
    "objects": [obj("cal", CAL, 540, 1310, 560, anim="rise")]},
  "تقویم با یک روزِ دورگرفته = روز مرخصیِ بازی لاجیتک"),
 ("S11", "graphite", "interpretation", ["ent"], {
    "objects": [obj("ctrl", CTRL, 540, 1300, 640, anim="zoom", float=4)],
    "spot_y": 1300},
  "بازگشت دسته‌ی بازی صحنه‌ی اول = محصول خود لاجیتک؛ مرخصی همان تبلیغ بود"),
 ("S12", "paper", "interpretation", ["cbq_tj"], {
    "objects": [obj("mask", MASK, 540, 1310, 600, cr(MASK), anim="drop", rot=-5)]},
  "نقاب = ترند را مثل لباس مبدل پوشیدن به‌جای حرف زدن با صدای خود"),
 ("S13", "graphite", "interpretation", [], {
    "objects": [obj("key", KEY, 540, 1300, 640, cr(KEY), anim="slide_l", rot=-8)],
    "spot_y": 1300},
  "کلید = حرفی که فقط از خود برند برمی‌آید، کلید ورود به لحظه"),
 ("S14", "paper", "interpretation", [], {
    "objects": [obj("door", DOOR, 330, 1310, 330, anim="fade"),
                obj("glasses", GLASS, 680, 1380, 400, anim="rise", delay=0.4, rot=-4, z=2)]},
  "بستن دایره: درِ خودت و عینکِ خودت = از دید برند خودت به ترند نگاه کن"),
]

COPY = {
 "fa": {
  "LBL2": "میلیارد دلار، روز اول",
  "WORDS4": ["نئون صورتی", "نخل", "پالت بازی", "غروب", "فونت بازی", "ماشین اسپرت"],
  "WORDS9": ["ختم", "مرخصی", "ساعت ۱۱", "تحویل رایگان", "بهانه", "تسلیت", "لایو"],
  "KEEP9": ["بهانه"],
  "lines": {
   "S1": [("بزرگ‌ترین عرضه‌ی تاریخ سرگرمی", "b"), ("درش را به روی *برندها* بست.", "h")],
   "S2": [("جی‌تی‌اِی ۶ روز اول", "b"), ("*رکورد* کل سرگرمی را زد.", "h"), ("برآوردِ خودِ ناشر.", "s")],
   "S3": [("ولی داخل بازی،", "b"), ("همه‌ی برندها *ساختگی‌اند*.", "h")],
   "S4": [("برندها بیشتر ظاهرش را قرض گرفتند:", "b"), ("همان غروبِ *نئونی*.", "h")],
   "S5": [("سه برند اما", "b"), ("از درِ *خودشان* وارد شدند.", "h")],
   "S6": [("اسپکسیورز با «جی‌تی‌اِی» قرارداد بست.", "b"), ("فقط نه با *آن* جی‌تی‌اِی.", "h"), ("یک شرکت باربری در انگلیس.", "s")],
   "S7": [("معاینه‌ی چشم رایگان برای راننده‌ها.", "b"), ("شوخی را با *ابزار خودش* گفت.", "h")],
   "S8": [("کی‌اف‌سی استرالیا روز عرضه ختم گرفت", "b"), ("برای *اَن الیبای*.", "h"), ("ساعت ۱۱ صبح؛ وسط ساعت کاری.", "s")],
   "S9": [("الیبای یعنی عذرِ موجه.", "b"), ("بازی را نفروخت؛ *بهانه* را فروخت.", "h")],
   "S10": [("لاجیتک به همه‌ی کارمندانش", "b"), ("یک روز مرخصیِ *بازی* داد.", "h")],
   "S11": [("شرکتی که دسته‌ی بازی می‌فروشد،", "b"), ("خودِ مرخصی *تبلیغش* بود.", "h")],
   "S12": [("به نظر من بیشترِ برندها", "b"), ("ترند را مثل *لباس مبدل* پوشیدند.", "h")],
   "S13": [("برنده‌ها حرفی زدند", "b"), ("که فقط از *خودشان* برمی‌آمد.", "h")],
   "S14": [("پیش از پریدن روی ترند بپرس:", "b"), ("چه حرفی فقط از *برند من* برمی‌آید؟", "h"), ("اگر هر لوگویی جا بیفتد، بگذر.", "s")],
  },
  "cta": "برای من بنویسید.",
  "cover": {"bg": "graphite", "kicker": "عرضه‌ی جی‌تی‌اِی ۶", "title": ["راهشان ندادند.", "*خودشان* آمدند."]},
  "topic": "جی‌تی‌اِی ۶ درِ بزرگ‌ترین عرضه‌ی تاریخ سرگرمی را به روی برندها بست؛ اسپکسیورز، کی‌اف‌سی و لاجیتک از درِ خودشان وارد شدند",
 },
 "en": {
  "LBL2": "billion, day one",
  "WORDS4": ["neon pink", "palm trees", "#GTA6", "sunset", "game font", "sports car"],
  "WORDS9": ["funeral", "day off", "11am", "free delivery", "alibi", "condolences", "livestream"],
  "KEEP9": ["alibi"],
  "lines": {
   "S1": [("The biggest entertainment launch ever", "b"), ("kept *brands* out.", "h")],
   "S2": [("GTA VI on day one:", "b"), ("a *record* for any medium.", "h"), ("The publisher's own estimate.", "s")],
   "S3": [("Inside the game,", "b"), ("every brand is *made up*.", "h")],
   "S4": [("So most brands borrowed its look:", "b"), ("the same *neon* sunset.", "h")],
   "S5": [("Three brands", "b"), ("walked in through their *own* door.", "h")],
   "S6": [("Specsavers signed a deal with GTA.", "b"), ("Just not *that* GTA.", "h"), ("A haulage firm in Leicester.", "s")],
   "S7": [("Free eye tests for every driver.", "b"), ("Should've gone to *Specsavers*.", "h")],
   "S8": [("KFC Australia held a launch-day funeral.", "b"), ("RIP *Ann Alibi*.", "h"), ("11am. Working hours.", "s")],
   "S9": [("It didn't sell the game.", "b"), ("It sold the *alibi*.", "h")],
   "S10": [("Logitech gave every employee", "b"), ("a paid *day off* to play.", "h")],
   "S11": [("For a controller maker,", "b"), ("the day off *was* the ad.", "h")],
   "S12": [("My take: most brands", "b"), ("wore the trend like a *costume*.", "h")],
   "S13": [("The winners said what", "b"), ("only *they* could say.", "h")],
   "S14": [("Before riding a trend, ask:", "b"), ("what can only *we* say here?", "h"), ("If any logo would fit, skip it.", "s")],
  },
  "cta": "Write to me.",
  "cover": {"bg": "graphite", "kicker": "The GTA VI launch", "title": ["Locked out.", "Got in *anyway*."]},
  "topic": "GTA VI kept real brands out of the biggest entertainment launch ever; Specsavers, KFC and Logitech walked in through their own door",
 },
}

SOURCES = [
 {"publisher": "Take-Two Interactive (press release, SEC Form 8-K)", "title": "Grand Theft Auto VI day-one sales", "date": "2026-11", "url": EV["tt"]["url"]},
 {"publisher": "ABC News", "title": "Grand Theft Auto VI breaks 1st-day sales record", "date": "2026-11-20", "url": EV["abc"]["url"]},
 {"publisher": "Creative Boom", "title": "Why GTA 6 is the year's biggest campaign for a brand that refuses to sell ad space", "date": "2026-11-18", "url": EV["boom"]["url"]},
 {"publisher": "Creative Bloq", "title": "From Burger King to Shrek, GTA VI trendjacking is going too far", "date": "2026-10-22", "url": EV["cbq_tj"]["url"]},
 {"publisher": "DesignRush", "title": "Specsavers hijacks GTA VI launch by sponsoring a trucking GTA", "date": "2026-11-19", "url": EV["dr_ss"]["url"]},
 {"publisher": "Creative Bloq", "title": "The Specsavers GTA 6 campaign is hilariously on brand", "date": "2026-11-19", "url": EV["cbq_ss"]["url"]},
 {"publisher": "Inc.", "title": "KFC wants to help GTA fans skip work. All you have to do is register for a fake funeral", "date": "2026-11-18", "url": EV["inc"]["url"]},
 {"publisher": "Mediaweek", "title": "KFC stages funeral for GTA VI fans' alibi", "date": "2026-11-16", "url": EV["mw"]["url"]},
 {"publisher": "Entrepreneur", "title": "This $14 billion tech company is giving all of its 7,000 employees a day off to play video games", "date": "2026-11-11", "url": EV["ent"]["url"]},
 {"publisher": "Fortune", "title": "Logitech gives employees a gaming day off ahead of GTA VI", "date": "2026-11-10", "url": EV["fortune"]["url"]},
]

def fill(v, c):
    v = json.loads(json.dumps(v))
    for f in v.get("fx", []):
        for k in ("words", "keep", "label"):
            if isinstance(f.get(k), str) and f[k] in c: f[k] = c[f[k]]
    return v

def build(lang, n, caption, tags):
    c = COPY[lang]
    scenes = []
    for sid, bg, ct, ev, vis, why in PLAN:
        s = {"id": sid, "bg": bg, "claim_type": ct}
        if ev: s["evidence"] = [EV[k] for k in ev]
        s["motion_rationale"] = why
        s["lines"] = [{"text": t, "kind": k, "dim": False} for t, k in c["lines"][sid]]
        s.update(fill(vis, c))
        scenes.append(s)
    scenes.append({"id": "S15", "bg": "primary", "claim_type": "interpretation", "motion_rationale": "کارت پایانی",
                   "lines": [{"text": c["cta"], "kind": "b", "dim": False}], "logo": True, "txt_top": 1080})
    cover = dict(c["cover"]); cover["objects"] = [
        {"src": TRUCK, "x": 540, "y": 1420, "w": 760, "rot": 0},
        {"src": GLASS, "x": 560, "y": 1230, "w": 520, "rot": -4}]
    reel = {"reel_id": f"{D}_{lang.upper()}", "date": D, "lang": lang, "style": "editorial", "motion": "v2",
            "topic": c["topic"], "pillar": "trendjacking_cultural_moments", "format": {"w": 1080, "h": 1920, "fps": 30},
            "audio": {"mode": "generative", "mood": "dark", "drop_scene": "S5"},
            "cover": cover, "scenes": scenes, "caption": caption, "hashtags": tags, "sources": SOURCES,
            "cta": c["cta"], "status": "DRAFT"}
    (HERE / f"reel_0{n}.json").write_text(json.dumps(reel, ensure_ascii=False, indent=1))

CAP_FA = """بزرگ‌ترین عرضه‌ی تاریخ سرگرمی درش را به روی برندها بست. سه برند از درِ خودشان وارد شدند.

جی‌تی‌اِی ۶ طبق برآورد خودِ تیک‌تو (ناشر بازی) روز اول ۳٫۷۹ میلیارد دلار فروخت؛ رکورد سرگرمی در هر رسانه‌ای. ولی راک‌استار تبلیغ داخل بازی نمی‌فروشد و همه‌ی برندهای دنیای بازی ساختگی‌اند. خیلی از برندها فقط ظاهر بازی را قرض گرفتند: همان نئون، همان نخل، همان غروب.

اسپکسیورز با «GTA» قرارداد بست؛ با GTA Transport، یک شرکت باربری در لستر انگلیس، و به همه‌ی راننده‌هایش معاینه‌ی چشم رایگان داد. شوخی با شعار قدیمی خودش: «باید می‌رفتی اسپکسیورز.» کی‌اف‌سی استرالیا روز عرضه، ساعت ۱۱ صبح، برای خانمی خیالی به اسم «Ann Alibi» (الیبای یعنی عذر موجه) مراسم ختم گرفت و تحویل رایگان داد. لاجیتک به هر ۷۰۰۰ کارمندش یک روز مرخصیِ با حقوق برای بازی داد؛ مدیرعاملش گفت وقتش است این کلیشه را کنار بگذاریم که بازی اتلاف وقت است.

به نظر من فرقشان این بود: هیچ‌کدام بلیت نخریدند. هر کدام حرفی زد که فقط از خودش برمی‌آمد.

حدودش: عدد فروش برآورد خود شرکت است (تا پایان ۱۹ نوامبر). کی‌اف‌سی و اسپکسیورز هیچ همکاری رسمی‌ای با راک‌استار نداشتند. از نتیجه‌ی فروش این کمپین‌ها عددی منتشر نشده؛ «برنده» یعنی بازتاب و تحسین در رسانه‌های تخصصی، نه فروش. منابع: Take-Two، ABC News، Creative Boom، Creative Bloq، DesignRush، Inc.، Mediaweek، Entrepreneur، Fortune. اشیای ریل با هوش مصنوعی ساخته شده‌اند.

اگر فردا بزرگ‌ترین ترند سال از کنار برندتان رد شود، چه حرفی دارید که فقط از شما برمی‌آید؟ برای من بنویسید.

— بهنود کاویان"""

CAP_EN = """The biggest launch in entertainment history kept brands out. Three walked in through their own door.

GTA VI sold an estimated $3.79 billion on day one, a record for entertainment in any medium, according to its publisher Take-Two. But Rockstar doesn't sell product placement; every brand inside the game is made up. So most brands just borrowed its look: the same neon, the same palms, the same sunset.

Specsavers signed a deal with "GTA": GTA Transport, a haulage firm in Leicester, with free eye tests for every driver. Its brand partnerships lead: "It might not be the GTA partnership I originally had in mind, but a deal's a deal." KFC Australia held a funeral at 11am on launch day for a Ms Ann Alibi, with free delivery. Logitech gave each of its 7,000 employees a paid day to play; its CEO said it's time to retire the stereotype that gaming is a waste of time.

My take: none of them bought a ticket. Each said the one thing only it could say. Specsavers told its oldest joke. KFC sold the excuse. Logitech, which sells controllers, made the day off the ad.

Limits: the sales figure is Take-Two's own estimate through 19 November. KFC and Specsavers had no official tie-up with Rockstar. None of these brands has published sales results from the stunts; "won" here means coverage and praise in the trade press, not revenue. Sources: Take-Two, ABC News, Creative Boom, Creative Bloq, DesignRush, Inc., Mediaweek, Entrepreneur, Fortune. Objects in the reel are AI-generated.

If the year's biggest moment walked past your brand tomorrow, what could only you say about it? Write to me.

— Behnood Kavian"""

if __name__ == "__main__":
    build("fa", 1, CAP_FA, ["#برندینگ", "#بازاریابی", "#gta6", "#trendjacking"])
    build("en", 2, CAP_EN, ["#branding", "#marketing", "#gta6", "#trendjacking"])
    print("ok")
