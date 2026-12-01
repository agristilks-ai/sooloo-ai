# Motor Thesis — first Short: topic research (stage 1)
Date: 2026-12-01. Author: Claude (desk research, free web search only). Status: **candidates for owner selection — no topic approved yet.**

## Method and limits
- Free web search and public articles only. No Returbe, no paid tools, no YouTube API. Direct YouTube comment retrieval NOT done; audience demand is inferred from viral social-video coverage and article comment sections, which is weaker evidence than real comment data.
- All figures below must be re-verified against the primary source (Cox/KBB, Edmunds, NY Fed, Fitch, J.D. Power, manufacturer) during SOP step B (sources) before scripting. Figures differ between sources because of different methods and months.

## Competitor signal
- I Show Autos (19K subs): "America's New $21,500 Truck Disrupted the Entire US Pickup Market" — 2.35M views, ~172x channel median (Returbe blog snapshot, 2026-11-27, https://returbe.com/blog/how-to-find-viral-youtube-videos). Pattern: one concrete price in the title + market-impact claim. Which truck the $21,500 refers to is unverified.
- Short-form car-finance videos about payments and negative equity regularly reach 0.5–2.6M views (e.g. Motor1 coverage of a 2.6M-view "How much is your car payment?" video: https://www.motor1.com/news/789408/new-car-payments/; Daily Dot on a 2.5M-view negative-equity video: https://www.dailydot.com/news/how-to-get-rid-of-car-with-negative-equity/). These are TikTok/creator formats, not faceless YouTube — demand signal only.

## Market facts (to verify)
- Average new-vehicle transaction price around $50K: Edmunds $50,087 in Oct 2026 (Fox affiliates, 2026-11-19); KBB/Cox reported record ~$51,109 (CBT News, 2026-11-18).
- Average financed new-car payment ~$806 with ~73-month terms (The Autopian, citing J.D. Power, 2026); ~1 in 5 new buyers at $1,000+/month; 84-month+ loans ~21% of new purchases (AOL/Edmunds).
- NY Fed: serious (90+ day) auto delinquency 5.5–5.6% of balances in 2026, above the 2010 peak (SuperMoney, dotData); Fitch subprime 60+ day delinquency record 6.90% Jan 2026 (Trading Economics). Counterpoint: Philadelphia Fed (Apr 2026) asks whether headline delinquency rates overstate borrower distress.
- Share of listings under $30K ~13% vs ~40% five years ago (CarGurus via AP/NBC); last sub-$20K new car (Nissan Versa) ended production Dec 2025 (Inquirer/AP).
- Slate Truck: $24,950 before destination, ~$26,400 with destination; 205-mile range; deliveries Q4 2026, possibly from December (KBB, Electrek, InsideEVs). Ford Maverick ~$29–30K is the cheapest gas pickup (Autotrader, CarGurus).

## Candidate topics for Short #1 (owner chooses one)
| # | Working angle | Why | Risk |
|---|---|---|---|
| A | The $24,950 truck: why a stripped-down EV became America's cheapest pickup | Matches the proven outlier pattern (one price + market impact); timely as first deliveries start | Crowded news topic; must avoid hype and verify delivery status on publish date |
| B | The $800 car payment: how a car became a second mortgage | Strongest demand signal (viral payment/negative-equity content); evergreen; one striking number | Common topic; needs an original visual angle (e.g. animated loan-term stretch 36→84 months) |
| C | Car loans now worse than 2008? What the delinquency record really means | Evidence-led "thesis" fits brand; contrarian nuance (Philly Fed) differentiates | More complex for 30–60 s; risk of misleading framing if simplified |
| D | Why the $20,000 new car disappeared | Clear story, one number (13% vs 40%), strong visuals (vanishing cars) | Less timely; overlaps with A/B |

Recommendation for an engineering pilot: B or A (single number, simple animated data scene, reuses Blender/FFmpeg pipeline). Final choice: owner.

## Owner decision — 2026-12-01
Owner selected **topic A** (the $24,950 Slate truck).

## Job brief (SOP B01) — awaiting owner approval
- Channel: Motor Thesis (Faceless). Audience: US car/truck shoppers and auto-curious viewers. Format: vertical Short, English, target 45 s (~110–120 spoken words).
- Original angle: not "a cheap truck exists" (already widely covered) but **the gap** — the average full-size pickup buyer paid $67,912 in Oct 2026 (KBB) vs a $24,950 base Slate (≈2.7×), and *what was removed* to reach that price, ending on an open thesis: will US buyers accept less truck for less money?
- Budget: EUR 0 new spend. Local Blender/FFmpeg; narration method still to be chosen under SOP A08 (free/already-paid option first).
- Visual rights: no Slate press photos, logos or exact product replicas; original stylised generic pickup forms, charts and typography only.

## Evidence register (SOP B04, draft)
| ID | Claim | Source (publisher, date) | Note |
|---|---|---|---|
| C1 | Slate base price $24,950 before destination | KBB 2026-06-24; Electrek 2026-06-24 | Primary: Slate press release 2026-06-24 to be opened |
| C2 | ≈$26,400 including destination | InsideEVs 2026-09-03 (via Business Insider) | KBB says destination not announced at launch — verify on slate.auto configurator |
| C3 | Est. 205-mile range, single rear motor, RWD, 2 seats, one battery option | KBB 2026-06-24 | HP differs by source (180 vs 201) — do not state HP |
| C4 | Factory gray; color via wrap; 200+ accessories, >80% under $500; no dealerships, RepairPal service network | KBB 2026-06-24; CBT News 2026-11-24 | |
| C5 | Deliveries planned Q4 2026; some customers offered December; no customer delivery reported as of 2026-11-16 | Slate/press; InsideEVs 2026-09-03; slatemod.com 2026-11-16 (unofficial) | Re-check on render/publish day |
| C6 | Average full-size pickup ATP $67,912, Oct 2026 | KBB/Cox 2026-11-10; Motor1; ConsumerAffairs | Primary: Cox Oct 2026 ATP tables PDF |
| C7 | Industry ATP record $51,109, Oct 2026 | Cox Automotive Oct 2026 ATP report | Optional |
| C8 | Ford's ~$30K electric truck ("Fathom") preorders early 2027 | InsideEVs 2026-09-03 (via WSJ) | Optional; verify name |
| C9 | Early reviews mixed (handling praised; wind noise/value disputed) | CBT News 2026-11-24 | Optional |
Conflicts: HP figures; destination fee; delivery date. Hook must not claim deliveries have happened unless verified.

## Direction approved (SOP B05) — 2026-12-01
Owner approved the hook / 3-beat direction: (1) the $67,912 vs $24,950 gap, (2) what was removed, (3) open thesis.

## Narration v1 (SOP B06) — draft, not locked
```
In October, the average full-size pickup in America sold for sixty-seven thousand, nine hundred twelve dollars.
This truck starts at twenty-four thousand, nine hundred fifty.
You could buy two, and still have eighteen thousand left.
So what did they take out?
Paint. Every one leaves the factory gray. Want color? Wrap it.
Seats. There are two.
Battery choice. There's one, with about two hundred five miles of estimated range.
And the dealership. You order direct, and independent shops handle service.
Almost everything else is an add-on, and most cost under five hundred dollars.
First deliveries are due before the year ends, and early reviewers are split on whether it's worth it.
So here's the real question.
Will Americans buy less truck, for a lot less money?
```
~118 words ≈ 45–50 s at 145–155 wpm. On-screen footnote needed: "Base price before destination, taxes and fees. Full-size pickup average: Kelley Blue Book, Oct 2026."
Claim links: line 1 → C6; line 2 → C1; line 3 → arithmetic 67,912 − 2×24,950 = 18,012; lines 5–8 → C3, C4; line 9 → C4; line 10 → C5, C9.
B07 self-check done by drafting agent; independent review (second agent/ChatGPT) still required before lock. Re-verify C5 on publish day.

## Independent review (SOP B07) — 2026-12-01
Separate Claude agent without drafting context checked v1 against Cox/KBB, slate.auto, InsideEVs, Jalopnik, Engadget and others. Verdict: REVISE. Must-fix: (1) "buy two, $18K left" mixed transaction price with pre-destination base price → use $26,400 delivered (destination $1,450): 67,912 − 2×26,400 = 15,112; (2) no customer deliveries confirmed as of 2026-12-01, many buyers have 2027 windows → attribute to Slate and add caveat; (3) ATP is before incentives → not "sold for"; "almost everything else is an add-on" overstated (base includes AC, backup camera, airbags; speakers, touchscreen, power windows are extras). Also: name Slate on screen/aloud, add not-like-for-like caption, reviews were prototype drives. Dec-delivery report sourced from an aggregator summary — treat as reported, not verified.

## Narration v2 (after review) — awaiting owner lock
```
In October, the average new full-size pickup in America went for sixty-seven thousand, nine hundred twelve dollars, before incentives.
The Slate Truck starts at twenty-four thousand, nine hundred fifty.
Two of them, delivered, still leave you about fifteen thousand dollars.
So what did they take out?
Paint. Every one leaves the factory gray. Want color? Wrap it.
Seats. The pickup has two.
Battery choice. There's one, with about two hundred five miles of estimated range.
The dealership. You order direct, and independent shops handle service.
Even speakers and a touchscreen are add-ons, though most add-ons cost under five hundred dollars.
Slate says first deliveries are close, but many buyers won't get one until 2027. And early test drivers are split on whether it's worth it.
So here's the real question.
Will Americans buy less truck, for a lot less money?
```
On-screen notes: "Compact 2-seat EV vs full-size pickups — not like-for-like." / "KBB average transaction price, full-size pickups, Oct 2026, before incentives. Slate $24,950 base; $26,400 incl. $1,450 destination; before taxes and options." Re-verify price and delivery status on publish day.


## Owner narration v3 — 2026-12-01
Owner supplied an edited script (hook-first: "What if two electric pickups cost less than one average American full-size truck?"), using $26,400 incl. destination, "nearly $68K before incentives", manual windows, no built-in infotainment, optional speakers, direct ordering, deliveries late 2026 with some buyers in 2027, closing on giving up size, power and luxury. Claude check: consistent with evidence register and independent review. One wording fix proposed: line "That's a price difference of roughly fifteen thousand dollars for two Slates" is ambiguous → "Buy two, and you'd still have about fifteen thousand dollars left, before taxes." Awaiting owner lock.

## Owner-supplied reference images — 2026-12-01 (not stored in repo)
1. Slate Truck exterior press-style render (gray pickup, warehouse); 2. Slate interior render (phone mount, crank window handle, HVAC knobs); 3. generic exploded EV skateboard chassis illustration from a third-party test-equipment website (stock-style). Rights: none cleared. Use as art-direction reference only (warehouse mood, matte gray, exploded-chassis "how it works" shot). Do not place these images in the video unless Slate's media-kit terms (1–2) or a licence (3) explicitly allow it; build original 3D/graphics instead.

## LOCKED narration v3.1 — owner approved 2026-12-01
```
What if two electric pickups cost less than one average American full-size truck?
In October, the average new full-size pickup cost nearly sixty-eight thousand dollars, before incentives.
The compact, two-seat Slate Truck starts at twenty-six thousand, four hundred dollars, including destination.
Buy two, and you'd still have about fifteen thousand dollars left, before taxes.
So how does Slate keep costs down?
No traditional paint. Just gray body panels.
Two seats.
One battery, with an estimated two hundred five miles of range.
Manual windows. No built-in infotainment system. Even speakers are optional.
You order directly, without a traditional dealership.
Slate expects deliveries to begin in late twenty twenty-six, with some buyers waiting until twenty twenty-seven.
But here's the real question.
Would Americans give up size, power and luxury for a dramatically cheaper truck?
```
Re-verify price ($24,950 base / $1,450 destination) and delivery status on publish day; any change reopens the script.

## Voice pilot (SOP A08 / B08) — 2026-12-01
Method: Kokoro-82M via kokoro-onnx (open weights, Apache-2.0; free, runs locally, no API/credits). Generated full locked narration in a Linux container, speed 1.05, 0.28 s pause between lines: am_fenrir 54.1 s, am_michael 60.1 s, bm_george 60.9 s. Samples sent to owner for listening; pronunciation not yet checked by ear; voice not yet chosen. Licence of model and voice packs to be re-confirmed from the official model card before publishing. Audio files kept out of repo.

## 3D asset research (asset-first workflow) — 2026-12-01
Owner direction: stop primitive geometry; use professional, license-verified assets; never present a generic pickup as Slate.
- Slate Truck models: none free found. Paid third-party replicas only: CGTrader Slate Truck EV 2027 ($45, .blend 209 MB, "Royalty Free No AI"), HQ variant (.blend 219 MB), Slate SUV variants ($25–60); RenderHub same vendor ($39, sale $27.30) under an Extended Use License with an **Editorial Use Only** restriction because the depicted IP is not endorsed by Slate. Accuracy vs the production truck unverified (models built from 2025 renders).
- Free realistic modern pickups: scarce. Sketchfab CC-BY results found are mostly low-poly/game assets (e.g. "Truck" by roy.3dartist, CC BY, 36.8k tris; design origin unclear). No free high-detail modern unbranded pickup confirmed yet.
- Paid generic unbranded option seen: CGTrader "Generic Midsize Pickup Truck" ($25, unbranded, no logo).
- Environments/materials: Poly Haven (HDRIs, textures, models) and ambientCG (PBR materials) are CC0 — free for commercial use; per-asset check still applies.
Status: nothing downloaded or purchased; awaiting owner decision.
