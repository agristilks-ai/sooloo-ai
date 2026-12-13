# TILKSWEB — shared project status

## 2026-12-08: first automation demo, email to event quote
- Owner approved building it. `public/quote/` (page, `calc.mjs`), `functions/api/quote.js`, `tests/quote.test.mjs`. Made-up hotel; nothing is stored or sent.
- The AI sorts the email, reads the details and writes the letter (English only for now, owner decision). Plain code picks the menu and room and does all sums. A letter with an unknown number, or without the right total, is rejected. Missing time, allergies, budget, booked rooms and capacity are shown to a person.
- Owner found the first version cheap-looking. Rebuilt the same day: `public/quote/` is an events inbox that sorts itself, `public/quote/offer/` is the page the guest opens and confirms. The offer data travels in the link, nothing is stored. Sending and booking are simulated and labelled as a demo. Clips: existing Pexels `hands` and `bar`, plus `table` (Pexels 8247208, free Pexels License; owner approved the download) showing the room on the guest page.
- Needs a Workers AI binding named `AI`. Free allowance: 10,000 neurons a day for the account.
- Verified locally: 10 tests, phone and desktop layout with a stand-in for the AI. Live AI test on the preview address with the free plan: English, German and Latvian requests, a complaint, an advert, a vague email and an email trying to set its own price were handled correctly; usual time 5 to 11 seconds.
- Known limits: the free service sometimes answers slowly, so a second model takes over after 9 seconds. The `AI` binding exists only for preview, not production. Not connected to any mailbox.

## 2026-12-08: planned Skool community (owner direction)
- Owner wants to build a tilksweb Skool community for hospitality professionals. Planned, not started. Name, price, language and start date are not decided.

## 2026-12-09: owner role model, Dineline (@DinelineInc)
- Owner: "this is who I want to be like". Restaurant done-for-you marketing agency; 40.1K subscribers, 611 Shorts listed, median about 440 views. Biggest hits are stories about unusual places and brand campaigns (Tokyo robot cafe 899K, cafe that won't let you leave 177K, free coffee for secrets 115K, KFC Japan 70K); tips and client cases mostly get hundreds of views.
- Format: podcast-style talking head (microphone, warm lamp, plants, bokeh), word captions in the middle, and a split panel: face on top, dark panel below with bold yellow and white words and simple 3D icons. Shorts lead to dineline.co.
- For us: same mix (stories, cases, principles, news) with the chef and AI angle; volume matters; record at a table with the new microphone and a warm lamp behind.
- Funnel page (dineline.co/growth/watch): Shorts link to a page with a short video, a form and a free demo call. Offer: done-for-you ads and retention for restaurants doing $40K-500K+ per month per location; "10-20% growth in 90 days" and "900 customers per location guaranteed or we work free"; price not shown; customer data goes into the restaurant's own database via their Dishio tool. Claims are theirs, unverified. The sales-call step does not fit the owner's no-chasing rule; the structure (content, one page, one clear offer, guarantee, qualifying size) does.

## 2026-12-09: owner direction, AI marketing is part of the series
- Topics now cover three areas: kitchen and operations, marketing and guests, and checking AI claims. Draft order of the first 10 is in the chat reply of 2026-12-09; not yet confirmed by the owner.

## 2026-12-09: owner resource, "AI tools for restaurants 2026" (Wilson, transcript only)
- Lists voice agents, workforce software, menu pricing, inventory and loyalty platforms (says not sponsored), three ChatGPT prompts, and a section on showing up in ChatGPT answers (complete Google and Bing profiles, menu as text not PDF, FAQ on the website, detailed reviews, local blog mentions).
- New topic for us: "Does your restaurant show up when someone asks ChatGPT?" Testable by asking AI about real local restaurants.
- Unchecked claims not to repeat: "ChatGPT searches Bing", "+18% revenue", "Reddit cited in most answers", "FAQ boosts visibility 4x".

## 2026-12-09: owner resources, Hamza Automates (Hexona) licence and "Industry Automations" playlist
- licensing.hexonasystems.com: $97/month white-label licence to resell Hexona software and automations, sales scripts, Skool; no income data, no refund policy stated; cancelling closes client sub-accounts.
- Playlist: 18 build walkthroughs, one per industry (solar, plumbing, hotel concierge, dentist, restaurant x2, roofing, real estate, daycare, gyms and others), 1.3k-16k views each. Both restaurant videos read in full: QR code "free appetizer" form, contact list in a CRM, SMS blasts at slow times, sold as $399-500/month. Built on a third-party CRM promoted with an affiliate trial link; the pitch relies on clients being unable to leave without losing their list.
- For us: the guest list idea is sound, but in Europe marketing texts need clear opt-in consent; we would teach owners to keep their own list, not lock them in. Not adopted; no purchase.
- Hotel concierge video read in full: GoHighLevel voice agent (affiliate trial link), knowledge base filled by crawling the hotel's website, actions = transfer to a manager and send an SMS voucher; claimed price $1,500-5,000/month. In his own live demo the custom FAQ answer was missed and the agent has no room availability. Topic idea: what a hotel voice agent can and cannot do.

## 2026-12-09: owner resources, Toast-sponsored videos and RestaurantOpsDecoded
- Second Toast-sponsored creator video (AI agency founder) on the same Toast 2026 Restaurant AI Report: Toast is paying several creators to present one report. Same figures as the earlier Peters video; no new data.
- @RestaurantOpsDecoded (YouTube Shorts): AI-avatar presenter labelled AI, tool listicles, 30-407 views per short. Split layout (graphics top, face bottom) adopted for a test version of video 1.

## 2026-12-09: owner resource, "3 ways restaurants use ChatGPT" (transcript only)
- 40-minute video by a founder of a YC-backed AI company who grew up in a family restaurant group; source URL not given. Gives away three custom GPTs (poster and menu design, menu analysis from a POS sales export, 8-week marketing calendar) as free links: a lead-magnet model close to our "teach first" plan.
- Useful: menu analysis from a sales-by-item export is a concrete, testable topic; weekly campaign with one message.
- Claims to check, not repeat: "better than 99% of agencies", "McKinsey-level"; price sensitivity read from two price points; AI-made posters need text and price checks.

## 2026-12-09: owner resource, restaurant AI tools video (transcript only)
- 18-minute talk by an owner of 12 restaurants who sells a coaching system; source URL not given. Topics: AI for job ads and training documents, tool comparison, review replies, AI videos, phone answering, POS data analysis.
- Useful for our series: start with your own training documents; voice AI suits fast-casual, not private-event or fine-dining calls; give AI context, not one-line prompts.
- Claims to check before repeating: data-privacy statements about specific AI vendors; a review-reply prompt that asks guests for card digits (poor practice). Not to be copied; topic ideas only.

## 2026-12-09 (afternoon): video 1 draft v2 accepted as better
- First full-screen map cut rejected ("suds"). v2 follows the approved test 3 look in 4:5: kitchen b-roll on key words (Pexels 4253352, 4253321), Caveat handwriting, floating map cards over the owner (never full screen), pill captions, big word behind the head at the end. Owner: "shis jau ir labak".
- Template: `tools/video/linkedin-4x5/` (build.py cuts takes, t.html draws frames, r.py renders). Footage and audio stay outside the repo.
- Open: re-record hook and allergy line with Linear lens, light from the front and the new microphone. Owner practising speaking daily.

## 2026-12-09: graphics style approved (dark agent map)
- Owner shared 8 TikTok references (SkillTree, ReStructure AI, Fredyai, moanwary and others); found with Apify (about $0.15 of free credit). Common pattern: money hook, 3-4 modules, "comment X" ending. Strongest views: broad dark agent maps and real working builds.
- Owner approved the second sample: a SkillTree-style dark map (header panel with tool pills, coloured groups with agent rows, big spaced label with dot network, camera pan, white spaced captions). Own icons, no brand logos. Template: `tools/graphics/map/` (HTML frame(t) + Playwright/FFmpeg render). Used as 3-5 second inserts between the owner on camera.
- Motion matched from one screenshot only; the reference video was not downloaded.

## 2026-12-08 (evening): first topic under review, owner resource
- Owner is not convinced that event enquiries should be the first video. Proposed, not confirmed: a spoken shift handover that he can test in his own shifts first. The event demo stays on the preview.
- Owner decision after that: first publish at least 10 videos on AI in restaurants and hospitality, what works and what does not. Build our own product after them. Product work (handover page, event demo) is on hold.
- Owner confirmed: the first 10 videos build trust only. No app, demo, offer or call to action. Taco Bell opener rejected by the owner.
- Order: 1-3 he knows the kitchen (what AI can and cannot do there; why cooks distrust new systems; the work after service), 4-7 honest tests (menu, allergies, portion cost, bad review), 8-10 opinions (what not to pay for; jobs; what to adopt first and never).
- Video 1 script drafted, not filmed. Next: a 10-second test clip at home in a chef jacket. Real background kept and darkened; no fake kitchen.
- Owner shared https://youtu.be/YwYeKAjA4RE (David Scott Peters, 16 min, full transcript read). Sponsored by Toast; its data counts what US managers asked Toast IQ in April to June 2026, not results.
- Useful: define the standard before adding AI; one named owner per task; a manager log so the next shift knows what changed; 31% of requested changes were stock updates such as marking an item sold out. Live sales, labour and void checks already sit inside Toast, so they are a poor first product for us.

## 2026-12-08: RoboNuggets free classroom reviewed (Skool)
- Scope: 40 lessons listed; text of all 38 PDF guides extracted and searched for business content; the Agentic OS guide read in full, about five others in part. Videos not watched, two zip files not opened.
- Findings: mostly Claude how-to material. No pricing, sales scripts or hospitality cases. Useful: build for yourself first, then repeat the same interview and build for a client; a small model sorts and a larger one writes; a person approves anything that is sent; test on examples with known answers.
- Follow-up: eight guides on agents, skills, apps, dashboards, enquiry sorting, images and client software were then read in full. Still no prices or sales method. Taken from them: plain code does sums and dates; unsure cases (for example under 60%) go to a person; test on about five examples first; a web app that installs on a phone suits clients; a dashboard shows 3 to 5 main numbers.
- Paid group is $97/month, not joined. No purchase without owner approval.
- Proposed next step, not confirmed: one demo that drafts an event quote from an enquiry.

## 2026-12-08 (latest): whole hospitality business, not only restaurants
- Owner direction: AI automations for hotels, restaurants, bars, caterers and venues. Five groups: guests, sales, team, kitchen and bar, office.
- Branch `hospitality`, home page text and two clips. Verified locally: phone and desktop layout, no script errors. Production waits for the owner's approval.
- Proposed first demo, not confirmed: an event or group request turned into a drafted quote that a person checks and sends.
- Hotel room and bar clips added: Pexels 6466562 and 4667126 (free Pexels License; owner approved the downloads), darkened and looped as `room` and `bar`. The owner rejected a bellboy clip as too comic.

## 2026-12-08 (later): positioning changed to AI automations for restaurants
- Owner direction: the site says tilksweb builds AI automations for restaurants. This replaces the invoice review offer below and the food cost calculator on the home page (`check.html` is no longer linked).
- Examples on the page: invoices, spoken stock count, supplier orders, guest messages, prep lists, reviews, morning report. They describe what can be built to order, not finished products. Only a spoken stock count test exists (branch `count-tool`).
- Verified locally: phone and desktop layout, no script errors. Owner approved the preview and the deployment to `main`.
- Open: prices, first working demo to show clients.

## 2026-12-08 (services first: invoice review offer)
- Owner direction: start with a service for European restaurants before building SaaS. Offer approved for the home page: "Send me last month's invoices. In 3 days I'll show you where your food money went." No price on the page; it is agreed by email before work starts.
- `public/index.html`: offer in the first screen, new `#offer` section, contact `rusty@tilksweb.com`. `public/privacy.html`: how emailed invoices are handled.
- E-mail for tilksweb.com works on the existing Google Workspace (MX, SPF, DKIM, DMARC `p=none`); receiving from outside verified. Sender name: Rusty Flint. No new paid service.
- Verified locally: phone and desktop layout, no horizontal overflow. Live deployment is checked after the push.
- Spoken stock count tool stays a test on branch `count-tool`; the owner finds stocktaking too hard as a first product.
- Open: prices, report template for the review, `noindex` still on, first video scripts and filming dates.

## 2026-12-08 (content channels, owner direction)
- Face of the content: Rusty Flint, chef. Product: tilksweb, linked from every account.
- Channels: Instagram @heyrustyflint (existing), TikTok, Facebook and YouTube Shorts as Rusty Flint; LinkedIn through the owner's personal profile. This replaces "YouTube only at launch" for founder content.
- Format: the approved vertical look (owner talking, kitchen b-roll, handwriting). First 10 videos carry no call to action and no tool pitch.
- Proposed, not yet confirmed by the owner: three posts a week (Mon, Wed, Fri), topics 3-10, review after every 10 videos.
- Home page signature changed to "Rusty Flint, chef".
- Next: owner's filming dates, then the calendar; profile texts and old posts on Instagram.

## 2026-12-08 (later): cinematic home page, positioned as a restaurant helper
- Owner approved the preview and the deployment to `main`. Positioning: "An extra pair of hands for your restaurant." The owner rejected opening with the salmon/20 g story and a coloured cutting-board design.
- `public/index.html`: four scroll-driven kitchen shots (positioning, food cost, stock count, invoices), food cost check, principles, founder. `public/check.html` restyled to match. Video pause control and reduced-motion support added.
- Assets in `public/film/`: Pexels 4253321, 4253352, 8908214, 8908215 (Pexels License), graded and looped; fonts Marcellus, Figtree, Caveat (OFL); portrait: owner.
- Verified locally: phone and desktop layout, video loading, calculator result. Live deployment is checked after the push.
- Open: contact address; stock count and invoice tools are not built (marked as coming); `noindex` still on; own kitchen footage to replace stock clips.

## 2026-12-08: home page changed to restaurant kitchens (owner direction)
- Owner direction: restaurant tools, starting with stocktaking and food cost, found through founder-led short videos. Where this conflicts with the Master Plan's channel strategy, this newer direction applies; the Master Plan itself is not rewritten yet.
- `public/index.html` replaced (previous version is in Git history). `public/check.html` is a new five-question food cost calculator; answers stay in the visitor's browser.
- Photos and clip: Pexels 8908214, 4253321, 4253352 (Pexels License). Portrait: owner.
- Verified locally: phone and desktop layout, calculator result. Not verified: live deployment.
- Open: contact address, voice stock count tool (not started), `noindex` still on.
Updated 2026-11-30. This is a documentation checkpoint, not a fresh code/deployment audit.
## Visual project map
```mermaid
flowchart TD
 A[Owner approval] --> B[Research and topic selection]
 B --> C[Books and verified sources]
 C --> D[Original script and voice timing]
 D --> E[Storyboard]
 E --> F[Reusable SVG / Three.js / Blender scenes]
 F --> G[Remotion / FFmpeg assembly]
 G --> H[Fact, rights and quality checks]
 H --> I[Owner approval and YouTube publish]
 I --> J[Analytics and cost report]
 J --> B
```
Four faceless channels share the pipeline; founder channel uses authentic A-roll plus relevant B-roll and graphics. Local rendering and reusable components reduce marginal costs. All publishing remains approval-gated.
## Status
| Area | Status | Evidence / caveat |
|---|---|---|
| Website | Previously merged | PR #1 reported merged; live current deployment not rechecked |
| Legacy Studio | Historical verification | README records v0.10 checks on 2026-11-24; not proof of new media pipeline |
| Media OS phase one | Needs verification | PR #2 / media-os-phase-one last known draft; inspect current head, tests, migration and preview before merging |
| Research, source engine and book library | Planned | Master Plan requirements, no confirmed implementation |
| Skills, agent team, SVG/3D library, video pipeline | Planned; local component smoke tests passed | SDXL image and Blender still render verified; animation/export and full pipeline not verified |
| Remote control, browser automation, survival library | Optional candidates | Availability, setup, costs unverified |
| YouTube publishing, analytics, revenue | Planned / unverified | No verified new channel output or revenue in this checkpoint |
| SIA | Planned | Registration not confirmed |
## Next actionable task
Resume the local workstation checkpoint below. Verify the existing animation or supersede it with a documented scripted render; export and play a short local MP4. Check PR #2 and deployment separately when working on Media OS. Do not wait for every module. No paid calls or public uploads without authorization.

## Workstation checkpoint — 2026-11-30
Evidence: owner-provided Windows screenshots, command outputs and first generated PNG in the November 29 setup session. These are local workstation results, not a fresh remote execution or deployment audit. Do not repeat passed installation checks unless a specific dependency or environment change requires it.

| Component | Verified state | Remaining work |
|---|---|---|
| Node.js | PASS — v26.13.1 responds to `node --version` | Check chosen project's supported Node versions when needed |
| npm | PASS — 11.20.0 via `npm.cmd --version` | Use npm.cmd in PowerShell; npm.ps1 was blocked by execution policy, which was not changed |
| Git | PASS — 2.56.1 installed and responds to `git --version` | Local repo clone, authentication and branch verification pending |
| Python | PASS — 3.14.2 responds to `python --version` | Dependency compatibility not tested; ComfyUI has its own Python environment |
| FFmpeg | PASS — 9.1 responds after reopening PowerShell | Actual video encode/export smoke test pending |
| FFprobe | PASS — 9.1 responds to `ffprobe -version` | Inspect first exported MP4 |
| Claude Code | CLI PASS — 2.1.332 installed and version verified | Account authorization and actual coding session pending; owner defers use until Dec 1 subscription renewal; no extra paid usage authorized |
| ComfyUI | Local server and browser UI PASS — 0.46.3, port 8188 | Programmatic queue/API integration and repeatable batch execution not implemented |
| SDXL 1.0 Base | PASS — checkpoint installed under configured shared models/checkpoints folder, detected and used | No need to download again; model commercial-use terms/asset workflow still require production review |
| First SDXL image | PASS — actual 768×768 astronaut-on-Mars PNG produced locally, seven nodes and nine links, 20 steps, CFG 8, Euler/simple, batch 1 | Runtime and peak GPU memory not measured; local workflow JSON backup supplied to owner, successful re-import not independently confirmed |
| NVIDIA RTX 4050 Laptop GPU | PASS — nvidia-smi detects device, 6 GB VRAM; observed idle/low-load snapshot ~51°C, ~3.97 GB VRAM in use; driver 591.74, driver CUDA support 13.1 | Not a sustained load benchmark; test rendering performance and memory under real workload |
| Blender | PASS — application opens (version reported 5.3.0); OptiX RTX 4050 selected, preferences saved; Cycles GPU Compute, render max samples 64 and denoise configured | Simple cube still render completed; precise render duration and GPU telemetry not measured |
| Blender animation | IN_PROGRESS — cube rotation keyframes attempted at frames 1 and 120; timeline corrected to Start 1 / End 120 | Last screenshot raised concern that Z rotation remained 360° at frame 35. Owner paused before verification. Rotation across timeline and MP4 export are NOT PASS. Saving .blend was instructed but not confirmed. Do not recreate setup from scratch. |

All completed local image and still-render smoke tests used no paid AI-generation API credits; electricity, time and subscriptions are separate costs. No end-to-end video, automated Blender pipeline, ComfyUI batch automation, commercial-quality animation, YouTube publication or monetization has been validated yet.

### Resume point and owner workload
1. Resume from the unfinished animation verification: reopen saved test project if available, confirm frame 1 Z=0° and frame 120 Z=360° (and intermediate changing values), or inspect the existing keyframes and correct only the faulty step. Stop manual experimentation once the diagnostic is understood.
2. Prefer a small deterministic Blender Python test script, reusable and run locally, to build a simple 3–5 second animation, export MP4 (or frames + FFmpeg), inspect via FFprobe and play the result. Do not require the owner to hand-model every object or wire nodes for each image. No need to finish the hand-built cube if a verified scripted smoke test supersedes it; record that decision and evidence.
3. Verify local Git workspace / correct repo, writable private output folder, supported tool versions, and Claude authorization after the owner-approved date. Media OS PR/deployment verification is a separate track, not a prerequisite for this local smoke test.
4. Implement only the first reusable scene + saved ComfyUI workflow automation and a minimal assembly pipeline. Use ChatGPT for research/script/storyboard; use Claude Code for bounded coding tasks when available; use local scripts for repeatable runs. Keep extra paid usage off unless owner explicitly approves. Measure actual coding usage, render time, peak memory, finished-minute cost, owner time and quality before scaling.
5. Production direction remains premium original content, not generic AI-image slideshows: purposeful animation, original script, verified facts, consistent art direction, strong narration/editing/sound and human approval. 9/10 is the target, not an achieved score. Existing professional 3D channels are quality references, not proof of our own automation quality.
## Budget
Indicative EUR 206/month historical planning envelope, not an approved bill. No new subscriptions to test tools. Abacus deferred. Measure total cost and prioritize existing/free components. No private financial details here.
## Handoff log
- 2026-11-29: Master Plan V2.4 consolidates approved strategy, sources/library, cost-first automation, procedural animation, agent roles, critique gates, subscription optimizer, remote/local operations and visual-first communication. Documentation only; no code or deploy validation performed.

- 2026-11-29: Added Anime Explainer technical reference and local SQLite/FTS5 operational knowledge base (both planned), six-phase business automation/evaluation workflow, AI Learning Library (25 supplied links), and standing incoming-material retention rule. No new runtime features, integrations or deployment checks. No raw archives published. Next task unchanged.

- 2026-11-29: Added event-triggered video-to-video prompt format and mixed-resolution scene-cut guidance to Master Plan. Optional technique only; Omni provider, cost and quality unverified. No software changes, paid calls or source images published.

- 2026-11-29: Added [Visual Roadmap V2.4](VISUAL_ROADMAP.md), with task dependencies and gates derived from the Master Plan; owner prefers Whimsical-style overview. Documentation only. Current next task unchanged. Update the roadmap when strategic sequencing changes.

- 2026-11-29: Added [Video Production Guide / SOP V1.0](VIDEO_PRODUCTION_GUIDE.md), covering Windows setup, tool checks, channel setup, research, script, audio-first timing, assets, animation, preview, final export, QC, private upload, explicit publishing approval and analytics. Mandatory no-skipped-step protocol for both assistants. Guide only; no installations, rendering, publishing or live tests performed. Next task remains foundation verification and first local pilot.

- 2026-11-29: Owner requested private Telegram capture inbox with topics. Documented intended manual workflow; group creation and any bot integration are not verified. GitHub remains canonical; no automatic ingestion yet.

- 2026-11-29: Owner selected public Telegram community instead of private capture group. Strategy documented; suggested broadcast channel with optional discussion group. English content and audience growth alongside founder channel. No Telegram channel created or connected by assistants; handle and setup pending.

- 2026-11-29: Added AI provider risk and sustainable unit economics rules derived from the supplied Steve Eisman interview transcript. Original upload not published; financial and market claims not independently verified. Documentation only; no investments, paid services or runtime changes. First local video pilot remains the priority.

- 2026-11-29: Owner agreed to start with Automotive Intelligence and Founder Channel, deferring the other three channels until production is proven. No change to long-term five-channel portfolio. Claude limit reset expected Tuesday per owner; no additional credits authorized.
- Automotive competitor initial desktop research: I Show Autos (https://www.youtube.com/channel/UCdjc4--GrEw6HTmpBEfp55g). Returbe dated Nov 27 snapshot reports 19K subscribers, 2.35M views and 172x recent median for $21,500 pickup video (https://returbe.com/blog/how-to-find-viral-youtube-videos). Separate Zolotube snapshot https://zolotube.com/channel?id=UCdjc4--GrEw6HTmpBEfp55g shows daily uploads, recent ~14–15 minute videos and large dispersion in views. Direct YouTube fetch blocked; actual footage, AI workflow, comments and monetization unverified. Proposed angle: US affordability, truck market, technology and verified price comparisons; original narration, licensed visuals, Python/FFmpeg charts and selective 3D. No fabricated prices or footage. Additional references https://www.youtube.com/@electricviking and https://www.youtube.com/@EngineeringExplained for topic discovery and evidence-led explanations respectively. First video topic not yet approved. YouTube AI/inauthentic content guidance: https://support.google.com/youtube/blog/356734251/response-to-creator-questions-about-ypp-policies-july-2025?hl=en-AU .

- 2026-11-29: First local SDXL image generation PASS (owner-supplied PNG with embedded workflow and prompt metadata inspected). ComfyUI 0.46.3; SDXL 1.0 Base; 7 nodes, 9 links; 768×768, batch 1, seed 0, 20 steps, CFG 8, Euler/simple, denoise 1. PNG visually verified. No external generation API used in the workflow. Runtime and GPU memory measurements pending; Blender render test and Claude account authorization pending (owner defers Claude until Dec 1). Workflow JSON extracted as local backup; original image not uploaded to public repo.

- 2026-11-30: Consolidated November 29 workstation progress, remaining animation blocker, next local MP4 test and owner workload/cost constraints. No new execution or deployment performed by this documentation update.

## Channel identity checkpoint — 2026-11-30
- Owner-provided YouTube channel-switcher screenshot shows seven channels created/present. The approved identity, niche mapping, reserve status and launch priority are maintained only in the [canonical channel registry](MASTER_PLAN.md#canonical-youtube-channel-registry--owner-approved-2026-11-30). All agents must use it instead of historical naming prompts or competitor references.
- This is a documentation and owner-reported channel setup checkpoint, not an API verification, monetization check, video production or deployment. Exact handles and channel IDs remain unverified. Next channel task: prepare original brand identity for the two launch-priority channels while continuing the existing local video pilot; no additional channel creation or paid tooling is required by this update.

- 2026-11-30: Owner explicitly made cinematic visual quality mandatory for all active channels and public visual assets. Added cross-channel standard to Master Plan, AGENTS.md, CLAUDE.md and final production QC in the SOP. This is a documentation update only; no new assets, software functionality, video quality result, production test or paid usage is claimed. The next local production pilot remains unchanged.

## 2026-12-09 — FODRYX v1 app built (separate repo agristilks-ai/fodryx, branch `app-v1`, commit eae2f40)
- Owner approved the new FODRYX phone design (design canvas "FODRYX app screens") and a 30-day free trial (no card, 100 AI invoice reads).
- Built: email/password accounts + kitchen, AI invoice reading (photo or PDF, Workers AI), review screen with "kg or boxes?" questions, saved invoices, price alerts (≥3 % change, newest per product).
- Verified locally only (wrangler dev, local D1, mocked AI): signup/login, read → review → save, alert +12 % after second invoice, CSRF header and auth checks, UI screenshots at 390 px, no page errors.
- Not verified: real Workers AI reading quality (needs owner's Cloudflare account), deployment, production D1.
- Blocked/next: owner must create/allow the D1 database and deploy on his Cloudflare account; then test with 3–5 real invoices. Later modules: voice stock count, recipe cost, waste log, Claude connector. No payments built yet.

## 2026-12-09 — Resource: "Restro Grow" promo video transcript (owner shared)
- All-in-one restaurant growth platform (India-style market cues: WhatsApp CRM, zero-commission direct ordering). Front-of-house/marketing: own ordering site, QR menu, loyalty tiers, automated WhatsApp messages (welcome, feedback, birthday, win-back), social post templates with AI captions, AI Google review replies, POS + sales-driven inventory, reports, reservations. Sold via "book a demo".
- Relevance: competitor category, not a FODRYX competitor (FODRYX = back-of-house costs: invoices, price alerts, stock, recipes). Supports the "AI marketing" video direction (review replies, win-back messages are topic candidates). No pivot; no action without owner decision.

## 2026-12-09 — Fresh content ideas (owner asked for non-hospitality ideas)
- "AI Town" pilot: 5 AI characters with private goals, one simulated day, story told as a 60 s vertical episode (isometric village, dialogue bubbles, captions, generated music, no voice). Delivered to owner as a pilot file; working files outside repo (/home/claude/aicity). Not approved as a channel; no new niche without owner approval. Local TTS download was blocked, so no narration yet.
- Owner shared Ethan Chlebowski Shorts as a possible direction: recipes that mix tasty food with less meat. Not reviewed in detail; awaiting owner decision.

## 2026-12-11 — Food Ledger 60 s style test (owner asked to try faceless again)
- Owner said 3D attempts never reached his bar; test uses only graphics that he previously approved in style (count-ups, line chart, text reveals), no 3D, no voice (no TTS available), generated music.
- Data verified: Statistics Norway table 03024, week-26 export price of fresh farmed salmon (2005 NOK 26.57, 2015 40.94, 2022 93.13, 2025 68.74); Norwegian Seafood Council release 6 Jan 2026 (2025 seafood exports NOK 181.5 bn, 2.8 Mt, US tariffs 15%+).
- Not approved: Food Ledger is still "deferred" in the Master Plan; owner has not confirmed a priority change. Open: voice solution (local TTS blocked; paid TTS needs owner approval), stock footage (needs per-file download approval).

## 2026-12-12 — YouTube niche economics research (owner request: deep, sourced)
Status: research only; no channel, budget or plan change approved.
Verified findings (sources: AIR Media-Tech real YouTube Studio RPM study via overseeros.com/onetube.io; YouTube Help monetization policy; YouTube blog YPP 2027 update):
- Measured median RPM (3,595 monetized channel-months, May 2025–May 2026): Education & Science $10.22; Transport $5.69; all-niche median ~$2.30; Food & Cooking $2.25; Gadgets & Tech $2.33.
- Implication: registry niches Curious Matter (science) and Motor Thesis (automotive/transport) sit in the two highest measured-RPM categories; Food Ledger is near the median.
- YouTube "inauthentic content" rule (July 15, 2025): templated, mass-produced, interchangeable videos and generic AI content are ineligible for monetization.
- From Feb 1, 2027 new YPP applicants need 8,000 qualified watch hours in 365 days (was 4,000) or 20M Shorts views in 90 days. Each new channel must clear this separately, which argues for focusing on one faceless channel until it qualifies.
Limitations: listicle growth percentages (e.g. "+340% AI tools") are tool-vendor marketing, not used. Per-channel competition analysis for automotive and science sub-niches not yet done.
Next: owner decision on which single faceless channel to pilot; then sub-niche competition scan (outlier videos from small channels) for that channel.

## 2026-12-12 — Krakatoa documentary format test (YouTube, education/science)

Status: owner approved the look of a 36 s demo ("shis ir labi"). Not published.

- Narration: full approved script "The Loudest Sound in History: Krakatoa, Minute by Minute" (~12.7 min) voiced with open-source Kokoro TTS (voice am_michael, Apache-2.0), run in the cloud workspace, $0.
- Format chosen by owner (option C): real 1883 archive photo on a desk of torn clippings → ink-bleed transition → AI redraw of the same photo in ink-and-watercolour style → AI motion; fast cuts with Ken Burns moves on further archive photos, date stamps, hand-lettered captions, count-up numbers.
- Archive sources (Wikimedia Commons, public domain by age): May 1883 eruption photo (KITLV 5888), Royal Society 1888 lithograph, Tropenmuseum aftermath photos (Anjer, Merak, Berouw boiler, coral block), PSM 1884 chart, Houghton twilight plate, LA Herald article (c. 1900, not labelled as 1883).
- Paid services (owner-approved, Runpod public endpoints): Qwen Image Edit 2511 $0.02/image, Seedance 1.5 Pro I2V 480p $0.12 per 5 s. Test spend: $0.44 of owner's balance. Runpod API key is endpoint-only and stored outside the repo.
- Estimated cost for a full 13 min video at 720p: about $10–15 (≈40 AI clips + redraws), rest is free code animation.
- Limitations: test clips are 480p (soft); Seedance 1.5 is deprecated on Runpod; Wikimedia rate-limits downloads; channel slot in the registry not yet decided (Curious Matter is the closest match) — needs owner decision before any publishing.
- Next: collect archive images for all script parts, shot list, owner approval of the exact spend, render full video.

## 2026-12-12 (evening) — Krakatoa full video v1 rendered (not published)

- Output: 12:44 min, 1080p master + 720p preview + CMX3600 cut list (123 shots) for DaVinci Resolve. Loudness -14.8 LUFS integrated. Files kept in the cloud workspace and sent to the owner; not in the repo.
- Assets: 34 AI motion clips (Seedance 1.5 Pro 720p via Runpod), 35 AI drawings (Qwen Image Edit 2511 / Qwen Image t2i), ~40 archive images (see docs/productions/krakatoa-image-sources.md), code-animated globe/clocks/charts.
- Spend: about $10.40 total on Runpod (owner-approved up to ~$11.50). Owner said the cost is high: next videos target $2-3 (8-10 AI clips, rest archive + code animation).
- Code: tools/krakatoa/ (engine.py, edit.py, aud.py) — compositor, edit list, soundtrack.
- Known limits: AI drawings are not historical records (labelled only archive photos as "Real photograph"); some AI scenes show a distant volcano; text cards are simple; channel slot still to be decided by owner before any upload.
- Next: owner review of the cut; decide channel (Curious Matter fits); thumbnail; publishing only with owner approval.

## 2026-12-12 18:43 — Krakatoa v2 uploaded to YouTube by the owner (Curious Matter)

- v2 uses HyperFrames library graphics (split-flap dates, route map, data charts, kicker lower thirds, part titles); thumbnails A/B/C and channel brand assets in assets/brand/curious-matter.
- Upload done by the owner (not verified by Claude: URL, settings, schedule). Recommended: not made for kids, altered/synthetic content = yes, Test & compare thumbnails B + C.
- Next: weekly cadence; candidate topics Mont Pelée 1902, Halifax Explosion 1917, San Francisco 1906, Tunguska 1908. Target cost $2-3 per video (8-10 AI clips). Track first 7-day stats (CTR, average view duration) before the next script.

## 2026-12-12 evening — photoreal AI test on own Runpod pod + niche research

- Pod: 1x L40S, Runpod official ComfyUI 0.46.0 template ($1.11/h), container disk only. Models installed via ComfyUI-Manager v2 API: Wan 2.2 I2V 14B fp8 (high/low) + lightx2v 4-step LoRAs, umt5 fp8, Wan 2.1 VAE; Qwen-Image fp8 + Lightning 8-step LoRA. Pod STOPPED after test (no volume, models must be re-downloaded next time, ~3 min).
- Measured: Qwen-Image 1664x928 still 12-30 s; Wan 2.2 I2V 1280x720, 81 frames (5 s @16 fps) ~193-209 s => ~$0.06 per clip. Test reel: 5 Johnstown 1889 shots, quality close to Patrick History Remaker. Test cost ~$0.70.
- Workflow code: tools/photoreal/comfy_client.py (set COMFY_URL; password from env/secret, never committed).
- Network notes: rest.runpod.io returns 502 through the session proxy; pods were created via the console in the owner's built-in browser. *.runpod.net proxy works for ComfyUI (basic auth).
- Niche research (YouTube search, top 40 videos >20 min uploaded in the last year, view-ranked): disasters 126M views/29 channels with 100K+; prison escapes 56M/29; wilderness survival 42M/30; heists 40M/31; shipwreck survival 27M/23; mountain tragedies 25M/25; submarine disasters 17M/34; polar expeditions 17M/20; ancient-city AI reconstructions 8M/9; piracy, vikings, megaprojects weak.
- Proposal to owner (not yet decided): Curious Matter keeps archive+drawn disaster videos; Last Instinct (registry: Animated Survival) starts photoreal 30-min true survival stories (Shackleton, Essex, submarine rescues).

## 2026-12-13 Kursk (Last Instinct) progress
- Owner decisions: Kursk is the first video; long-form length ~25 min on all channels (Master Plan updated); real archive footage first, AI second (production guide).
- Voice: tested Chatterbox and Maya1 on own Runpod L40S pod (migrated to gz1u55scbitph9, ~20 min, ~$0.40; Higgs Audio V2 failed: HF tokenizer format changed). Owner chose Kokoro am_michael; pronunciation fixes in tools/tts/kokoro_fix.py.
- Script: docs/productions/kursk-script.md (parts 0-9, ~3,100 words), rendered narration 21.8 min (tools/tts/render_script.py). Sources in kursk-research.md plus Sidon (Wikipedia/Hansard), salvage (Mammoet, RFE/RL), AS-28 (Wikipedia, Dawn), families (RTE, RFE/RL).
- Runpod: pod stopped; account showed a low-balance warning (<$5) on 2026-12-12. Visual generation (~$5-14) needs a top-up and owner approval.
- Next: owner listens to narration draft; shot list; archive footage search (NOAA/NASA/NARA); then AI shots on pod.
- 2026-12-13: Last Instinct graphic style frames (5) made locally at $0: flip clock over NASA MODIS Barents image (public domain), seismograph (oscilloscope block, NORSAR times), Kursk-to-Norway map (land mask from NOAA GLOBE via global-land-mask), compartment diagram, handwritten note line. Scripts in tools/lastinstinct/. Awaiting owner approval.
