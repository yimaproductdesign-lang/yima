"""Builds drafts/2026-12-01/reel_01.json (fa) and reel_02.json (en) from one shared visual plan."""
import json, pathlib

D = "2026-12-01"
HERE = pathlib.Path(__file__).parent
AI = "AI-generated object (Figma, gemini-3.1-flash-lite-image)"
AI_FULL = "AI-generated object (Figma, gemini-3.1-flash-image)"
R = "2026-11-30T20:55-21:40+04:00 (stage 1); re-checked 2026-12-01 morning"

EV = {
 "drum_coke": {"url": "https://www.thedrum.com/opinion/coca-cola-wouldn-t-make-a-third-ai-christmas-ad-if-online-backlash-mattered-enough", "publisher": "The Drum (opinion, Andrew Tindall, System1)", "event_date": "2026-11-09", "retrieved_at": R,
   "claim": "AI Holidays Are Coming trucks back for a third year (UK). Author tested the new 2026 AI ad with 300 people: 5.7 Stars; 2024 and 2025 AI versions scored 5.9."},
 "md": {"url": "https://www.marketingdive.com/news/coca-cola-pivots-from-divisive-ai-generated-ads-for-holiday-campaign/875215/", "publisher": "Marketing Dive", "event_date": "2026-11-19", "retrieved_at": R,
   "claim": "'Enjoy Joy' spots (WPP Open X, led by Ogilvy) highlight real people and pivot away from generative AI after two divisive AI years; Coca-Cola's quoted statements give no reason for the change."},
 "dr": {"url": "https://news.designrush.com/coca-cola-ogilvy-wpp-enjoy-joy-holiday-ads", "publisher": "DesignRush", "event_date": "2026-11-20", "retrieved_at": "2026-11-30 (stage 1; page blocked on re-check 2026-12-01)",
   "claim": "US 2026 holiday work 'Enjoy Joy' is live-action; AI trucks back for a third Christmas in markets like the UK."},
 "tr": {"url": "https://www.techradar.com/ai-platforms-assistants/coca-cola-faces-backlash-again-for-missing-the-spirit-of-the-holidays-with-another-ai-slop-ad", "publisher": "TechRadar", "event_date": "2025-11-04", "retrieved_at": R,
   "claim": "Backlash again (2025, after 2024); reviewer called the 2025 AI ad 'still soulless'."},
 "cb": {"url": "https://www.creativebloq.com/news/the-john-lewis-christmas-advert-is-getting-a-mauling", "publisher": "Creative Bloq", "event_date": "2026-11-05", "retrieved_at": R,
   "claim": "Gloria and Pickles mauled online; Piers Morgan: 'possibly the worst advert I've ever seen for anything'; System1 5.6 stars, strongest John Lewis festive campaign since Excitable Edgar (2019)."},
 "drum_jl": {"url": "https://www.thedrum.com/opinion/andrew-tindall-they-may-be-loud-but-only-6-hated-the-john-lewis-christmas-ad-it-will-work", "publisher": "The Drum (opinion, Andrew Tindall, System1)", "event_date": "2026-11-04", "retrieved_at": R,
   "claim": "Hundreds of people, nationally representative sample: 69% positive, 10% negative, 6% contempt; best John Lewis Christmas ad since Excitable Edgar in 2019."},
}

def obj(key, src, x, y, w, credit=AI, **kw):
    o = {"key": key, "src": src, "x": x, "y": y, "w": w, "credit": credit}
    o.update(kw); return o

HAT = "assets/objects/2026-11-14/santa_hat.png"
MEGA = "assets/objects/2026-11-06/megaphone.png"
STARS = "assets/objects/2026-11-12/stars_row.png"
SIGN = "assets/objects/2026-10-22/signpost.png"
STAMP = "assets/objects/2026-10-29/stamp.png"
TROPHY = "assets/objects/2026-10-24/trophy.png"
EAR = "assets/objects/2026-11-06/ear_trumpet.png"
SCALE = "assets/objects/2026-10-22/scale.png"
MAG = "assets/objects/2026-10-22/magnifier.png"

CR = {}
for p in [HAT, MEGA, STARS, EAR]: CR[p] = AI_FULL
def cr(p): return CR.get(p, AI)

PLAN = [
 ("S1", "graphite", "fact", ["tr", "drum_coke"], {
    "objects": [obj("mega", MEGA, 520, 1320, 640, cr(MEGA), anim="rise", vibrate=3),
                obj("hat", HAT, 660, 1160, 270, cr(HAT), rot=14, anim="drop", delay=0.6, z=2)],
    "spot_y": 1280, "shake": [1.0, 8]},
  "بلندگو با کلاه بابانوئل = هوِ کریسمس؛ اعتراض بلندِ آنلاین به تبلیغ کریسمس کوکاکولا"),
 ("S2", "paper", "fact", ["drum_coke", "dr"], {
    "fx": [{"type": "timeline", "y": 1290, "x0": 230, "x1": 850, "items": "TL", "active": 2, "t": 0.3, "span": 2.0, "size": 58, "note_size": 42}]},
  "خط زمان ۲۰۲۴ ← ۲۰۲۵ ← ۲۰۲۶؛ نقطه‌ی فعال ۲۰۲۶ = بار سوم، با وجود دو بار هو"),
 ("S3", "graphite", "fact", ["tr"], {
    "objects": [obj("mega", MEGA, 540, 1300, 680, cr(MEGA), anim="zoom", vibrate=5)],
    "spot_y": 1300},
  "بلندگوی لرزان = صدای بلند منتقدها؛ همان بلندگوی صحنه‌ی اول نزدیک‌تر می‌آید"),
 ("S4", "paper", "fact", ["drum_coke"], {
    "objects": [obj("stars", STARS, 540, 1300, 760, cr(STARS), anim="rise")]},
  "ردیف ستاره‌ها = نمره‌ی آزمون مخاطب (۵٫۷ از ۵٫۹)؛ داده در برابر کامنت"),
 ("S5", "graphite", "fact", ["md", "dr"], {
    "objects": [obj("sign", SIGN, 540, 1290, 620, cr(SIGN), anim="rise", push=0.05)],
    "spot_y": 1290, "flash": True, "wipe": "iris", "shake": [0.05, 8]},
  "چرخش (drop): تابلوی دوراهی = یک برند در یک کریسمس دو راه رفت"),
 ("S6", "paper", "fact", ["md", "dr"], {
    "fx": [{"type": "labels", "items": "LBL6"}]},
  "دو برچسب در دو سوی صفحه = دو جواب کوکاکولا در دو کشور"),
 ("S7", "graphite", "fact", ["cb"], {
    "objects": [obj("stamp", STAMP, 540, 1385, 360, cr(STAMP), anim="drop", rot=-6)],
    "spot_y": 1320, "shake": [0.75, 12]},
  "مهر لاستیکی که فرود می‌آید = حکم یک‌خطیِ «بدترین تبلیغ»"),
 ("S8", "paper", "fact", ["cb", "drum_jl"], {
    "objects": [obj("trophy", TROPHY, 540, 1310, 420, cr(TROPHY), anim="rise", float=5)]},
  "جام = همان تبلیغ در آزمون مخاطب بهترین نتیجه‌ی شش سال اخیر جان لوئیس را گرفت"),
 ("S9", "graphite", "fact", ["drum_jl"], {
    "fx": [{"type": "counter", "x": 540, "y": 1230, "size": 200, "acc": True, "t": 0.4, "dur": 1.3,
            "bar": [150, 930, 1430], "max": 100, "to": 6, "suffix": "%"}]},
  "شمارنده که فقط تا ۶ می‌رسد و نوار تقریباً خالی می‌ماند = اقلیتِ واقعاً ناراضی"),
 ("S10", "paper", "interpretation", ["tr", "cb", "drum_jl"], {
    "fx": [{"type": "words", "mode": "fade", "words": "WORDS", "keep": "KEEP", "keep_at": [540, 1270], "box": [130, 1020, 950, 1500], "size": 50}]},
  "کلمه‌های پرسروصدای کامنت‌ها محو می‌شوند و فقط عدد آرامِ «۶۹٪ مثبت» می‌ماند = بلند در برابر بزرگ"),
 ("S11", "graphite", "interpretation", [], {
    "objects": [obj("ear", EAR, 540, 1300, 640, cr(EAR), anim="slide_l")],
    "spot_y": 1300},
  "شیپور گوش = راضی‌ها ساکت‌اند؛ برای شنیدنشان باید خودت گوش بدهی"),
 ("S12", "paper", "interpretation", [], {
    "objects": [obj("scale", SCALE, 540, 1330, 640, cr(SCALE), anim="rise")],
    "fx": [{"type": "labels", "items": "LBL12"}]},
  "ترازو: «کامنت‌ها» سبک‌اند و بالا می‌روند، «مشتری‌ها» سنگین‌اند و پایین می‌نشینند = سروصدا را وزن کن"),
 ("S13", "graphite", "interpretation", [], {
    "objects": [obj("mag", MAG, 540, 1300, 640, cr(MAG), rot=-10, anim="slide_r")],
    "spot_y": 1300},
  "ذره‌بین = پیش از تغییر مسیر، ببین چه کسی معترض است"),
 ("S14", "paper", "interpretation", [], {
    "objects": [obj("mega", MEGA, 380, 1360, 420, cr(MEGA), anim="fade", exit=["left", 1.4]),
                obj("hat", HAT, 600, 1250, 420, cr(HAT), rot=0, anim="rise", delay=0.4, z=2)]},
  "بستن دایره با صحنه‌ی اول: بلندگو بیرون می‌رود و کلاه کریسمس (فصل، بازار) می‌ماند"),
]

COPY = {
 "fa": {
  "TL": [{"label": "۲۰۲۴", "note": "هو شد"}, {"label": "۲۰۲۵", "note": "هو شد"}, {"label": "۲۰۲۶", "note": "باز پخش شد"}],
  "LBL6": [{"text": "بریتانیا: کامیون هوش مصنوعی", "x": 600, "y": 1200, "t": 9, "size": 54},
           {"text": "آمریکا: آدم واقعی", "x": 640, "y": 1360, "t": 9, "size": 62, "acc": True}],
  "LBL12": [{"text": "کامنت‌ها", "x": 740, "y": 1010, "t": 1.4, "size": 52, "move": "up"},
            {"text": "مشتری‌ها", "x": 340, "y": 1010, "t": 1.4, "size": 56, "acc": True, "move": "down"}],
  "WORDS": ["بی‌روح", "تحریم", "ناشیانه", "بدترین تبلیغ", "زباله‌ی هوش مصنوعی", "۶۹٪ مثبت"],
  "KEEP": ["۶۹٪ مثبت"],
  "SUF": "٪",
  "lines": {
   "S1": [("اینترنت کامیون‌های کریسمسِ هوش‌مصنوعیِ کوکاکولا را", "b"), ("*دو بار* هو کرد.", "h")],
   "S2": [("امسال در بریتانیا،", "b"), ("کوکاکولا *باز* پخششان کرد.", "h")],
   "S3": [("منتقدها نسخه‌ی پارسال را", "b"), ("*بی‌روح* خواندند.", "h")],
   "S4": [("بعد ۳۰۰ نفر نسخه‌ی امسال را دیدند:", "b"), ("*۵٫۷* ستاره از ۵٫۹.", "h"), ("در یک آزمون مخاطب.", "s")],
   "S5": [("همان وقت در آمریکا،", "b"), ("سراغ *آدم‌های واقعی* رفت.", "h")],
   "S6": [("یک برند، یک کریسمس،", "b"), ("*دو* جواب.", "h"), ("کوکاکولا دلیلش را نگفته.", "s")],
   "S7": [("پیرس مورگان درباره‌ی تبلیغ جان لوئیس:", "b"), ("«احتمالاً *بدترین تبلیغی*", "h"), ("که تا حالا دیده‌ام.»", "h")],
   "S8": [("در آزمون، همین تبلیغ شد", "b"), ("*بهترین* کریسمسِ جان لوئیس از ۲۰۱۹.", "h")],
   "S9": [("واقعاً ناراضی‌ها؟", "b"), ("فقط *۶ درصد*.", "h")],
   "S10": [("به نظر من:", "b"), ("صدای *بلند*، صدای *بزرگ* نیست.", "h")],
   "S11": [("تماشاگرِ راضی", "b"), ("درباره‌اش *پست* نمی‌گذارد.", "h")],
   "S12": [("سروصدا هم سیگنال است.", "b"), ("*وزنش* کن؛ از آن فرمان نبر.", "h")],
   "S13": [("پیش از تغییر مسیر بپرس:", "b"), ("*مشتری‌هایم* معترض‌اند یا اینترنت؟", "h")],
   "S14": [("کامنت‌ها یک اتاق‌اند.", "b"), ("*بازار* شما یک شهر است.", "h")],
  },
  "cta": "برای من بنویسید.",
  "cover": {"bg": "graphite", "kicker": "کامیون‌های کریسمس کوکاکولا", "title": ["دو بار هو شد.", "*باز* پخشش کرد."]},
  "topic": "کریسمسِ دوپاره‌ی کوکاکولا و «بدترین تبلیغ» جان لوئیس: صدای بلند کامنت‌ها در برابر آزمون مخاطب",
 },
 "en": {
  "TL": [{"label": "2024", "note": "booed"}, {"label": "2025", "note": "booed"}, {"label": "2026", "note": "aired again"}],
  "LBL6": [{"text": "UK: AI trucks", "x": 380, "y": 1200, "t": 9, "size": 58},
           {"text": "US: real people", "x": 640, "y": 1360, "t": 9, "size": 64, "acc": True}],
  "LBL12": [{"text": "comments", "x": 340, "y": 1010, "t": 1.4, "size": 52, "move": "up"},
            {"text": "customers", "x": 740, "y": 1010, "t": 1.4, "size": 56, "acc": True, "move": "down"}],
  "WORDS": ["soulless", "boycott", "tone deaf", "worst ever", "AI slop", "69% positive"],
  "KEEP": ["69% positive"],
  "SUF": "%",
  "lines": {
   "S1": [("The internet booed Coca-Cola's", "b"), ("AI Christmas trucks. *Twice*.", "h")],
   "S2": [("This Christmas, in the UK,", "b"), ("it ran them *again*.", "h")],
   "S3": [("Critics called last year's version", "b"), ("*soulless*.", "h")],
   "S4": [("Then 300 people watched this year's:", "b"), ("*5.7* stars out of 5.9.", "h"), ("An audience test.", "s")],
   "S5": [("In America,", "b"), ("it switched to *real people*.", "h")],
   "S6": [("Same brand. Same Christmas.", "b"), ("*Two* answers.", "h"), ("Coca-Cola hasn't said why.", "s")],
   "S7": [("Piers Morgan on John Lewis:", "b"), ("“possibly the *worst advert*", "h"), ("I've ever seen.”", "h")],
   "S8": [("It tested as John Lewis's", "b"), ("*best* Christmas ad since 2019.", "h")],
   "S9": [("Real dislike in that test:", "b"), ("just *6%*.", "h")],
   "S10": [("My take:", "b"), ("loud is not *large*.", "h")],
   "S11": [("Happy viewers", "b"), ("don't *post* about it.", "h")],
   "S12": [("Noise is still a signal.", "b"), ("*Weigh* it. Don't obey it.", "h")],
   "S13": [("Before you turn, ask:", "b"), ("my *customers*, or the internet?", "h")],
   "S14": [("The comment section is a room.", "b"), ("Your *market* is the city.", "h")],
  },
  "cta": "Write to me.",
  "cover": {"bg": "graphite", "kicker": "Coca-Cola's Christmas trucks", "title": ["Booed twice.", "Aired it *again*."]},
  "topic": "Coca-Cola's split Christmas and John Lewis's 'worst advert': loud comments versus audience tests",
 },
}

SOURCES = [
 {"publisher": "The Drum (opinion, Andrew Tindall, System1)", "title": "Coca-Cola wouldn't make a third AI Christmas ad if online backlash mattered enough", "date": "2026-11-09", "url": EV["drum_coke"]["url"]},
 {"publisher": "Marketing Dive", "title": "Coca-Cola pivots from divisive AI-generated ads for holiday campaign", "date": "2026-11-19", "url": EV["md"]["url"]},
 {"publisher": "DesignRush", "title": "Coca-Cola, Ogilvy and WPP: 'Enjoy Joy' holiday ads", "date": "2026-11-20", "url": EV["dr"]["url"]},
 {"publisher": "TechRadar", "title": "Coca-Cola faces backlash again for missing the spirit of the holidays with another AI-slop ad", "date": "2025-11-04", "url": EV["tr"]["url"]},
 {"publisher": "Creative Bloq", "title": "The John Lewis Christmas advert is getting a mauling", "date": "2026-11-05", "url": EV["cb"]["url"]},
 {"publisher": "The Drum (opinion, Andrew Tindall, System1)", "title": "They are loud, but only 6% really dislike the John Lewis Christmas ad", "date": "2026-11-04", "url": EV["drum_jl"]["url"]},
]

def fill(v, c):
    v = json.loads(json.dumps(v))
    for f in v.get("fx", []):
        for k in ("items", "words", "keep"):
            if isinstance(f.get(k), str): f[k] = c[f[k]]
        if f.get("type") == "counter": f["suffix"] = c["SUF"]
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
        {"src": MEGA, "x": 520, "y": 1330, "w": 660, "rot": 0},
        {"src": HAT, "x": 670, "y": 1150, "w": 290, "rot": 14}]
    reel = {"reel_id": f"{D}_{lang.upper()}", "date": D, "lang": lang, "style": "editorial", "motion": "v2",
            "topic": c["topic"], "pillar": "brand_feedback_signal_vs_noise", "format": {"w": 1080, "h": 1920, "fps": 30},
            "audio": {"mode": "generative", "mood": "dark", "drop_scene": "S5"},
            "cover": cover, "scenes": scenes, "caption": caption, "hashtags": tags, "sources": SOURCES,
            "cta": c["cta"], "status": "DRAFT"}
    (HERE / f"reel_0{n}.json").write_text(json.dumps(reel, ensure_ascii=False, indent=1))

CAP_FA = """اینترنت دو کریسمس پشت هم کامیون‌های هوش‌مصنوعیِ کوکاکولا را هو کرد. امسال در بریتانیا باز پخششان کرد.

نسخه‌ی ۲۰۲۴ و ۲۰۲۵ تبلیغ «Holidays Are Coming» با هوش مصنوعی ساخته شده بود و هر دو بار موجی از انتقاد آنلاین گرفت؛ یک منتقد نسخه‌ی پارسال را «هنوز بی‌روح» خواند. امسال کامیون‌ها برای بار سوم در بریتانیا برگشتند. اندرو تیندال از شرکت System1 نسخه‌ی ۲۰۲۶ را به ۳۰۰ نفر نشان داد: ۵٫۷ ستاره از سقف ۵٫۹. همان وقت در آمریکا، کمپین تازه‌ی کوکاکولا («Enjoy Joy») سراغ آدم‌های واقعی رفت و از هوش مصنوعی فاصله گرفت. کوکاکولا دلیل این تفاوت را نگفته.

همان ماه، پیرس مورگان تبلیغ کریسمس جان لوئیس («Gloria and Pickles») را «احتمالاً بدترین تبلیغی که تا حالا برای هر چیزی دیده‌ام» خواند. در آزمون System1 همین تبلیغ ۵٫۶ ستاره گرفت؛ بهترین تبلیغ کریسمس جان لوئیس از ۲۰۱۹. ۶۹٪ واکنش مثبت داشتند و فقط ۶٪ واقعاً بدشان آمد.

به نظر من صدای بلند، صدای بزرگ نیست. کسی که از تبلیغ خوشش آمده درباره‌اش پست نمی‌گذارد. ولی سروصدا را هم نباید دور ریخت؛ سیگنال است، فقط باید وزنش کرد.

حدودش: هر دو عدد System1 را یکی از مدیران همین شرکت در ستون نظر The Drum منتشر کرده؛ آزمون ۳۰۰ نفره‌ی کوکاکولا آزمون شخصی اوست و نمونه‌ی آزمون جان لوئیس «چند صد نفر» اعلام شده. ستاره‌ها پیش‌بینی اثر تبلیغ‌اند، نه فروش واقعی. هیچ منبعی نمی‌گوید کوکاکولا در آمریکا به‌خاطر انتقادها تغییر مسیر داده. منابع: The Drum، Marketing Dive، DesignRush، TechRadar، Creative Bloq. اشیای ریل با هوش مصنوعی ساخته شده‌اند.

آخرین باری که کامنت‌ها شما را از تصمیمی منصرف کردند، شمردید چند نفر از آن‌ها مشتری‌تان بودند؟ برای من بنویسید.

— بهنود کاویان"""

CAP_EN = """The internet booed Coca-Cola's AI Christmas trucks two years running. This Christmas, in the UK, Coca-Cola ran them again.

The 2024 and 2025 AI versions of "Holidays Are Coming" both drew waves of online criticism; one reviewer called last year's "still soulless". This year the trucks are back in the UK for a third time. Andrew Tindall of System1 showed the 2026 version to 300 people: 5.7 stars out of a possible 5.9. Meanwhile in the US, Coca-Cola's new "Enjoy Joy" campaign features real people and steps away from generative AI. Coca-Cola hasn't said why the two markets differ.

The same month, Piers Morgan called John Lewis's "Gloria and Pickles" "possibly the worst advert I've ever seen for anything". In System1's testing it scored 5.6 stars, John Lewis's best Christmas ad since 2019. 69% reacted positively; 6% felt real contempt.

My take: loud is not large. People who liked an ad rarely post about it. But don't throw the noise away either. It's a signal. Weigh it; don't obey it.

Limits: both System1 results were published by a System1 executive in an opinion column in The Drum. The Coca-Cola test is his own 300-person test; the John Lewis sample is described only as "hundreds of people". Star ratings predict ad effect; they are not sales. No source says Coca-Cola changed course in the US because of the backlash. Sources: The Drum, Marketing Dive, DesignRush, TechRadar, Creative Bloq. Objects in the reel are AI-generated.

The last time comments talked you out of a decision, did you count how many of them were your customers? Write to me.

— Behnood Kavian"""

if __name__ == "__main__":
    build("fa", 1, CAP_FA, ["#برندینگ", "#بازاریابی", "#cocacola", "#christmasads"])
    build("en", 2, CAP_EN, ["#branding", "#marketing", "#cocacola", "#christmasads"])
    print("ok")
