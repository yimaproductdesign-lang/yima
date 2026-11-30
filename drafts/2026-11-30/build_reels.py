"""Builds drafts/2026-11-30/reel_01.json (fa) and reel_02.json (en) from one shared visual plan."""
import json, pathlib

D = "2026-11-30"
HERE = pathlib.Path(__file__).parent
AI = "AI-generated object (Figma, gemini-3.1-flash-lite-image)"
AI_FULL = "AI-generated object (Figma, gemini-3.1-flash-image)"
R = "2026-11-29T20:50-21:40+04:00 (stage 1); key figures re-checked 2026-11-30"

EV = {
 "tc": {"url": "https://techcrunch.com/2025/12/04/spotify-says-wrapped-2025-is-its-biggest-yet-with-200m-users-in-its-first-day", "publisher": "TechCrunch", "event_date": "2025-12-04", "retrieved_at": R,
        "claim": "Over 200M engaged users (viewed at least one story) in the first 24 hours; shared more than 500M times, 41% more than last year; shares include native in-app shares, screenshots and downloads. Figures from Spotify."},
 "mbw": {"url": "https://www.musicbusinessworldwide.com/spotify-wrapped-campaign-hit-200m-engaged-users-in-24-hours-a-19-yoy-increase", "publisher": "Music Business Worldwide", "event_date": "2025-12-08", "retrieved_at": R,
         "claim": "~500M shares; Apple Music Replay since 2019, YouTube Music Recap 2019, Amazon Music Delivered 2024; Wrapped inspired other streamers' recaps."},
 "sp": {"url": "https://newsroom.spotify.com/?p=32167", "publisher": "Spotify Newsroom", "event_date": "2024-12", "retrieved_at": R,
        "claim": "2015 'Year in Music' (5M+ unique users); 2016 renamed Wrapped; 2019 built into the app."},
 "yh": {"url": "https://sg.finance.yahoo.com/news/spotify-says-thanks-2016-weird-104243220.html", "publisher": "Yahoo Finance SG", "event_date": "2016-11-29", "retrieved_at": "2026-11-29 (stage 1)",
        "claim": "2016 'Thanks 2016, it's been weird' data billboards in 14 markets: 'Dear person in the Theater District who listened to the Hamilton soundtrack 5,376 times this year. Can you get us tickets?'"},
 "bt": {"url": "https://www.bandt.com.au/spotify-says-thanks-2016-weird-witty-home-ad-campaign/", "publisher": "B&T", "event_date": "2016-11-30", "retrieved_at": "2026-11-29 (stage 1)",
        "claim": "Same 2016 data-driven billboard campaign across 14 markets."},
 "wiki": {"url": "https://en.wikipedia.org/wiki/Spotify_Wrapped", "publisher": "Wikipedia (secondary)", "event_date": "living page", "retrieved_at": R,
          "claim": "Story format from 2019 made to share on Instagram; commentators called it free advertising; privacy critiques of using listening data."},
}

def obj(key, src, x, y, w, credit=AI, **kw):
    o = {"key": key, "src": src, "x": x, "y": y, "w": w, "credit": credit}
    o.update(kw); return o

PHONE = "assets/objects/2026-10-25/phone.png"
BOX = "assets/objects/2026-10-25/box_half.png"
MEGA = "assets/objects/2026-11-06/megaphone.png"
TICKET = "assets/objects/2026-10-31/ticket.png"
NAME = "assets/objects/2026-10-31/nameplate.png"
STAMP = "assets/objects/2026-10-29/stamp.png"
MAG = "assets/objects/2026-10-22/magnifier.png"
TAG = "assets/objects/2026-10-25/price_tag.png"

# shared visual plan: id -> (bg, claim_type, evidence keys, visual dict, rationale_fa)
PLAN = [
 ("S1", "graphite", "interpretation", [], {
    "objects": [obj("box", BOX, 540, 1360, 600, anim="rise"),
                obj("phone", PHONE, 540, 1190, 440, rot=-14, anim="drop", delay=0.5, z=2)],
    "spot_y": 1280, "shake": [0.9, 8]},
  "گوشی که داخل جعبه‌ی کادو می‌افتد = «رپد»: هدیه‌ای که باز می‌کنید و تبلیغی که خودتان در گوشی‌تان می‌سازید"),
 ("S2", "paper", "fact", ["tc", "mbw"], {
    "fx": [{"type": "counter", "x": 540, "y": 1210, "size": 124, "acc": True, "t": 0.4, "dur": 1.6,
            "bar": [150, 930, 1400], "max": 500000000, "to": 500000000, "comma": True, "label": "2025"}]},
  "شمارنده‌ای که تا ۵۰۰ میلیون بالا می‌رود = مقیاس اشتراک‌گذاری‌ها؛ نوار پر می‌شود"),
 ("S3", "graphite", "interpretation", [], {
    "objects": [obj("mega", MEGA, 540, 1270, 640, credit=AI_FULL, anim="rise", vibrate=3)],
    "spot_y": 1270},
  "بلندگو = پخش پیام؛ این بار بلندگو دست کاربر است، نه برند"),
 ("S4", "paper", "fact", ["sp"], {
    "fx": [{"type": "timeline", "y": 1290, "x0": 230, "x1": 850, "items": "TL", "active": 0, "t": 0.3, "span": 2.0, "size": 58, "note_size": 42}]},
  "خط زمان ۲۰۱۵ ← ۲۰۱۶ ← ۲۰۱۹؛ نقطه‌ی فعال ۲۰۱۵ = شروع کوچک"),
 ("S5", "graphite", "fact", ["yh", "bt"], {
    "objects": [obj("ticket", TICKET, 540, 1300, 600, rot=-8, anim="drop", float=6)],
    "spot_y": 1290},
  "بلیت تئاتر = همان درخواست شوخ بیلبورد ۲۰۱۶ از کسی که همیلتون را هزاران بار گوش داده بود"),
 ("S6", "primary", "fact", ["sp", "wiki"], {
    "objects": [obj("phone", PHONE, 540, 1280, 520, rot=0, anim="zoom")],
    "spot_y": 1280, "flash": True, "wipe": "iris", "shake": [0.05, 8]},
  "لحظه‌ی چرخش (drop): بیلبورد کوچک می‌شود و در صفحه‌ی گوشی جا می‌گیرد"),
 ("S7", "paper", "interpretation", [], {
    "fx": [{"type": "labels", "items": "LABELS"}]},
  "کلمه‌هایی که درباره‌ی خود کاربرند (آهنگ اولم، خواننده‌ی محبوبم…) صفحه را پر می‌کنند = محتوای پست خود آدم است، نه برند"),
 ("S8", "graphite", "interpretation", [], {
    "objects": [obj("name", NAME, 540, 1290, 640, anim="rise", push=0.05)],
    "spot_y": 1290, "wipe": "v"},
  "پلاک اسم = هویت؛ فهرست آهنگ‌ها تبدیل می‌شود به «این منم»"),
 ("S9", "paper", "fact", ["mbw"], {
    "objects": [obj("stamp", STAMP, 540, 1290, 470, anim="drop")],
    "shake": [0.7, 12]},
  "مهر لاستیکی = کپی؛ رقبا قالب را مهر زدند"),
 ("S10", "graphite", "interpretation", [], {
    "fx": [{"type": "frameline", "box": [230, 1060, 850, 1520], "gap": 34, "t": 0.3, "wash_op": 0.35}]},
  "قابی که خودش را می‌کشد ولی داخلش فقط رنگ است = قاب را کپی کردند، آینه را نه"),
 ("S11", "paper", "interpretation", ["wiki"], {
    "objects": [obj("mag", MAG, 540, 1290, 640, rot=-10, anim="slide_r")]},
  "ذره‌بین = نگاه منتقدها به داده‌ای که پشت این بازی است"),
 ("S12", "graphite", "interpretation", [], {
    "objects": [obj("tag", TAG, 540, 1290, 560, rot=8, anim="swing")],
    "spot_y": 1290},
  "برچسب قیمت سفید = اسپاتیفای برای این تبلیغ به پست‌کننده هیچ پولی نمی‌دهد"),
 ("S13", "paper", "interpretation", [], {
    "objects": [obj("mega", MEGA, 300, 1330, 420, credit=AI_FULL, anim="fade", exit=["left", 1.2]),
                obj("phone", PHONE, 620, 1270, 460, rot=-10, anim="rise", delay=0.9, z=2)]},
  "بلندگو بیرون می‌رود و صفحه‌ی سیاه گوشی (آینه‌ای که چهره‌ی شما را برمی‌گرداند) می‌ماند؛ بستن دایره با گوشیِ صحنه‌ی اول"),
]

COPY = {
 "fa": {
  "TL": [{"label": "۲۰۱۵", "note": "یک سایت"}, {"label": "۲۰۱۶", "note": "بیلبورد"}, {"label": "۲۰۱۹", "note": "داخل اپ"}],
  "WORDS": ["آهنگ اولم", "خواننده‌ی محبوبم", "سلیقه‌ی من", "سال من", "حال من"],
  "COUNTER": {"to": 500, "max": 500, "comma": False, "suffix": " میلیون"},
  "lines": {
   "S1": [("بهترین تبلیغ هر سال اسپاتیفای را", "b"), ("*شما* می‌سازید. مجانی.", "h")],
   "S2": [("پارسال آدم‌ها رپد را", "b"), ("*۵۰۰ میلیون* بار به اشتراک گذاشتند.", "h"), ("عدد خود اسپاتیفای؛ اسکرین‌شات هم حساب است.", "s")],
   "S3": [("اسپاتیفای پستش نکرد.", "b"), ("*شما* کردید.", "h")],
   "S4": [("شروعش کوچک بود:", "b"), ("یک وب‌سایت ساده‌ی *مرور سال*.", "h")],
   "S5": [("۲۰۱۶: بیلبوردها با غریبه‌ها حرف زدند.", "b"), ("یکی همیلتون را *۵۳۷۶ بار* گوش داده بود.", "h"), ("بیلبورد از او بلیت خواست.", "s")],
   "S6": [("۲۰۱۹: رفت توی خود اپ.", "b"), ("بیلبورد آمد توی *جیب* شما.", "h")],
   "S7": [("راز همین‌جاست:", "b"), ("آدم‌ها تبلیغ پست نمی‌کنند؛", "h"), ("*خودشان* را پست می‌کنند.", "h")],
   "S8": [("یک فهرست آهنگ می‌شود:", "b"), ("«*این منم*، امسال.»", "h")],
   "S9": [("اپل، یوتیوب و آمازون", "b"), ("نسخه‌ی *خودشان* را ساختند.", "h")],
   "S10": [("به نظر من قاب را کپی کردند،", "b"), ("ولی *آینه* را نه.", "h")],
   "S11": [("منتقدها می‌گویند این تبلیغ مجانی است،", "b"), ("ساخته از *داده‌های* شما.", "h")],
   "S12": [("اسپاتیفای بابتش چقدر می‌دهد؟", "b"), ("*هیچ*.", "h")],
   "S13": [("به مشتری بلندگو ندهید.", "b"), ("*آینه* بدهید.", "h")],
  },
  "cta": "برای من بنویسید.",
  "cover": {"bg": "graphite", "kicker": "راز اسپاتیفای رپد", "title": ["تبلیغش را", "*شما* می‌سازید."]},
  "topic": "اسپاتیفای رپد: بهترین تبلیغ سالانه‌ی اسپاتیفای را خود کاربرها از داده‌ی خودشان می‌سازند و مجانی پست می‌کنند",
 },
 "en": {
  "TL": [{"label": "2015", "note": "a website"}, {"label": "2016", "note": "billboards"}, {"label": "2019", "note": "in the app"}],
  "WORDS": ["my top song", "my top artist", "my taste", "my year", "my mood"],
  "COUNTER": {"to": 500, "max": 500, "comma": False, "suffix": " million"},
  "lines": {
   "S1": [("Spotify's best ad every year", "b"), ("is made by *you*. For free.", "h")],
   "S2": [("Last year, people shared Wrapped", "b"), ("*500 million* times.", "h"), ("Spotify's count, screenshots included.", "s")],
   "S3": [("Spotify didn't post it.", "b"), ("*You* did.", "h")],
   "S4": [("It started small:", "b"), ("a website called *Year in Music*.", "h")],
   "S5": [("2016: billboards talked to strangers.", "b"), ("Someone played Hamilton *5,376 times*.", "h"), ("It asked them for tickets.", "s")],
   "S6": [("2019: it moved into the app.", "b"), ("The billboard went into your *pocket*.", "h")],
   "S7": [("Here's the trick:", "b"), ("people don't post ads.", "h"), ("They post *themselves*.", "h")],
   "S8": [("Your playlist becomes", "b"), ("*this is me*.", "h")],
   "S9": [("Apple, YouTube and Amazon", "b"), ("built their own *versions*.", "h")],
   "S10": [("My take: they copied the frame.", "b"), ("Not the *mirror*.", "h")],
   "S11": [("Critics call it free advertising,", "b"), ("built from *your data*.", "h")],
   "S12": [("What Spotify pays for it:", "b"), ("*nothing*.", "h")],
   "S13": [("Don't hand customers a megaphone.", "b"), ("Hand them a *mirror*.", "h")],
  },
  "cta": "Write to me.",
  "cover": {"bg": "graphite", "kicker": "The Spotify Wrapped trick", "title": ["You make", "*their* ad."]},
  "topic": "Spotify Wrapped: Spotify's best yearly ad is made by its users, from their own data, and posted for free",
 },
}

SOURCES = [
 {"publisher": "TechCrunch", "title": "Spotify says Wrapped 2025 is its biggest yet with 200M users in its first day", "date": "2025-12-04", "url": EV["tc"]["url"]},
 {"publisher": "Music Business Worldwide", "title": "Spotify Wrapped campaign hit 200M engaged users in 24 hours – a 19% YoY increase", "date": "2025-12-08", "url": EV["mbw"]["url"]},
 {"publisher": "Spotify Newsroom", "title": "Spotify Wrapped history (Year in Music 2015, Wrapped 2016, in-app 2019)", "date": "2024-12", "url": EV["sp"]["url"]},
 {"publisher": "Yahoo Finance (via AFP)", "title": "Spotify says 'Thanks 2016, it's been weird'", "date": "2016-11-29", "url": EV["yh"]["url"]},
 {"publisher": "B&T", "title": "Spotify says thanks 2016, it's been weird in witty home-grown ad campaign", "date": "2016-11-30", "url": EV["bt"]["url"]},
 {"publisher": "Wikipedia (secondary)", "title": "Spotify Wrapped", "date": "retrieved 2026-11-30", "url": EV["wiki"]["url"]},
]

def fill(v, c):
    v = json.loads(json.dumps(v))
    for f in v.get("fx", []):
        if f.get("items") == "TL": f["items"] = c["TL"]
        if f.get("words") == "WORDS": f["words"] = c["WORDS"]
        if f.get("items") == "LABELS":
            pos = [(700, 1110, 0.4), (330, 1150, 0.7), (540, 1270, 1.0), (730, 1400, 1.3), (350, 1430, 1.6)]
            f["items"] = [{"text": w, "x": (1080 - x if c is COPY["en"] else x), "y": y, "t": t, "size": 54 if i != 2 else 62, "acc": i == 2} for i, (w, (x, y, t)) in enumerate(zip(c["WORDS"], pos))]
        if f.get("type") == "counter": f.update(c["COUNTER"])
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
    scenes.append({"id": "S14", "bg": "primary", "claim_type": "interpretation", "motion_rationale": "کارت پایانی",
                   "lines": [{"text": c["cta"], "kind": "b", "dim": False}], "logo": True, "txt_top": 1080})
    cover = dict(c["cover"]); cover["objects"] = [
        {"src": BOX, "x": 540, "y": 1400, "w": 600, "rot": 0},
        {"src": PHONE, "x": 540, "y": 1230, "w": 430, "rot": -14}]
    reel = {"reel_id": f"{D}_{lang.upper()}", "date": D, "lang": lang, "style": "editorial", "motion": "v2",
            "topic": c["topic"], "pillar": "brand_ritual_earned_media", "format": {"w": 1080, "h": 1920, "fps": 30},
            "audio": {"mode": "generative", "mood": "dark", "drop_scene": "S6"},
            "cover": cover, "scenes": scenes, "caption": caption, "hashtags": tags, "sources": SOURCES,
            "cta": c["cta"], "status": "DRAFT"}
    (HERE / f"reel_0{n}.json").write_text(json.dumps(reel, ensure_ascii=False, indent=1))

CAP_FA = """بهترین تبلیغ هر سال اسپاتیفای را خود شما می‌سازید، و مجانی پستش می‌کنید.

«رپد» (Wrapped) آخر هر سال به هر کاربر نشان می‌دهد امسال چه گوش داده. پارسال (۲۰۲۵) طبق اعلام خود اسپاتیفای بیش از ۲۰۰ میلیون نفر در ۲۴ ساعت اول بازش کردند و بیش از ۵۰۰ میلیون بار به اشتراک گذاشته شد. این عدد اشتراک‌گذاری داخل اپ، اسکرین‌شات و دانلود را با هم می‌شمارد.

شروعش کوچک بود: ۲۰۱۵ یک وب‌سایت جدا به اسم «Year in Music». سال ۲۰۱۶ اسپاتیفای داده‌ی شنیدن را روی بیلبورد برد؛ یکی‌شان خطاب به کسی بود که موسیقی متن «همیلتون» را ۵۳۷۶ بار گوش داده بود و از او بلیت می‌خواست. از ۲۰۱۹ رپد آمد داخل اپ، با قالب استوری که برای اینستاگرام ساخته شده بود.

به نظر من رازش این است: آدم‌ها تبلیغ پست نمی‌کنند؛ خودشان را پست می‌کنند. اپل موزیک، یوتیوب موزیک و آمازون موزیک نسخه‌ی خودشان را ساختند. قاب را می‌شود کپی کرد؛ آینه را سخت‌تر.

حدودش: همه‌ی عددها را خود اسپاتیفای اعلام کرده و مستقل سنجیده نشده‌اند. منتقدها هم سال‌هاست رپد را تبلیغ مجانی می‌دانند که روی داده‌ی شخصی کاربر ساخته شده؛ این نقد جدی است. تاریخ رپد ۲۰۲۶ هنوز اعلام نشده. منابع: TechCrunch، Music Business Worldwide، نیوزروم اسپاتیفای، Yahoo Finance/AFP و B&T. اشیای ریل با هوش مصنوعی ساخته شده‌اند.

چه چیزی درباره‌ی خود مشتری‌هایتان می‌توانید نشانشان بدهید که دلشان بخواهد پستش کنند؟ برای من بنویسید.

— بهنود کاویان"""

CAP_EN = """Spotify's best ad every year is made by you. And you post it for free.

Wrapped shows every user what they listened to that year. Last year (2025), Spotify says more than 200 million people opened it in the first 24 hours, and it was shared more than 500 million times. That count includes in-app shares, screenshots and downloads.

It started small: in 2015, a separate website called Year in Music. In 2016 Spotify put listening data on billboards; one spoke to someone who had played the Hamilton soundtrack 5,376 times and asked them for tickets. In 2019 Wrapped moved into the app, in a story format built for Instagram.

My take: people don't post ads. They post themselves. Apple Music, YouTube Music and Amazon Music built their own versions. You can copy the frame. The mirror is harder.

Limits: every number here comes from Spotify and has not been independently measured. Critics have long called Wrapped free advertising built on personal data, and that critique is fair. Spotify has not announced a date for Wrapped 2026. Sources: TechCrunch, Music Business Worldwide, Spotify Newsroom, Yahoo Finance/AFP, B&T. Objects in the reel are AI-generated.

What could you show your customers about themselves that they would want to post? Write to me.

— Behnood Kavian"""

if __name__ == "__main__":
    build("fa", 1, CAP_FA, ["#برندینگ", "#بازاریابی", "#spotifywrapped", "#brandstrategy"])
    build("en", 2, CAP_EN, ["#branding", "#marketing", "#spotifywrapped", "#brandstrategy"])
    print("ok")
