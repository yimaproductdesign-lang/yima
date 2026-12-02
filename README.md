# Behnood Editorial Studio — deterministic renderer prototype

python3 make_sample.py && python3 render.py samples/sample_post.json out && python3 qa.py samples/sample_post.json out/TEST_POST_01

- `render.py`  post JSON -> 1080x1350 PNG (Chromium, real DoranFaNum, untouched logo PNGs) + editable HTML + layout_metrics.json
- `qa.py`      machine-checkable gates -> qa_report.json (READY_FOR_REVIEW / BLOCKED_QA)
- `persian_text.py` normaliser + orthography lint (Posht-e-Bam rules)
- `brand_config.json`, `slide_brief.schema.json`, `post.schema.json` — v2.1

Open items: logo not owner-confirmed (aspect mismatch between files), font licence unconfirmed,
no image generation / research / scheduling yet, QA cannot judge prose, orthography nuance or art.

## Daily run
`python3 render.py <post.json> out && python3 qa.py <post.json> out/<post_id>` for each post, then
`python3 package.py YYYY-MM-DD post1.json post2.json`. Posts are written to `drafts/YYYY-MM-DD/` following `post.schema.json`.

## Copy
All Persian copy follows `copywriting.md` (voice, hooks, rhythm, banned phrases, self-review). Ashouri's prose guide is no longer used; Posht-e-Bam stays for orthography.

## Daily reels (current format)
Two 40-60s reels per day, 1080x1920, 30fps. Per reel: write `drafts/DATE/reel_0N.json` (schema: see `make_sample_reel.py`; copy rules `copywriting.md`; motion rules `motion.md`), then
`python3 reel_render.py drafts/DATE/reel_0N.json out && python3 reel_qa.py drafts/DATE/reel_0N.json out/<reel_id>`, then
`python3 package_reels.py DATE drafts/DATE/reel_01.json drafts/DATE/reel_02.json`.
Music: generative, moods `reflective` or `dark` only. End card: logo, «برای من بنویسید.», «بهنود کاویان». Never name the UAE in copy.

Visual style (since 2026-10-22): editorial objects + topic-word typography (`reel_visuals.js`, rules in `motion.md`). AI-generated monochrome objects live in `assets/objects/DATE/` (cut out with rembg). Abstract motifs are a fallback only.

## Owner rules from 2026-12-02 (override anything older that conflicts)
Owner: «ازین به بعد سبک ویدئوها one take باید بشه. هر سناریو رو قبل از ارائه از ردتیم تولید محتوای حرفه‌ای رد می‌کنی و بعد نتیجه رو بهم می‌دی. محتوا باید بین بلند و اینترستینگ باشه، یعنی ساده بیان بشه اما بیننده رو میخ‌کوب کنه. تصاویر رو خودت استخراج می‌کنی. حتی روند موشن‌سازی هم باید سناریو داشته باشه.»

1. **One take — ON HOLD (owner rejected the first sample, 2026-12-02: «افتضاحه»).** Until the owner approves a new one-take sample, do not set `"take": "one"`; use `"motion": "v2"` and still make each scene flow from the last (carried objects, few background changes). Target once approved: every reel is one continuous shot: `"motion": "v2"` + `"take": "one"`. No cuts, wipes or flashes; the camera keeps travelling down one canvas and the colour field blends between scenes. Each scene must hand over to the next through something that moves (a carried object with the same `key`, a word that becomes the next line, a zoom into a detail that becomes the next scene). Rules in `motion.md` → «وان‌تیک».
2. **Motion scenario first.** Before any JSON, write `drafts/DATE/motion_scenario.md`: for each beat, the line, what the camera does, what is on screen, what carries over into the next beat (the bridge), and why that motion means the line. Bookend: the last frame answers the first.
3. **Simple surface, dense meaning** (`assets/interesting_matrix.png`). Target the *Interesting* quadrant, leaning toward the simple edge: low surface complexity (plain words, one idea and one main visual per scene, short lines), high information content (every scene adds one concrete, surprising, verifiable thing). Flag and fix any scene that is *Bland* (simple and empty: a truism, a label, filler), *Random* (busy and empty: decoration, many elements, effects without meaning) or *Confusing* (busy and dense: two ideas, jargon, numbers piled up).
4. **Red team before delivery.** The copy + motion scenario of both reels go to an INDEPENDENT reviewer (a separate agent that has not seen the drafting) acting as a professional content-production red team. Checklist: hook stops the scroll in the first 1-2 s; first drop-off point and why; each scene's quadrant (Bland/Random/Confusing/Interesting); one-take continuity (any hidden cut or dead bridge); fact check against sources; claims/legal/brand-safety; would someone send this to a friend. Verdict per reel: PASS / FIX / KILL with scores /10. Fix everything flagged, re-review once if the verdict was not PASS, and record both rounds in `drafts/DATE/redteam.md`. The owner's message reports the verdict and what changed.
5. **Source images: ask the owner** (owner, 2026-12-02, revised the same day: «از خودم تصاویر را بخواه»). Stage 1 lists 0-3 exact images (id, what to save, page URL, image URL if found) and asks the owner to upload them to `incoming/DATE/` before 05:00. Stage 2 uses what arrives; if nothing arrives, generated objects/mockups (never an AI imitation of a real logo, ad or person).
6. **Storyboard first, build only after approval** (owner, 2026-12-02: «راضی نیستم. بی‌روحه. اول قبل از ساخت بهم استوری‌بورد بده»). Stage 1 delivers a storyboard (artifact page, reference: `drafts/2026-12-02/storyboard/`): one continuous set drawn as a single wide generated image, the camera path on it, 8-11 frames cropped from that set with the on-screen FA line, EN line, camera, sound, plus emotional arc, sources, the red-team result and what it changed. Each brand case needs its *why it worked*, not just the fact. The owner approves by replying in the evening session; that session then writes `drafts/DATE/storyboard_approved.json` ({"approved": true, "notes": ...}) and pushes. Stage 2 builds ONLY from an approved storyboard and follows it; without approval it builds nothing and says so.

## Daily format (from 2026-10-23)
One topic per day in **branding, brand strategy or marketing**, two reels on the same idea and the same visual plan:
- `drafts/DATE/reel_01.json`: Persian, `"lang": "fa"`, copy rules `copywriting.md`, CTA «برای من بنویسید.», signature «بهنود کاویان».
- `drafts/DATE/reel_02.json`: English, `"lang": "en"`, copy rules `copywriting_en.md` (written natively, not translated), CTA «Write to me.», signature «Behnood Kavian», Latin font Inter (`assets/fonts/inter`, OFL).
Reference samples: `samples/sample_reel.json` (fa), `samples/sample_reel_en.json` (en). The renderer switches direction, font and signature by `lang`; QA lints each language with its own rules.

### Topic selection (owner's rule from 2026-11-11, overrides older scoring)
Owner feedback: «موضوعاتت جذاب نیستن برای مخاطب‌ها. مخاطب موضوعات خاص میخواد و ترند و جذاب.» Recent topics were principle/research-led (e.g. "a perfect five stars sells less", "'our costs went up' stopped working"); that style is no longer the main topic.

Every topic must be one of these three types (rotate; no type more than twice in a row):
1. **Famous-brand controversy** — a rebrand, logo, ad, packaging or naming move by a brand people already know that sparked real public reaction in the last ~14 days (backlash, reversal, mockery, sell-out, boycott, lawsuit).
2. **Viral trend brands jumped on** — a meme, format, product craze or cultural moment hot on Instagram/TikTok/X right now, and what the brands that rode it (or flopped) did.
3. **Secret behind a familiar brand** — the hidden story, origin or design decision behind a brand/logo/product everyone knows ("why X's logo has…", "the mistake that made Y famous"). Evergreen is fine here, but it must be surprising and little known.

Rules:
- The hook names the famous brand or the trend in the first line and opens a curiosity gap. Test: "would someone send this to a friend?" If not, drop it.
- Brands must be recognisable to both a Persian-speaking and an international audience (global brands; well-known regional brands welcome). No obscure B2B firms, local agencies or niche studies as the main subject.
- Research and studies are allowed only as the "why it happened" layer, never as the topic itself.
- Virality needs evidence: number of outlets covering it, social reactions quoted in coverage, or search interest. Label estimates; never call something viral without that evidence.
- Score /100: trend/virality 25, brand recognition 20, curiosity/surprise 15, story/drama (clear conflict + concrete image) 15, freshness 10, lesson for business owners 10, verifiability 5.
- Still in scope: branding, brand strategy, marketing. Still never fabricate, never mock private individuals, never name the UAE, Dubai or any emirate.

## Voice-over (Azure Speech)
**English reel only** (owner: the Persian reel stays as it is, music without voice). `reel_voice.py` adds a male narrator per scene and ducks the music under it. Voice: `en-US-AndrewNeural`; rate -6 %, pitch -3 % for a soft, warm read. Enable with `"voice": {"enabled": true}` in the reel JSON; a scene can set `"vo"` to the exact spoken sentence (e.g. numbers written out, smoother spoken order). Scene length grows to fit the voice. Requires `AZURE_SPEECH_KEY` and `AZURE_SPEECH_REGION` in the environment and network access to `<region>.tts.speech.microsoft.com`; without them the reel renders without a voice (QA blocks a reel that requested a voice and did not get one). Clips are cached in `out/_vo_cache/`.

## Hook cover (owner, 2026-11-13: «ریل‌ها کاوری که قلابشان کند ندارند»)
Every reel JSON has a `"cover"` block; without it `reel_qa.py` blocks the reel.
```json
"cover": {"bg": "paper", "kicker": "Skims' advent calendar",
          "title": ["$148", "for *hair ties*?"],
          "objects": [{"src": "assets/objects/DATE/x.png", "x": 440, "y": 1180, "w": 620, "rot": 0}]}
```
- `reel_render.py` calls `cover_render.py` automatically: it writes `cover.png` and puts the cover as the **first 0.4 s of the video** (frame 0 = hook, so feed, trial-reel and grid thumbnails are never an empty frame). The scene timing leaves room for it (max 60 s total).
- **Title:** the hook in at most ~6 words over 2-3 short lines, set huge (auto-fit, 110-168px, QA blocks below 110px). A question, a shocking number or a contradiction, with the brand or the number visible. One or two `*key*` words in accent. It does not have to repeat S1 word for word; S1 then answers or continues it.
- **Kicker:** the brand/subject in a few words (e.g. «تقویم کریسمس اسکیمز»).
- **Image:** one or two large concrete objects (the product of the story, natural colour), or a framed owner upload; centred y≈1150-1450, inside the profile-grid crop (3:4, y 240-1680). QA blocks overlap with the title or anything below 1680.
- `paper` is the default background (stands out in the dark grid); use `graphite` when the object needs it.
- **Owner:** when posting, choose `cover.png` as the custom cover (Edit cover → Add from camera roll); post the Persian reel the normal way too (not only as a trial reel), with its own `cover.png`.
- Evidence so far (Instagram, 30 days to 2026-11-12): the best reels (Apple logo 1.1K, orange with a straw 687, "Same box. Less chocolate." 441) had a complete short line and one big object visible in the grid; covers cut mid-sentence ("sold a $148", "as ads.") and blank-frame trial reels got almost nothing.
