"""Second pair for 2026-12-02 (owner request): logo = city gate, brand = city.
Builds drafts/2026-12-02/reel_03.json (fa, id 2026-12-02_FA2) and reel_04.json (en, id 2026-12-02_EN2)."""
import json, pathlib

D = "2026-12-02"
HERE = pathlib.Path(__file__).parent
AI = "AI-generated object (Figma, gemini-3.1-flash-lite-image)"
AI_FULL = "AI-generated object (Figma, gemini-3.1-flash-image)"

EV = {
 "nike": {"url": "https://about.nike.com/en/stories/nike-swoosh-logo-history", "publisher": "Nike (official site)", "event_date": "2025-10-02", "retrieved_at": "2026-12-02 morning",
   "claim": "Carolyn Davidson, a Portland State design student, designed the Swoosh in 1971 and invoiced Phil Knight $35. Knight: 'Well, I don't love it, but it will grow on me.'"},
}

def obj(key, src, x, y, w, credit=AI_FULL, **kw):
    o = {"key": key, "src": src, "x": x, "y": y, "w": w, "credit": credit}
    o.update(kw); return o

N = f"assets/objects/{D}/"
GATE, CITY = N + "gate.png", N + "city.png"
SHOE = "assets/objects/2026-10-26/worn_shoe.png"
SIGN = "assets/objects/2026-10-22/signpost.png"
HOUSE = "assets/objects/2026-10-29/mini_house.png"
OLD = {SIGN: AI}
def cr(p): return OLD.get(p, AI_FULL)

PLAN = [
 ("S1", "graphite", "interpretation", [], {
    "objects": [obj("gate", GATE, 540, 1290, 520, anim="rise")], "spot_y": 1280},
  "دروازه‌ی سنگیِ تنها = لوگو؛ چیزی که همه سفارشش را می‌دهند"),
 ("S2", "paper", "interpretation", [], {
    "objects": [obj("gate", GATE, 540, 1330, 380, anim="fade", float=3)]},
  "همان دروازه کوچک‌تر و تنها روی کاغذ خالی = دروازه وسط بیابان؛ پشتش هیچ نیست"),
 ("S3", "graphite", "interpretation", [], {
    "fx": [{"type": "words", "mode": "fade", "words": "WORDS3", "keep": "KEEP3", "keep_at": [540, 1270], "box": [130, 1020, 950, 1500], "size": 52}]},
  "رنگ و فونت و آیکون محو می‌شوند و فقط «لوگو» تنها می‌ماند = نشانه‌ای بی‌معنا وقتی چیزی پشتش نیست"),
 ("S4", "paper", "interpretation", [], {
    "objects": [obj("city", CITY, 540, 1320, 720, anim="rise")]},
  "شهر کوچک شلوغ = آن‌چه آدم‌ها واقعاً برایش می‌آیند"),
 ("S5", "graphite", "interpretation", [], {
    "objects": [obj("city", CITY, 540, 1300, 820, anim="zoom", push=0.06)],
    "spot_y": 1290, "flash": True, "wipe": "iris"},
  "چرخش: دوربین به داخل شهر می‌رود = شهرِ برند همان تجربه‌ی درون آن است"),
 ("S6", "paper", "interpretation", [], {
    "objects": [obj("city", CITY, 540, 1380, 560, anim="fade")],
    "fx": [{"type": "words", "mode": "absorb", "words": "WORDS6", "target": [540, 1330], "box": [120, 960, 960, 1220], "size": 48}]},
  "کلمه‌های هویت (حرف، لحن، قول، حس) به داخل شهر جذب می‌شوند = شهر از همین‌ها ساخته می‌شود"),
 ("S7", "graphite", "fact", ["nike"], {
    "objects": [obj("shoe", SHOE, 540, 1300, 600, cr(SHOE), anim="slide_r")], "spot_y": 1300},
  "کفش ورزشیِ کهنه = نایکی پیش از آن‌که تیکش معنا داشته باشد"),
 ("S8", "paper", "interpretation", ["nike"], {
    "objects": [obj("shoe", SHOE, 540, 1320, 640, cr(SHOE), anim="fade", float=3)]},
  "همان کفش، این بار آرام و پررنگ = سال‌ها کار به آن تیک ۳۵ دلاری معنا داد"),
 ("S9", "graphite", "interpretation", [], {
    "objects": [obj("sign", SIGN, 540, 1300, 560, cr(SIGN), anim="drop")], "spot_y": 1300},
  "تابلوی تنها = لوگویی که روی زمین خالی نصب شده"),
 ("S10", "paper", "interpretation", [], {
    "fx": [{"type": "timeline", "y": 1290, "x0": 260, "x1": 820, "items": "TL", "active": 0, "t": 0.3, "span": 1.6, "size": 64, "note_size": 48}]},
  "خط زمانِ دومرحله‌ای: ۱ شهر، ۲ دروازه؛ نقطه‌ی فعال روی «شهر» = ترتیب درست"),
 ("S11", "graphite", "interpretation", [], {
    "objects": [obj("house", HOUSE, 540, 1300, 180, cr(HOUSE), anim="rise")], "spot_y": 1320},
  "اولین خانه = اولین آجر شهر؛ پرسیدن «داخلش چه پیدا می‌کنند» پیش از لوگو"),
 ("S12", "paper", "interpretation", [], {
    "objects": [obj("city", CITY, 540, 1350, 760, anim="fade", z=1),
                obj("gate", GATE, 540, 1310, 470, anim="rise", delay=0.6, z=2)]},
  "بستن دایره: همان دروازه‌ی صحنه‌ی اول، این بار جلوی شهر؛ از دهانه‌اش شهر دیده می‌شود"),
]

COPY = {
 "fa": {
  "WORDS3": ["رنگ", "فونت", "آیکون", "کارت ویزیت", "سربرگ", "لوگو"], "KEEP3": ["لوگو"],
  "WORDS6": ["حرفت", "لحنت", "قولت", "رفتارت", "حسی که می‌دهی"],
  "TL": [{"label": "۱", "note": "شهر"}, {"label": "۲", "note": "دروازه"}],
  "lines": {
   "S1": [("همه لوگو می‌خواهند.", "b"), ("ولی لوگو فقط *دروازه* است.", "h")],
   "S2": [("یک دروازه‌ی زیبا، وسط بیابان.", "b"), ("از آن رد می‌شوی و… *هیچ*.", "h")],
   "S3": [("دروازه‌ی بی‌شهر", "b"), ("*معنایی* ندارد.", "h"), ("هر قدر هم زیبا باشد.", "s")],
   "S4": [("آدم‌ها برای دروازه نمی‌آیند.", "b"), ("برای *شهر* می‌آیند.", "h")],
   "S5": [("شهرِ برند یعنی", "b"), ("آن‌چه آدم *داخلش* پیدا می‌کند.", "h")],
   "S6": [("حرفت، لحنت، قولت،", "b"), ("و حسی که *می‌ماند*.", "h")],
   "S7": [("لوگوی نایکی ۳۵ دلار طراحی شد.", "b"), ("صاحبش اول *دوستش* نداشت.", "h")],
   "S8": [("کفش‌ها، ورزشکارها، سال‌ها کار", "b"), ("به آن تیک *معنا* دادند.", "h")],
   "S9": [("بی‌شهر، لوگو", "b"), ("تابلوی یک *زمین خالی* است.", "h")],
   "S10": [("پس ترتیب درست:", "b"), ("اول *شهر*، بعد دروازه.", "h")],
   "S11": [("پیش از سفارش لوگو بپرس:", "b"), ("مشتری داخل شهرم *چه* پیدا می‌کند؟", "h"), ("جوابش هویت برند توست.", "s")],
   "S12": [("آن‌وقت دروازه", "b"), ("*معنا* پیدا می‌کند.", "h")],
  },
  "cta": "برای من بنویسید.",
  "cover": {"bg": "graphite", "kicker": "لوگو یا برند؟", "title": ["دروازه‌ی بی‌شهر", "*هیچ* است."]},
  "topic": "لوگو دروازه‌ی برند است؛ دروازه بدون شهر معنایی ندارد، پس اول شهرت را بساز",
 },
 "en": {
  "WORDS3": ["colours", "font", "icon", "business card", "letterhead", "logo"], "KEEP3": ["logo"],
  "WORDS6": ["what you say", "how you sound", "your promise", "how you act", "how it feels"],
  "TL": [{"label": "1", "note": "city"}, {"label": "2", "note": "gate"}],
  "lines": {
   "S1": [("Everyone wants a logo.", "b"), ("But a logo is just a *gate*.", "h")],
   "S2": [("A beautiful gate in the middle of nowhere.", "b"), ("You walk through. *Nothing*.", "h")],
   "S3": [("A gate without a city", "b"), ("*means* nothing.", "h"), ("However pretty it is.", "s")],
   "S4": [("People don't travel for the gate.", "b"), ("They come for the *city*.", "h")],
   "S5": [("Your brand's city is", "b"), ("what people *find* inside.", "h")],
   "S6": [("What you say. How you sound.", "b"), ("The promise you *keep*.", "h")],
   "S7": [("Nike's logo cost $35 in 1971.", "b"), ("Its founder didn't *love* it.", "h")],
   "S8": [("Shoes, athletes, years of work", "b"), ("filled that tick with *meaning*.", "h")],
   "S9": [("Without a city, a logo", "b"), ("is a sign on an *empty lot*.", "h")],
   "S10": [("So the order is:", "b"), ("*city* first. Gate second.", "h")],
   "S11": [("Before you order a logo, ask:", "b"), ("what will people *find* inside?", "h"), ("That answer is your brand identity.", "s")],
   "S12": [("Then the gate", "b"), ("*means* something.", "h")],
  },
  "cta": "Write to me.",
  "cover": {"bg": "graphite", "kicker": "Logo or brand?", "title": ["A gate", "to *nowhere*."]},
  "topic": "A logo is the gate to your brand; a gate without a city means nothing, so build the city first",
 },
}

SOURCES = [{"publisher": "Nike", "title": "The Nike Swoosh Logo: From Humble Beginnings to Global Icon", "date": "2025-10-02", "url": EV["nike"]["url"]}]

def fill(v, c):
    v = json.loads(json.dumps(v))
    for f in v.get("fx", []):
        for k in ("words", "keep", "items"):
            if isinstance(f.get(k), str) and f[k] in c: f[k] = c[f[k]]
    return v

def build(lang, n, caption, tags):
    c = COPY[lang]; scenes = []
    for sid, bg, ct, ev, vis, why in PLAN:
        s = {"id": sid, "bg": bg, "claim_type": ct}
        if ev: s["evidence"] = [EV[k] for k in ev]
        s["motion_rationale"] = why
        s["lines"] = [{"text": t, "kind": k, "dim": False} for t, k in c["lines"][sid]]
        s.update(fill(vis, c)); scenes.append(s)
    scenes.append({"id": "S13", "bg": "primary", "claim_type": "interpretation", "motion_rationale": "کارت پایانی",
                   "lines": [{"text": c["cta"], "kind": "b", "dim": False}], "logo": True, "txt_top": 1080})
    cover = dict(c["cover"]); cover["objects"] = [{"src": GATE, "x": 540, "y": 1300, "w": 560, "rot": 0}]
    reel = {"reel_id": f"{D}_{lang.upper()}2", "date": D, "lang": lang, "style": "editorial", "motion": "v2",
            "topic": c["topic"], "pillar": "brand_identity_basics", "format": {"w": 1080, "h": 1920, "fps": 30},
            "audio": {"mode": "generative", "mood": "reflective", "drop_scene": "S5"},
            "cover": cover, "scenes": scenes, "caption": caption, "hashtags": tags, "sources": SOURCES,
            "cta": c["cta"], "status": "DRAFT"}
    (HERE / f"reel_0{n}.json").write_text(json.dumps(reel, ensure_ascii=False, indent=1))

CAP_FA = """همه لوگو می‌خواهند. ولی لوگو فقط دروازه است؛ و دروازه‌ی بی‌شهر معنایی ندارد.

یک دروازه‌ی سنگی زیبا را وسط بیابان تصور کنید. از آن رد می‌شوید و پشتش هیچ چیز نیست. هیچ‌کس برای دیدن دروازه سفر نمی‌کند؛ آدم‌ها برای شهر می‌آیند.

شهرِ برند همان چیزی است که مشتری داخلش پیدا می‌کند: حرفی که می‌زنید، لحنتان، قولی که نگه می‌دارید، رفتارتان، و حسی که بعد از خرید می‌ماند. اسم این شهر «هویت برند» است. لوگو تابلوی سرِ دروازه‌ی همین شهر است.

لوگوی نایکی در ۱۹۷۱ با ۳۵ دلار طراحی شد و فیل نایت، بنیان‌گذارش، اول گفت: «دوستش ندارم، ولی کم‌کم به دلم می‌نشیند.» آن تیک خودش معنایی نداشت؛ کفش‌ها، ورزشکارها و سال‌ها کار پشتش معنایش را ساختند.

پس ترتیب درست این است: اول شهر، بعد دروازه.

منبع ماجرای نایکی: سایت رسمی نایکی. استعاره‌ی دروازه و شهر برداشت من است، نه قانون. اشیای ریل با هوش مصنوعی ساخته شده‌اند.

اگر همین حالا مشتری از دروازه‌ی برندتان رد شود، داخل شهرتان چه پیدا می‌کند؟ برای من بنویسید.

— بهنود کاویان"""

CAP_EN = """Everyone wants a logo. But a logo is just a gate, and a gate without a city means nothing.

Picture a beautiful stone gate in the middle of nowhere. You walk through it, and there's nothing on the other side. Nobody travels to see a gate. People come for the city.

Your brand's city is what people find inside: what you say, how you sound, the promises you keep, how you act, and how it feels after they buy. That city is your brand identity. The logo is the sign over its gate.

Nike's Swoosh was designed in 1971 for $35. Phil Knight's first reaction: "Well, I don't love it, but it will grow on me." The tick meant nothing on its own. Shoes, athletes and years of work behind it gave it meaning.

So the order is: city first, gate second.

Source for the Nike story: Nike's official site. The gate-and-city picture is my take, not a law. Objects in the reel are AI-generated.

If a customer walked through your gate today, what would they find inside? Write to me.

— Behnood Kavian"""

if __name__ == "__main__":
    build("fa", 3, CAP_FA, ["#برندینگ", "#هویت_برند", "#brandidentity", "#logodesign"])
    build("en", 4, CAP_EN, ["#branding", "#marketing", "#brandidentity", "#logodesign"])
    print("ok")
