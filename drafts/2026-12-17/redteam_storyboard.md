# Red team — storyboard 2026-12-17 (new euro banknotes: "A bird has no passport")

Reviewer: independent agent (fresh context, not a fork) acting as a senior Instagram Reels red team (creative director + retention editor + fact checker). Given storyboard_v1.md, set_strip.jpg, interesting_matrix.png and the verified source facts. Two rounds.

## Scores

| | Hook | Retention | Simplicity | Information | Soul | Continuity | Accuracy | Verdict |
|---|---|---|---|---|---|---|---|---|
| Round 1 (v1) | 5 | 5 | 6 | 8 | 6 | 5 | 6 | FIX |
| Round 2 (v2) | 8 | 7 | 6 | 9 | 8 | 7 | 8 | FIX (light): "passes once the fixes are made" |
| Reviewer's expectation after round-2 fixes (v2.1, not re-reviewed) | 8 | 8 | 8 | 9 | 8 | 8 | 9 | — |

## Round 1 — main findings (v1)
- Hook: dark-on-dark wall of black rectangles, a 45-px bird, payoff at ~3 s; "lands" impossible in 2.5D (bird already perched on frame 4). → Open tight on the kingfisher in a frame with a LEONARDO DA VINCI plate; "21 countries… Whose face goes on it? … A bird."
- First drop-off at 8 s: «عجیب نیست» / "It's not new" tells viewers the news isn't news, and wrongly implies the 2026 choice followed the 2002 rule (Beethoven/Curie/Da Vinci were shortlisted in 2026). → Open loop: "the euro's had a secret since 2002".
- Quadrants: 2 Confusing (four names + 10M + six birds in 4.5 s; «کوری» alone = blindness), 3 Confusing, 7 Random (scenery, no info), 8 Bland (repeats beat 4, opinion as fact), 9 Confusing (abstract question). 4, 5, 6 Interesting.
- Soul missing: conflict (people wanted their landmark; AI Eiffel/Colosseum versions) and the irony that Kalina's first drafts copied real bridges from a book (the set has the book).
- Facts: "Monday, 10M votes" conflated survey with the 14 Dec decision; "a small Dutch town built them" → designer Robin Stam, Spijkenisse near Rotterdam; «خندید» overclaims "expressed amusement"; missing "early 2030s, current notes stay valid"; "nobody's so everyone's" is opinion (and the white stork is Lithuania's national bird) → label it, use "crosses every border"; never say the new notes show no real buildings (reverses show EU institutions).
- Brand scope: borderline; "whose is your symbol: yours or everyone's?" teaches neutrality, which is bad brand advice. → "Money has to belong to everyone. A brand has to belong to someone."
- Feasibility: set 1584×672 too low-res for push-ins → 4× upscale; no brass plates in the image (composite); "drop to canal level" impossible (canal runs in depth) → push onto the front yellow bridge; canal doesn't become the river (tree line); only kingfisher, stork, gannet visible → don't promise six birds on screen; final bird crossing would be ~10 px.
- Banknote/IP: no note shapes, numerals, EURO lettering, no recreation of Design H; words only for Eiffel/Colosseum; caption "illustration, not the actual design".

## Round 1 → v2 changes (all applied, with these choices)
- New hook, plates composited, open loop on beat 3, redrawn-drafts irony as its own beat (5), Dutch designer near Rotterdam, Kalina "amused" with quote marks, early 2030s + current notes valid (beat 8), backlash beat (9), labelled opinion (10), money-vs-brand ending (11).
- Kept "An imaginary one belongs to everyone" in beat 4; dropped the tiny bird crossing; upscale as a production requirement for the morning build.

## Round 2 — main findings (v2)
- Too dense: FA ~3.2 words/s (music-only), EN VO ~195 wpm. Target ≤3 words/s; trimmed to ~128 FA words (2.6/s) and ~134 EN words (~165 wpm).
- Beat 3 «وجود ندارد» / "don't exist" is contradicted by beat 6 (they were built) → «واقعی نیستند» / "aren't real".
- "hated it" / «عصبانی شدند» overstates "social media criticism" → «خیلی‌ها هم خوششان نیامد» / "Not everyone liked it" (echoes «خوشش آمد» in beat 7).
- Persian: «یک پول» → «یک اسکناس»; «طرح‌های اولش» had no referent; two «طراح» in a row; «به نظرِ من؟» calque → comma; «مالِ کسی» weak → «پول باید مالِ همه باشد؛ برند نه. / برندِ شما مالِ کیست؟».
- Production: drop "lamp clicks on" (lamp is baked on); no page-turn animation (push + pencil line instead); S-curve camera at waterfall → bank → stork; 5th frame plate CERVANTES (To Vima) or none; ending = warm glint on the kingfisher, logo in the lower band; floating "Eiffel Tower? Colosseum?" removed from FA.
- Upscale is a HARD requirement: if it fails tomorrow, stop and re-render before animating.
- Shareability medium-high: fake bridges that got built, "a bit more seriously", and the money-vs-brand line.

## Round 2 → v2.1 changes
All 15 round-2 fixes applied as written (lines in storyboard_v2.md, timings 0–3.5 / 3.5–8 / 8–12 / 12–16 / 16–20 / 20–24.5 / 24.5–29 / 29–33 / 33–37.5 / 37.5–41.5 / 41.5–46 / 46–49). Frame 5 plate = CERVANTES.

## Where I kept owner rules over the red team
- CTA stays «برای من بنویسید.» / "Write to me." (the reviewer did not challenge it).
- Title keeps «گذرنامه» (reviewer offered «پاسپورت» as optional).
