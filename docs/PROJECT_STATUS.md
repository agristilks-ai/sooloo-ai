# TILKSWEB — shared project status
Updated 2026-12-01. Includes a fresh repository/live-site check and a verified local scripted Blender → MP4 smoke test (see handoff log).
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
| Website | Live, rechecked 2026-12-01 | https://tilksweb.com loads (title "TilksWeb — Building an AI Business in Public", `noindex`); /studio shows login. Homepage hero says "Real results" with none shown yet — copy review pending owner |
| Legacy Studio | Historical verification | README records v0.10 checks on 2026-11-24; not proof of new media pipeline |
| Media OS phase one | Needs verification | 2026-12-01: PR #2 still open draft, 3 commits ahead / 45 behind main, merges without textual conflict; full review, tests on merged result, migration and preview NOT yet done |
| Research, source engine and book library | Planned | Master Plan requirements, no confirmed implementation |
| Skills, agent team, SVG/3D library, video pipeline | Planned; local component smoke tests passed | SDXL image, Blender still render and scripted Blender animation → MP4 verified (2026-12-01); full pipeline not verified |
| Remote control, browser automation, survival library | Optional candidates | Availability, setup, costs unverified |
| YouTube publishing, analytics, revenue | Planned / unverified | No verified new channel output or revenue in this checkpoint |
| SIA | Planned | Registration not confirmed |
## Next actionable task
First practical milestone (SOP): owner selects the topic for one original English 30–60-second Automotive Intelligence Short; then sources/rights, script and audio timing, storyboard and the first reusable scene. Separately: full PR #2 review. Render-speed investigation (3.7 s/frame on RTX 4050 for a trivial scene) before long-form. No paid calls or public uploads without authorization.

## Workstation checkpoint — 2026-11-30
Evidence: owner-provided Windows screenshots, command outputs and first generated PNG in the November 29 setup session. These are local workstation results, not a fresh remote execution or deployment audit. Do not repeat passed installation checks unless a specific dependency or environment change requires it.

| Component | Verified state | Remaining work |
|---|---|---|
| Node.js | PASS — v26.13.1 responds to `node --version` | Check chosen project's supported Node versions when needed |
| npm | PASS — 11.20.0 via `npm.cmd --version` | Use npm.cmd in PowerShell; npm.ps1 was blocked by execution policy, which was not changed |
| Git | PASS — 2.56.1 installed and responds to `git --version` | Local repo clone, authentication and branch verification pending |
| Python | PASS — 3.14.2 responds to `python --version` | Dependency compatibility not tested; ComfyUI has its own Python environment |
| FFmpeg | PASS — 9.1 responds; encode PASS 2026-12-01 (120 PNG → H.264 MP4 via smoke test) | — |
| FFprobe | PASS — 9.1 responds to `ffprobe -version` | Inspect first exported MP4 |
| Claude Code | CLI PASS — 2.1.332 installed and version verified | Account authorization and actual coding session pending; owner defers use until Dec 1 subscription renewal; no extra paid usage authorized |
| ComfyUI | Local server and browser UI PASS — 0.46.3, port 8188 | Programmatic queue/API integration and repeatable batch execution not implemented |
| SDXL 1.0 Base | PASS — checkpoint installed under configured shared models/checkpoints folder, detected and used | No need to download again; model commercial-use terms/asset workflow still require production review |
| First SDXL image | PASS — actual 768×768 astronaut-on-Mars PNG produced locally, seven nodes and nine links, 20 steps, CFG 8, Euler/simple, batch 1 | Runtime and peak GPU memory not measured; local workflow JSON backup supplied to owner, successful re-import not independently confirmed |
| NVIDIA RTX 4050 Laptop GPU | PASS — nvidia-smi detects device, 6 GB VRAM; observed idle/low-load snapshot ~51°C, ~3.97 GB VRAM in use; driver 591.74, driver CUDA support 13.1 | Not a sustained load benchmark; test rendering performance and memory under real workload |
| Blender | PASS — application opens (version reported 5.3.0); OptiX RTX 4050 selected, preferences saved; Cycles GPU Compute, render max samples 64 and denoise configured | Simple cube still render completed; precise render duration and GPU telemetry not measured |
| Blender animation | PASS 2026-12-01 — hand-built cube superseded by scripted test `tools/blender/smoke_test.py` | Owner screenshot: rotation keyframes PASS (linear 0→360°), .blend saved, 120/120 frames rendered on GPU OptiX RTX 4050 in 449 s (3.7 s/frame, 1280×720, 32 samples, denoise), MP4 created, FFprobe h264 1280×720 120 frames 4.00 s, RESULT ALL PASS; owner watched MP4 and confirmed smooth rotation. Output kept privately in owner's Documents/TILKSWEB_private/smoke_test (not in repo). Earlier manual failure cause: default Bezier easing. Render speed not yet optimized. |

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

- 2026-12-01 (Claude): Repository check — main f48fbfd, `node --test` 31/31 PASS, CI green on main, no secrets found in history; live site and /studio load; PR #2 still draft (see status table). Added reusable `tools/blender/smoke_test.py` (Blender 5.3 background script: scene, linear keyframes with numeric check, Cycles GPU render, FFmpeg MP4, FFprobe check). Verified first in a Linux container with bpy 5.3.0 (CPU, reduced resolution), then on the owner's Windows workstation: ALL PASS on RTX 4050 OptiX and owner visual approval of the motion. Smoke test only — not a production asset or quality claim. Next: owner picks topic for first Automotive Intelligence Short.
- 2026-12-01: Owner shared an 8-stage production pipeline overview: (1) market/competitor research — YouTube videos, comments, demand; (2) script and storyboard — ChatGPT + Claude; (3) AI voiceover; (4) visuals — ComfyUI + Blender; (5) animation/graphics — Blender + Remotion; (6) editing/render — FFmpeg + Premiere Pro; (7) quality control, target 9/10; (8) publishing and analytics. Consistent with Master Plan V2.4 and SOP; only new item is Premiere Pro as an owner-listed editing tool (licence/availability not verified here). No strategy change. Correction: first faceless channel display name is Motor Thesis (Automotive Intelligence niche), per canonical registry; first Short topic must come from stage 1 research, not from unresearched suggestions.
- 2026-12-01: Stage 1 desk research for Motor Thesis Short #1 recorded in [research/motor-thesis-short-01-topic-research.md](research/motor-thesis-short-01-topic-research.md): four candidate topics with sources and risks. Free web search only; no YouTube comment data retrieved; figures to be re-verified at SOP step B. Awaiting owner topic choice.
- 2026-12-01: Owner STOPPED Motor Thesis Short #1 production. Blender-only procedural approach rejected as below quality standard (primitive, toy-like vehicles). Required: hybrid premium automotive-documentary workflow. Owner then prohibited Higgsfield entirely and any paid generation without approval; restrictions recorded permanently in AGENTS.md and CLAUDE.md. Disclosure: before that prohibition, Claude had generated two test stills with Higgsfield (gpt_image_2_6, 2 credits each, 4 credits of an existing 10.72 balance); they were not downloaded or used. Status: paused pending owner approval of a local-first workflow and three samples. Locked narration and Kokoro voice (local, free) remain valid.
- 2026-12-01: Owner approved a sequential 4-phase sample plan (local tools only): Phase 1 photorealistic stills in ComfyUI (3 vertical images: reveal, close-up, outdoor; accurate Slate references; never present generic generated pickups as Slate) → owner visual approval → Phase 2 motion (depth-based camera move, local image-to-video; measure VRAM, time, quality) → Phase 3 Remotion price comparison → Phase 4 combined 10–15 s sample. No Higgsfield, RunPod, paid APIs or large model downloads without approval. Starting Phase 1: inventory of installed ComfyUI models.
- 2026-12-01 (Phase 1 checkpoint): Installed ComfyUI models inventoried — only `sd_xl_base_1.0.safetensors` (CreativeML Open RAIL++-M, commercial use permitted); no refiner, upscaler, ControlNet or depth model. ComfyUI Desktop 0.46.3, shared models/input/output under the owner's local Comfy-Desktop folder. Six SDXL-base API jobs (reveal, close-up, outdoor × 2 seeds; generic unbadged full-size pickup, never presented as Slate) were placed in the local input folder and queued by the owner; the laptop was shut down before any output was confirmed. Resume: reopen ComfyUI, check output/tilksweb_p1, re-queue if empty. No downloads, no paid services.
- 2026-12-01: Owner changed Motor Thesis Short #1 topic to "How a Turbocharger Actually Works" (45–60 s engineering documentary). Slate Truck project ARCHIVED, nothing deleted. Research and model audit: docs/research/motor-thesis-short-01-turbocharger.md.
