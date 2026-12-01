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
