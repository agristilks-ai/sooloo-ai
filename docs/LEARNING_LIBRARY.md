# TILKSWEB AI Learning Library
Owner-supplied curriculum, 2026-11-29. 25 resources; source estimates 20–30 hours. Links and contents not independently verified. Learning is supplementary to production. Use original learning notes, not copied courses. Forecasts and opinion pieces are not established facts.

## AI History
- [But what is a neural network? — 3Blue1Brown](https://www.youtube.com/watch?v=aircAruvnKk)
- [The Moment We Stopped Understanding AI — Welch Labs](https://www.youtube.com/watch?v=UZDiGooFs54)
- [The 35 Year History of ChatGPT — Art of the Problem](https://www.youtube.com/watch?v=OFS90-FX6pg)
- [The Bitter Lesson — Rich Sutton](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)

## How LLMs Work
- [Large Language Models Explained Briefly — 3Blue1Brown](https://www.youtube.com/watch?v=LPZh9BOjkQs)
- [Intro to Large Language Models — Andrej Karpathy](https://www.youtube.com/watch?v=zjkBMFhNj_g)
- [Deep Dive into LLMs like ChatGPT — Andrej Karpathy](https://www.youtube.com/watch?v=7xTGNNLPyMI)
- [Tracing the Thoughts of a Large Language Model — Anthropic](https://www.anthropic.com/research/tracing-thoughts-language-model)
- [Transformers, the Tech Behind LLMs — 3Blue1Brown](https://www.youtube.com/watch?v=wjZofJX0v4M)

## The AI Stack
- [AI Harness: An In-Depth Explanation — Nick Saraev](https://www.youtube.com/watch?v=lNum1UFDYn0)
- [How I Use LLMs — Andrej Karpathy](https://www.youtube.com/watch?v=EWvNQjAaOHw)
- [State of AI Report 2026 — Air Street Capital](https://www.stateof.ai/)
- [Trends in AI — Epoch AI](https://epoch.ai/trends)

## Labs and Recursive Self-Improvement
- [The Gentle Singularity — Sam Altman](https://blog.samaltman.com/the-gentle-singularity)
- [We Must Pace the Frontier — Dario Amodei](https://darioamodei.com/post/we-must-pace-the-frontier)
- [Machines of Loving Grace — Dario Amodei](https://www.darioamodei.com/essay/machines-of-loving-grace)
- [Time Horizon 1.1 — METR](https://metr.org/blog/2026-1-29-time-horizon-1-1/)
- [AI's Recursive Self-Improvement Might Not Come So Quickly After All — MIT Technology Review](https://www.technologyreview.com/2026/08/18/1142188/ai-recursive-self-improvement/)
- [AI 2027](https://ai-2027.com/)

## Learn the Tools
- [AI Fluency: Framework & Foundations — Anthropic](https://www.anthropic.com/ai-fluency)
- [$2.4M of Prompt Engineering Hacks in 53 Mins — Nick Saraev](https://www.youtube.com/watch?v=CxbHw93oWP0)
- [Interactive Prompt Engineering Tutorial — Anthropic](https://github.com/anthropics/prompt-eng-interactive-tutorial)

## Turn It Into Money
- [How I Would Start AI Consulting in 2026 — Nick Saraev](https://www.youtube.com/watch?v=bMmlCPLDk1c)
- [Here's What I'd Learn Instead of AI Automation in 2027 — Nick Saraev](https://www.youtube.com/watch?v=638GQZ9UZ4w)
- [Do Things That Don't Scale — Paul Graham](https://paulgraham.com/ds.html)

Priority reading: AI Harness, How I Use LLMs, Deep Dive, AI Fluency, prompt tutorial and Do Things That Don't Scale. Consulting is background learning, not an approved business pivot.

## Third-party Claude skills received (owner-shared 2026-12-15)
Inspected only; no scripts run, nothing installed. Originals stay outside this public repo. Duplicate uploads (2 identical copies each of the outlier-script references and premium-website-factory) deduplicated.
- **poppy-outlier-script** (SKILL.md + references: research, teardown, writing). Finds short-form posts at 10x+ their creator's baseline, tears down hook/structure/format, writes 5 script variations, blind-judges and picks one. Requires the paid Poppy MCP (not connected here; about 500–800 credits per run per the skill itself) and is written for another creator's setup. Reusable idea: the 10x-outlier → teardown → 5 variations → blind judge method can run on vidIQ (already connected) for TilksWeb scripts.
- **claude-client-finder** (SKILL.md + 4 scripts). Scrapes Google Maps for local businesses with weak websites and outputs a CSV lead list. Its installer is macOS-only (Ego Lite browser download); owner uses Windows. It is an outbound-prospecting tool, which conflicts with the owner's stated no-cold-outreach / inbound-only direction — not adopted.
- **premium-website-factory** (SKILL.md, prebuilt React/GSAP shell, presets, references). Turns a lead CSV into one demo site per lead and auto-hosts them on Hostinger through a Hostinger MCP tied to the original author's account. Same outreach use case as above — not adopted. Possibly reusable: its 9-section premium site structure and animation notes as design reference for TilksWeb/agency pages.
Status: documented; owner decision pending on whether to adapt the outlier-script method to vidIQ.

## More third-party skills received (owner-shared 2026-12-15, same author "Albert")
Inspected only (SKILL.md/README read); nothing run or installed; duplicate uploads deduplicated.
- **youtube-premium-edit-magi** (+ key-blur): end-to-end long-form edit of a face-cam + OBS screen-share recording (cut, privacy blur, voice master, 2D/3D motion, sound design, stitch, checks). macOS/Apple Silicon only (Apple Vision, swiftc); needs an ElevenLabs API key for transcription and spends Higgsfield credits on MAGI-2 b-roll. Not installable here as-is. Valuable as a written reference for TilksWeb EP01 (same format: screen share + face card): `references/screen-share.md`, `camera-grammar.md`, `design-rules.md`, `sound-design.md`, `stitch-and-checks.md`, `gotchas.md`. Adapt the rules to our own pipeline (faster-whisper, ffmpeg, Playwright/three.js); keep the owner-approved TilksWeb look.
- **reel-clean** (+ emoji assets): 9:16 talking-head reels with recreated Apple-style UI, brand icons and the author's own hooks/demo brand; macOS-oriented. Bundled third-party emoji/brand icon images have unclear reuse rights — do not reuse. Shorts are supplementary; reference only.
- **albert-carousel-ig**: Instagram carousels in the author's personal style via Higgsfield (paid). Outside current scope (YouTube only at launch). Not adopted.
- **level-7-studio** (Albert Olgaard, MIT licence; SKILL.md + scripts previs.py/prompt.py/review.py/fps50.sh + examples): one-line brief → grey-box Blender previs of the camera path → product/place/lens references → one continuous HappyWan take via Higgsfield (≈12.5 credits/s at 1080p per its README; cost shown and approved first) → automated review sheets → 50 fps finish; optional Studio feedback web app. Overlaps the owner's existing `blockout-to-ai-video` skill (Blender blockout before paid generation). Category: ideas/merge later — candidate parts to fold into that skill when a channel needs generated shots: JSON-driven headless previs render, the "Taste" rules → prompt CRITICAL/FORBIDDEN pattern, review contact sheets with cut detection. Not needed for TilksWeb EP01. Any generation needs owner approval of exact cost.
- **Studio app** (Albert Olgaard, MIT; README only received): self-hosted video review room — frame-accurate pinned comments, client invite links, generation queue, MCP/REST so Claude reads comments and uploads new versions. Needs a server (Node 22 + SQLite, VPS/Fly/Railway) to host. Category: ideas — useful later if the agency delivers videos to clients who review them; not needed for the owner's own videos (feedback by timestamp in chat is enough).
- **motion-graphics-video** (Albert, MIT; method after huashu-motion): 10–20 s launch films written as HTML + three.js + GSAP with a deterministic seek(t), rendered frame by frame with ffmpeg; look rules (hook in frame 0, one accent, big type, one ease family, everything moves, matched vectors at cuts) and gates (determinism, safe area, text size, frame-exact cuts). Category: into owner skill — rules folded into `tilksweb-screen-share-edit` §6b (proposed 2026-12-15). Full MIT code zip kept by the owner on his laptop (Downloads), not in this public repo — stage it from there when needed. Matches our existing render(t) → Playwright → ffmpeg pipeline; no code copied.
- **Claude Skills Guide** (RoboNuggets PDF, 13 pp., owner-shared 2026-12-15): 7 levels of skills. Applied to our setup: (L2) do a task once with Claude, then "turn what we just did into a skill" — use after the grill-me test and after EP01; (L1) make Skill Creator the default in Claude Code; (L3) screen-recorded skills are Mac-only, owner is on Windows → use L2 plus screenshots; (L4) an artifact/brand skill holding the TilksWeb design system (colours, fonts, layouts) for pages, PDFs, thumbnails; (L5) safety-check borrowed skills before install (already our practice); (L6) occasionally run a task without skills and compare. Category: ideas/checklist; no install needed.
- **The 3 Levels of AI Motion Graphics** (RoboNuggets PDF, 9 pp., owner-shared 2026-12-15): (1) one-shot showreel prompt in Claude Code (Opus 5.5, max effort; their runs took 63–88 min, heavy on usage limits), (2) storyboard as stills before building + pinned comments, (3) "directing" via a review page with time/spot comments and draggable trims, copy-all → paste back → apply only those. Category: into owner skill — storyboard-first and review-page steps proposed for `tilksweb-screen-share-edit` §8. One-shot showreel: optional, only if the owner wants a portfolio piece (usage cost). Our free alternative to the paid "RUBRIC" toolkits and Studio app.
- **25 Claude Design Tricks** (RoboNuggets PDF, 15 pp., owner-shared 2026-12-15). Applied to our setup — already in place: icons from one free pack (Phosphor, tip 16), GSAP motion (21), word-level Whisper transcript → timed HTML animations (24), impeccable skill installed (11). To do: (01/04/07) a TilksWeb design-system skill holding colours, fonts, spacing, components so every page/PDF/thumbnail/graphic matches; (12) a tone-of-voice skill built from 5 real owner scripts once they exist; (06) study the top 5 channels/sites in the niche for headline/CTA patterns before rewriting tilksweb.com copy; (11) run impeccable audit on tilksweb.com. Not adopted: Kie AI (paid generation, 08), Flaticon premium packs, Lordicon (credit line required), design OS (25, later). Check each resource's licence before use.
- **Jev + Claude setup guide** (RoboNuggets PDF, 6 pp., owner-shared 2026-12-15): Jev (TypeSafe, via OpenRouter `typesafe/jev-1.13`) is a cheap, fast decision model (choice / score / probability, no writing; ~$0.042 per 1M input tokens, ~0.3 s). Uses: model router note for Claude Code, skill router, bulk sorting of emails/tickets/invoices. Needs an OpenRouter account, credit and an API key; data leaves the machine. Category: ideas — a candidate building block for agency client systems (lead/inbox triage) once there are clients or real volume; not needed for the owner's own work now. Any setup needs owner approval (paid account, key handling by the owner).
- **ARMS Agentic OS guide** (RoboNuggets PDF, 9 pp., owner-shared 2026-12-15): Applications (home page + small tools), Routines (scheduled work), Memory (notes read at start), Skills (named procedures). Our status: Memory = done (Claude memory + MASTER_PLAN / PROJECT_STATUS / AGENTS.md); Skills = done (owner skills + mandatory routing table); Applications = missing (candidate: one "TilksWeb HQ" home page with status, next step and links); Routines = missing (candidate: one weekly status digest). Keep-alive rule adopted: weekly 15-min prune of stale notes and skill fixes. Category: ideas → pending owner choice.
- **/generate skill build guide** (RoboNuggets PDF, 9 pp., owner-shared 2026-12-15): one command for image/video generation via Kie AI / fal.ai / WaveSpeed keys, cheapest-route routing, recipe file per model, guardrails, sidecar JSON log, flat generations folder, gallery page. Category: rules into AGENTS.md ("Generated media rules"); the multi-provider API setup itself not adopted (new paid accounts and keys; owner already has Higgsfield, ElevenLabs, vidIQ connectors). Gallery page: possible later as part of the HQ page.
- **Free Claude Code plugins** (RoboNuggets PDF, 7 pp., owner-shared 2026-12-15): destructive_command_guard (blocks dangerous shell/git/db commands; github.com/Dicklesworthstone/destructive_command_guard), CanvasUI GPU effects (MIT + Commons Clause), Jakub Antalik components (Thinking Orbs, Border Beam, Liquid Metal), no-ai-slop writing skill (Peter Yang; overlaps stop-slop already installed), i-have-adhd (action-first answer style). Category: pending big-picture review (owner is still sending material). Safety-check each repo before any install.
