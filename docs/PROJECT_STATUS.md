# TILKSWEB — shared project status

## 2027-01-01: Carousel maker on tilksweb.com (branch site/carousel-maker, not merged)

- Owner direction: build a product in the spirit of motionmediastudios.io (AI social posts, customer brings their own AI) and put it on TilksWeb. First version covers carousels only.
- New `public/carousel/`: 8 own looks drawn on canvas, brand name, logo, colors, photos, a copyable question for the visitor's own AI with a parser for the answer, 1080x1350 JPG export. Runs fully in the browser: no backend, no AI cost for us. Fonts self-hosted (all OFL).
- Home page: nav link and one section; privacy text and sitemap updated. Automation offer unchanged.
- Verified in Chrome at 390 and 1280 px: no overflow, no script errors, paste, fill, save and reload work. Not verified on a real iPhone.
- Skills: tilksweb-design-system, frontend-design, web-design-guidelines.
- Open: owner yes to merge, test on his iPhone, price and payment, more looks, demand not proven yet.

## 2026-12-29: tilksweb.com rebuilt for AI automations (owner approved publishing 20:55)

- Owner direction: build an automation business for small businesses; content alongside it as Shorts only, no long-form for now. The "income after 45" page is replaced. The Master Plan is not updated yet.
- `public/index.html`: new page, owner's photo kept (`public/img/agris.webp`, same portrait, smaller file). Hero, interactive example with three jobs and a yes/no approval (made-up data, labelled as such), which jobs fit, 3 steps, about, FAQ, mailto enquiry. No prices, no invented clients; the FAQ says there are none yet. Legal kept, privacy text adjusted.
- Verified before publishing: 390 and 1280 px, no horizontal overflow, no script errors, example buttons work. Skills: tilksweb-design-system, agris-voice, frontend-design, web-design-guidelines.
- AI team skills saved by the owner: team-researcher, team-writer, team-checker, team-manager. Not run yet.
- Open: no real automation exists behind the example yet; choose the first one from demand data; PR #19 (books, docs only) awaits the owner.

## 2026-12-27: TilksWeb back to the founder channel, "income after 45" (owner approved publishing 23:08)

- Owner direction: build a business through YouTube on the theme "earning money after 45", on camera, using the existing TilksWeb brand. Matches the Master Plan founder channel ("Building an AI Business After 40"). Owner asked to redo the site ("Pārtaisīt").
- `public/index.html`: ad-studio offer, prices and packages removed; same dark design kept. New: founder hero, starting numbers dated 27 Dec 2026, why, planned videos, free plan by email (mailto, plan not written yet), honesty rules, FAQ. Privacy text adjusted.
- Verified: vidIQ shows @tilksweb with 82 subscribers and 0 public videos; screenshots at 1440 and 390 px, no horizontal overflow, no script errors.
- Known: tests/party.test.mjs fails before and after this change (its page was removed on 2026-12-23).
- Open: newsletter signup still paused (needs double opt-in and unsubscribe); update the numbers by hand.

## 2026-12-23 (later): tilksweb.com rebuilt as AI video ad studio page (branch site/ai-ad-studio, not deployed)

- 2026-12-23 18:46 (owner): public YouTube stays on the 72 angels vs demons series only; product ideas learned from Mind and Magick (audio programs, meditations, bundles, free lead magnet, Gumroad library app instead of an own app, print-on-demand merch) go into Patreon so the channel is not mixed.

- 2026-12-23 18:29 (owner agreed): build one online business around The Goetic Archive, in this order: 1) channel, 2 episodes a week plus TikTok Shorts; 2) Patreon and digital seal cards; 3) 72 angel meditations (owner's cloned voice, Gregorian bed); 4) printed 'The 72 Seals' oracle deck via print on demand; 5) website and app (daily card, meditations). Silvabus waits for company registration. Content framed as history and legend, no promises that rituals or cards work. Blender studio kit for the channel prepared as a prompt for the channel chat.

- 2026-12-23 evening: niche research for faceless channels done, data in docs/research/niche-research-2026-12-23.md (33 channels, recent-upload medians, RPM by niche). Waiting for owner to pick niches; nothing created or published.

- 2026-12-23 16:25 (owner decision, "mēs ar to nenodarbosimies, paliekam pie faceless kanāliem"): the AI video ad studio direction is dropped; focus stays on the faceless YouTube channels. PR #15 (Master Plan V2.5 ad studio) must not be merged. tilksweb.com is still live with the ad-studio page from PR #16 (75d4c72); owner said 16:26 to leave it as is for now ("Lai ir. Ja vajadzēs, tad uzmanīsim"). Ad tests kept outside the repo (TilksWeb/ads: pocket watch, wine 15 s, product turntable). New skills from this work stay useful for channel graphics: cinematic-camera-movement, blender-camera-rigging, cinema-prompt-library.

- 2026-12-23: Superside-style light restyle reverted on owner request ("nee atstaj visu manu dizainu"); dark design kept, mobile overflow of Work placeholder fixed (390/390 verified). Owner approved ("aiziet taisi"); PR #16 squash-merged as 75d4c72 and verified live on https://tilksweb.com/ (new headline, packages, FAQ present).
- New `public/index.html`: hero with example brief and film-strip, problem, Work (honest "first films in production" placeholder, no fake work), Packages (owner must confirm prices/terms), 4-step process, client-ad rules, founder, FAQ, mailto enquiry with prefilled brief, legal + privacy kept from the previous page. Other pages untouched.
- Skills applied: tilksweb-design-system, frontend-design, web-design-guidelines (skip link, scroll-margin, reduced motion, pause for the looping strip, theme-color, font preload).
- Verified: screenshots at 1440 and 390 px, no horizontal overflow.
- Owner direction (same day): the whole site serves the ad business only. Removed from public/: learn/ (27 Claude guides), agent/ (German n8n guide), call/ (Cal.com booking), party/, check.html, guides/ (PDF/JSON), film/ (old restaurant clips), editorial.html, privacy.html. Added public/_redirects (301 to / or /#start, /#privacy). Sitemap now lists only /. Privacy text trimmed to match (no guides, no booking). Files remain in Git history. functions/api (guide.js, subscribe.js) left untouched.
- Open: owner approval of copy and prices; FAQ "can use in paid ads" depends on seeddance.io terms; showreel to replace placeholder; merge to main only after approval.

## 2026-12-14: tilksweb becomes a German AI automation brand (owner direction)
- Owner direction (overrides earlier restaurant positioning and the "English channels only" line for this brand): TILKSWEB is a German-language, faceless YouTube channel (screen recording + AI voice) about AI automations with n8n, for beginners in Germany. Money: ready n8n templates first; custom builds only in writing by e-mail, no calls; Skool community starts free, paid level later; blog with affiliate links.
- `public/index.html` replaced with a German cinematic page: animated workflow hero, scroll-driven 4-step section, video series, templates, blog (with affiliate disclosure), free community, founder section (photo, name Agris Tilks, LinkedIn), build-for-you via e-mail, Impressum and Datenschutz (in-page, `#impressum`, `#datenschutz`). Fonts self-hosted in `public/fonts/` (Fontsource, OFL); no Google Fonts, no cookies, no tracking. `noindex` removed.
- Owner approved the preview and deployment to `main`. Old files (`film/`, `check.html`, `privacy.html`, Studio) left untouched.
- Later 2026-12-14: research (vidIQ, Skool) shows German AI-automation market is active (Everlast AI 425k, Julian Ivanov 82.5k subs; free Skool groups ~11-14k members; paid ~$39-84/month). Demand for "n8n tutorial deutsch" is falling (-60%), "ki automatisierung" (+40%) and "ki agent bauen" (+86%) are rising.
- Owner reference: Goretska AI (fully AI-made, 17.5k subs in 3 weeks; one 22-min video 1.06M views). Owner chose the white/yellow look for the channel (karaoke captions, zooms on clicks, yellow highlights); site stays dark. Shorts cut from each long video for YouTube, TikTok, Instagram, Facebook. AI clone of the owner postponed until after 5-10 videos.
- Verified: n8n runs locally in the cloud workspace (Node 24 from npm, native modules rebuilt) and screen recordings can be made by Claude with Playwright; current UI uses "n8n Form" and "Publish" (script wording to be updated).
- Blocked: free German TTS voices need owner to allow huggingface.co and us.aws.cdn.hf.co in Claude settings.
- Voice decided (owner, 2026-12-14, final): ElevenLabs (owner's Creator plan via ElevenLabs MCP, 50% MCP discount) designed voice "TILKSWEB Stimme" (voice_id NJurSJPhy76OASo3JVA1), model eleven_v4, language_code de, stability 0.75. Tone: plain, normal, calm; no cheerful fillers ("Okay, schau mal", "Komm, ich zeig's dir"), no audio tags. ~107-141 credits per ~250 characters; full EP01 ~3,000 credits. ElevenLabs returns word timestamps (use for karaoke captions). Earlier vidIQ "Ben" choice superseded.
- EP01 script draft v1 done (docs/tilksweb-de/EP01_n8n_ki_agent_script.md). Next session: tune script text with owner, then voiceover (~196 vidIQ credits, needs approval), Claude-made screen recordings in local n8n, white-style edit.
- Open: confirm `info@tilksweb.com` receives mail (Impressum and contact use it); Skool link (button says "bald offen"); first video: German voice samples, OBS setup, n8n + OpenAI accounts.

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

## 2026-12-15 — TILKSWEB DE EP01 (n8n KI-Agent) full draft cut
- Script v2 rewritten for pacing after studying two top German AI tutorials (demo-first hook, open loop, 4-step roadmap, mini-payoffs, live test, CTA). ~700 words.
- Voiceover: ElevenLabs "TILKSWEB Stimme" (eleven_v4, de), 4:48, 2,226 credits (owner-approved).
- Edit: HTML motion-graphics + real local n8n screenshots (canvas, node panels, real published form + real submissions), camera moves, highlights, cursor, karaoke captions, synthetic SFX; 1080p25, 4:48. Resolve bundle (FCPXML + media) delivered to owner.
- Limitation: the agent's answers/sheet row in the test section are visualised, not a live run (no OpenAI/Google credentials connected). Red credential warnings visible on two nodes. No background music yet.
- Status: draft delivered, awaiting owner review. Next: owner feedback; real run once owner connects OpenAI key; music; Skool + template before publishing (CTA).

## 2026-12-15 — TILKSWEB DE lead magnet per video (owner direction: "PDF guide under every video, collect emails")
- Added /agent landing page (German, white/yellow) with email + explicit consent checkbox + honeypot; on submit shows PDF guide + n8n template download.
- functions/api/guide.js stores (email, guide, consented_at) in D1 table guide_leads (migration 0002; table created in sooloo-db via Cloudflare D1). Unit-checked locally (valid/invalid email, missing consent, unknown guide, honeypot).
- Files: public/guides/tilksweb-guide-01-ki-agent.pdf (6 pages), public/guides/tilksweb-ki-agent-vorlage.json (import-tested in local n8n).
- Datenschutz section 5 added (consent, confirmation mail before any newsletter, withdrawal). Open: no email sending/double opt-in yet — do not send marketing mail until a confirmation + unsubscribe flow exists.
- Pattern for next videos: add an entry to GUIDES in functions/api/guide.js + /<slug>/ page + PDF.

## 2026-12-15 — TILKSWEB EP01 v2 polish (owner: "looks cheap" → fix everything)
- Video v2: Phosphor icon set (MIT) instead of emoji, warm animated background + grain/vignette, browser-frame with 3D tilt for n8n screens, blur motion on entrances, dark caption bar. Audio: ElevenLabs music (120 s instrumental, loop-crossfaded, ducked under voice) + 6 SFX (whoosh, click, pop, impact, typing, ding) — 948 credits, owner-approved; reusable for all videos (kept outside repo).
- Owner verdict on v2: "ok for the first video".
- /agent page redesigned (gradient/glow, icon list, floating PDF cover, gradient CTA, trust line, mobile layout checked at 390 px); PDF cover redesigned (tilted n8n screenshot). Live form submission still to be tested by owner.

## 2026-12-15 07:28 — OWNER DIRECTION CHANGE (TILKSWEB YouTube)
- Latest explicit owner direction (overrides the German faceless plan from 2026-12-14/15): channel content in **English**, **owner narrates with his own voice**, **face cam in a corner** over screen/graphics, **expert-style tutorials**, topic widened to **everything AI** (tools, agents, automations).
- German EP01 assets (script, ElevenLabs voice, v2 edit, /agent German lead page + PDF) are kept as reference; reusable: edit pipeline, icon set, music + SFX pack, n8n demo workflow/screens, lead-magnet mechanism (D1 guide_leads).
- Next: English EP01 script written for the owner to read (teleprompter-friendly), owner records face + voice, Claude builds screen/graphics edit with face-cam corner; then English lead page + PDF.
- 2026-12-15 07:37 owner direction: the owner learns hands-on (he runs the tests himself, Claude guides step by step) and the goal is to build an **AI agency** on top of the channel. This explicitly overrides the earlier "no client agency pivot" rule in AGENTS.md for TILKSWEB. Model: YouTube tutorials → lead magnets/email list → inbound clients for done-for-you AI automations (no cold outreach, no sales calls; written requests only, as decided 2026-12-14).
- 2026-12-15 09:38: Style reference = Rakhul Karthick (@rakhulkarthick, analysed via vidIQ watch of Fe0GwlXTxr8): face cam rounded-rect bottom-left, full-screen recordings, paper-tag chapter cards, 3D metaphors, one shared test project per video, per-section intro→install→test→verdict. TILKSWEB adds captions, zooms, music/SFX, yellow/black identity. three.js 3D sample (filing cabinet + 5 skill cards + paper tag, rendered headless) **approved by owner**. EP01 (EN) = "5 Claude Code Skills Worth Installing First" (grill-me, frontend-design, stop-slop, document-skills, skill-creator); owner runs the tests himself with step-by-step guidance; records face+voice on phone (wired headset), screen in OBS, sentence by sentence. Free 15-min call booking via Google Calendar appointment schedule (Mon–Thu 13–18 Oslo) — owner to create, link pending.

## 2026-12-15 — tilksweb.com homepage switched to English
- Owner request: convert the website to English (follows the 2026-12-15 pivot to English, owner voice, broader AI).
- `public/index.html`: all copy translated; `lang="en"`; hero now "AI that works for you" (Claude, n8n, agents); video list updated (EP1 "5 Claude Code Skills Worth Installing First", then website, first agent, Gmail agent — all marked "soon"); templates now include the planned Claude Code skills cheat sheet; Impressum → "Legal notice", Datenschutz → "Privacy policy" (same facts, GDPR article references). Anchors renamed (#learn, #templates, #build, #about, #legal, #privacy); old German anchors redirect via JS.
- `public/agent/index.html`: only links updated to the new anchors; page itself is still the German guide (needs an English guide/cheat sheet before translating).
- Verified locally: no German strings left, no JS errors, desktop hero screenshot OK.
- Not done yet: "Book a free 15-min call" button (waiting for owner's Google Calendar booking link); English lead page + PDF.

## 2026-12-15 — Owner decision: finish TilksWeb EP01 first
- Rule agreed: no new channel/topic until one video is published. Focus: TilksWeb EP01 "5 Claude Code Skills".
- Idea parking (not approved for production): occult/mystery channel — research after EP01 is published.
- Filming constraint: no proper lighting until ring light / home next week. Plan: record screen (OBS) + voice now; face-cam clips later (face cam is ~5% of screen time in the reference style).

## 2026-12-15 — /call booking page (branch `call-booking-page`)
- Owner direction (interview with Claude Code, supersedes the "Google Calendar appointment schedule, Mon–Thu 13–18" note and the "no sales calls" line above): free 15-minute calls for **both** clients and learners, booked through **Cal.com** (free plan; Google Calendar appointment schedules allow only one booking page on a personal account). Google Meet for both. English only.
- Cal.com account `cal.com/tilksweb` (calendar connected through the Google Workspace mailbox, Meet default, dark booking theme; custom brand colour needs the paid Teams plan, so the embed sets the orange instead):
  - `tilksweb/build` "Get something built": schedule "Clients" Mon–Thu 14:00–18:00 Europe/Berlin (= Oslo time), 10 min buffer after, 12 h minimum notice. Questions: "What would you like automated?" (required), "Company or website" (optional), "Budget range" (optional: Under €500 / €500–2,000 / €2,000+ / Not sure yet).
  - `tilksweb/learn` "Get help learning": schedule "Learners" Thu 14:00–18:00, same buffer and notice, max 3 bookings per week. Question: "What are you stuck on?" (required).
  - Default 15/30 min and Secret event types hidden.
- `public/call/index.html`: new page (dark site style, founder photo, two cards, "what happens next", privacy note). Cal.com popup embed is loaded only on the first click (no third-party code before that); without JS or if cal.com fails, buttons open the booking page in a new tab.
- `public/index.html`: "Book a call" in the nav (desktop), "Book a free 15-min call" button in #build, privacy section 3 mentions the call page, new section 6 "Booking a call" (Cal.com + Google Calendar/Meet, Art. 6(1)(b), US transfers, booking data deleted 12 months after the call unless a project starts), later sections renumbered.
- `public/privacy.html` (old restaurant-era policy with rusty@) now redirects to `/#privacy`; contact address everywhere is info@tilksweb.com (owner choice).
- Verified locally (python http.server): /call desktop and 375 px layout, both popups open with correct event, slots and Meet; no console errors; homepage #build button at 375 px.
- Not verified: Cloudflare preview and live deploy (after PR merge); a real end-to-end test booking (owner).
- Owner confirmed (2026-12-15): Thursday shared by client and learner slots and no Friday slots is intended.

## 2026-12-15 — Homepage layout v2 (PR #12, merged)

**Owner direction:** rebuild the homepage with the section layout of the reference site shiney.ai. Keep all tilksweb colours, images and the logo unchanged; change only the layout.

**What changed (`public/index.html`):**
- Hero is now centred, with an all-caps headline and a dashed "Book a free 15-min call" pill.
- New "AI can take work off your plate" section: the animated workflow plus an accordion.
- New time calculator: sliders for times/day, minutes and people, giving hours per month. It is the visitor's own estimate and makes no performance claims.
- "How it works": 3 numbered steps.
- Full-width orange community band.
- "Tasks people hand to AI first" icon grid.
- YouTube, templates and blog are kept, restyled.
- "Why work with tilksweb" checklist.
- About (photo kept), final call CTA, and a floating "Book a call" button.
- The sticky 4-step scroll film was removed; its content is covered by the workflow and the steps.
- Legal notice and privacy text are unchanged.

**Branch base:** built on top of `call-booking-page` (PR #11), so the /call links stay intact.

**Verified:** checked locally on desktop at 1536px and mobile at 375px. All sections render, there is no horizontal overflow, and the calculator updates.

**Reference recorded:** shiney.ai is a US SaaS for "lead reactivation". An AI texts and then calls old or lost leads over SMS and voice, and books meetings. It targets home services and e-commerce and is priced on results. The idea is noted only as an idea. Building it as a client service would conflict with "no client agency pivot / no new niche without owner approval" and needs an explicit owner decision.

**Merged and live (2026-12-15):** owner said "merge". Before merging I merged `main` into the branch and resolved conflicts. I ported the concurrent homepage audit fixes into the new layout: selection colour, scrollbar colour, nav and footer tap targets, video cards as `<article>`, ember canvas paused off-screen, and the hero and CTA copy. PR #12 was merged by Claude in the owner's browser at the owner's request. tilksweb.com served the new homepage about 45 s later (checked for "hidden hours"), and /call returned 200.
**Open (design-system rule):** the 13 section icons on the homepage are hand-drawn SVGs. The tilksweb-design-system skill requires Phosphor icons only. The owner chose to merge first and swap the icons in a follow-up (`homepage-phosphor-icons`). The swap needs the owner's OK to download `@phosphor-icons/core` (npm, MIT, about 6.5 MB) to a temp folder.
**Also open:** the h1 size and the removed sticky "film" section differ from the design-system skill, but match the owner-approved shiney-style layout. The skill file should be updated to match.

**Idea parked (owner decision 2026-12-15): referral programme.** Reference: shiney.ai/referral, which pays partners 10–20% recurring on every appointment or sale from a referred company. Its income figures are unverified marketing claims. Owner chose not to add a referral programme now. Revisit once "Done for you" has real clients and a known project price. Preferred shape at that point: "refer a business, get X% of the first project", with sign-up by email or form and no income promises.

## 2026-12-15 — Edit skill proposed: tilksweb-screen-share-edit
- Owner asked that shared third-party skills actually get used. Proposed one owner skill (account-level, SKILL.md only) combining the useful rules of youtube-premium-edit (screen card + face card layout, last-take-wins cut, zoom/mark speed limits, 4 s pace gate, privacy frosting, sound ducking/loudness, render colour tags) with the approved TilksWeb look and our free local pipeline. Status: shown to owner for saving; not verified as saved.
- Rule agreed for future incoming material: each item is classified as (1) into an owner skill, (2) ideas/notes, or (3) not suitable, with the reason.

## 2026-12-15 — Homepage audit + fixes (impeccable audit, design-system skill, competitor copy study)
- Noted concurrent owner work: `/call` booking page with Cal.com (commit 6afca9b) — kept intact.
- Audit findings fixed in `public/index.html`: nav primary button "Join free" pointed to a not-yet-open community → now "Book a call" (/call); duplicate nav link removed. Hero CTAs were two dead ends (unreleased series, unopened community) → "Book a free 15-min call" + "Watch the series"; ▶ text glyph replaced by an SVG icon. Hero gains honest credibility line (built in public by a chef who doesn't code). Done-for-you lead rewritten problem-first. Nav and footer links had touch targets 18–22 px tall → padded to ≥44/46 px. Video cards were links to their own section → plain articles. Themed text selection and scrollbar. Ember canvas animation pauses when the hero is off screen.
- Verified locally (Playwright, 390 px and 1440 px): no JS errors, no horizontal overflow, no tap target under 24 px; screenshots checked.
- New owner skill proposed: `tilksweb-design-system` (web look + video-graphics look + copy rules from a study of nicksaraev.com, liamottley.com, nateherk.com, morningside.ai, RoboNuggets Skool page). AGENTS.md routing updated.
- Open: tone-of-voice skill needs 5 real owner scripts/recordings; mobile nav has no menu (only the Book a call button) — acceptable for now.

## 2026-12-15 — TilksWeb Instagram carousel pipeline (following the owner-supplied Albert transcript, free tools)
- Instagram @tilksweb created by owner (Creator) and connected to vidIQ (oauth, canPublish true). Owner allowed pbs.twimg.com and mcp.vidiq.com for the workspace.
- Steps done: (1) X research in owner's signed-in built-in browser, 10 → 5 topics; (2) 5 carousel scripts from original sources, facts checked (unconfirmed "43,000 agents" replaced by Anthropic's official 6× agent-hours figure); (3) hooks rewritten from a vidIQ Instagram outlier study (~5 credits; outliers were Reels, not carousels); (4) images from source posts on X with credit; (5) 5 carousels (34 slides, 1080×1350, dark + orange) rendered locally with HTML/Playwright. Poppy (used in the transcript) not adopted: annual plan only.
- (6) Claude widgets carousel (7 slides) drafted via vidIQ and published on owner's explicit "yes" (postId d78dc08c-…); status still "submitted" in vidIQ's queue at last check — confirm the live link next session.
- Next: owner reviews remaining 4 carousels; then steps 7–8 of the transcript (turn the workflow into a skill, daily scheduled run with owner approval before each post). Private working files stay outside the repo.

## 2026-12-15 — Instagram daily carousels
- First carousel LIVE: Claude widgets — https://www.instagram.com/p/Dg-o0UhCQKt/
- Drafts in vidIQ (awaiting owner yes): Skydive (15 Dec 21:00), Vite CVE (16 Dec 09:00), Anthropic 6x (16 Dec 18:00), Trainer app (17 Dec 09:00).
- Owner instruction: check X every day, ≥2 carousels/day. Runbook: docs/content/DAILY_CAROUSELS.md; builder: tools/carousel/carousel.py (tested, renders 1080x1350 JPEG).
- Posted / drafted topics: claude-widgets, chatgpt-skydive, vite-cve-2026-140097, anthropic-agent-hours, trainer-zero-code-app, claude-code-voice, passenger-csharp-ide, gemini-live-duplex, anthropic-rust-sdk.
- 2026-12-16 run (scheduled task fired late, 11:55 UTC, so 12:00 Berlin had passed): owner approved in chat; both scheduled in vidIQ (Instagram) for 16:00 and 19:00 Europe/Berlin, status "scheduled", 0 credits.
  - claude-code-voice (7 slides, dark): source @ClaudeDevs on X 2026-12-15, vidIQ postId 1e4db490-3249-461c-a9db-2ffe24ad30a0, planned 16:00 Europe/Berlin.
  - passenger-csharp-ide (6 slides, light free-on-GitHub style): source github.com/Zaneris/passenger (MIT, README claims), GitHub Trending daily ~1.6K stars, no $ comparison used; vidIQ postId 093f96d4-df39-464c-ab29-d175aa89083e, planned 19:00 Europe/Berlin.
- 2026-12-17 run (fired 11:01 UTC, so 12:00 Berlin had passed; planned 16:00 + 19:00 instead). Owner approved in chat ("taisi"); both scheduled in vidIQ (Instagram), status "scheduled", 0 credits.
  - gemini-live-duplex (6 slides, dark): source @GoogleAI / @GoogleDeepMind on X 2026-12-16 (Gemini Live Duplex 1 + Gemini Live 1; 70+ languages, 2,000+ voices; S2S index 90.9 from Google's Artificial Analysis chart). vidIQ postId 5df9c012-440c-4bb8-a36d-3f728b4d881b (rev d6fdf257), planned 16:00 Europe/Berlin.
  - anthropic-rust-sdk (7 slides, dark): source @ClaudeDevs on X 2026-12-16 + github.com/anthropics/anthropic-sdk-rust README (public beta, Apache 2.0, `cargo add anthropic`, crate 0.1.0+ by Anthropic, 0.0.9 community). vidIQ postId b9284368-2e18-4851-bfef-b7ba922f1f1e (rev f7342dcd), planned 19:00 Europe/Berlin.
  - GitHub Trending checked: no clear "free vs paid" candidate today (skipped Decepticon hacking agent). Built-in browser lost x.com site approval mid-run (needs re-approval next time).
  - Skill vidIQ:vidiq-packaging-studio was not available in the session; hooks written by the runbook rule. github.com/*/raw is blocked from the container: get README images via sparse git clone.

## 2026-12-15 — New logo mark: ember on the "i" (branch `homepage-phosphor-icons`)
- **Owner direction:** the flame mark looked like the Tinder logo. The owner saw 6 options (private artifact "tilksweb logo options") and chose **B**: the wordmark `tilksweb`, with the dot of the "i" replaced by an orange ember (`--fire`, soft glow).
- **Implementation:**
  - Pure CSS on `.logo .i` in `public/index.html` and `public/call/index.html`. The glyph's own dot is hidden by clipping the top 34% with `background-clip:text`, and the ember is drawn with `::after` in em units, so it scales with font size.
  - New `public/favicon.svg`: a dark tile with "ti" drawn as shapes plus an orange dot. It uses no font, so it is safe as a favicon.
  - The floating "Book a call" button lost its flame; it is now an orange circle with a dark centre.
- **Verified:** checked locally at 22 px (nav) and 88 px on the homepage and /call. There is no white i-dot showing and no overlap with the "t".
- **Follow-up:** update the tilksweb-design-system skill. It still says "flame mark after the wordmark" and should say "ember dot on the i". The Phosphor icon swap is still open on this branch.
- **Owner decision (2026-12-15):** no Pexels photos or video strips on the homepage. The contrast-images idea is dropped; do not add stock imagery unless the owner asks again.

## 2026-12-15 — Phosphor icons + design-system skill update (branch `homepage-followups`)
- Owner said "dari" (do it), which covered the icon swap and its download and the skill update.
- `@phosphor-icons/core@2.1.1` (MIT) was installed into a temp folder outside the repo; only the SVG paths are in the page.
- **Homepage icons:** all 13 hand-drawn section icons replaced by Phosphor Light:
  - How it works: notepad, tree-structure, check-circle.
  - Tasks grid: envelope-simple, chat-text, receipt, calendar-check, chart-bar, table, phone-call, megaphone, cooking-pot, dots-three.
  - The checklist bullet (check-circle fill) and the accordion caret (caret-down bold) are now Phosphor SVGs used as base64 CSS masks.
- **Verified locally:** the accordion, steps, task grid and checklist all render in fire colour, with no square fallbacks.
- **Skill update:** the `tilksweb-design-system` skill (account-synced copy at `~/.claude/skills/synced/.../tilksweb-design-system/SKILL.md`) now records:
  - the ember-on-i logo (never a flame);
  - the new homepage layout and the dashed pill CTA;
  - no stock imagery on the homepage;
  - how Phosphor is used on the site;
  - the new hero size.
- The synced copy may be overwritten by the claude.ai sync. If so, the same text must be saved in claude.ai.
- **Still open for the owner:** one real test booking on /call to confirm the Meet link.

## 2026-12-16 — Free guides section /learn (owner yes)
- New: tilksweb.com/learn/ — 4 levels (Beginner → Builder), 4 guides live: claude-for-beginners, prompt-rules, make-your-limit-last, website-without-coding. Generator: tools/learn/build.py (edit GUIDES, rerun). Reference studied: claude101.com (structure only, no copied text).
- Homepage nav: added "Guides" → /learn/. Checked at 390 px and 1440 px: no overflow, no JS errors.
- 2026-12-16 (later): expanded to 25 guides (9 / 5 / 5 / 6) covering the same topic path as claude101.com, all original text. Facts checked: Anthropic Academy (free, certificates), memory import (claude.ai/import-memory), Claude Explore (beta, Ultra profiles, not public in EU/UK). Skipped on purpose: guides on bypassing AI detectors.
- SEO added: canonical URLs, Article + Breadcrumb structured data, og:image (public/learn/og.jpg), Read next links, public/sitemap.xml (29 URLs), public/robots.txt. Owner still to do: submit sitemap in Google Search Console (needs his Google login).
- Next: link carousels/videos to the guides.

### 2026-12-23 18:50 — Goetic Archive: make 20–30 episodes, then judge
- Owner decision: produce 20–30 episodes of the 72 Angels vs Demons series first, then evaluate the numbers.
- Income talk (estimate only, not a promise): ads ~$2–5 per 1,000 views assumed for the niche; products (Patreon, seal bundles) earn more at small scale. No sales data for Mind and Magick is public.
- Next: during the run, check CTR and first-30-second retention in YouTube Studio every 5 episodes and fix titles/thumbnails/hooks early.

### 2026-12-23 18:55 — Goetic Archive: history + practice + Jung
- Owner direction: the channel covers magic as practice and as history together, plus a Carl Jung reading (shadow, archetypes, active imagination). Model: the Mind and Magick system (YouTube → free magnet/email → Patreon → products → courses → merch), built in stages.
- Episode shape: history of the angel/demon pair → how the tradition practises it (framed as tradition, no guaranteed results, no harm-others or curse instructions) → Jungian reading.

### 2026-12-23 18:56 — Correction: positioning is Jungian, not "magick"
- Owner: he does not position himself as a magick practitioner; he works with Carl Jung's principles. Supersedes "practice" in the 18:55 entry.
- Episode shape now: history of the pair → Jungian reading (shadow, archetype) → Jungian practice (shadow work, active imagination, dream and journal prompts, seal as a symbol to meditate on). Ritual instructions are presented only as history, not taught.
