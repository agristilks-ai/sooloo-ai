# TILKSWEB — shared project status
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
- 2026-12-01: STRATEGY CHANGE (owner): Motor Thesis suspended and archived (nothing deleted; turbocharger and Slate work preserved on their branches/docs). New first faceless priority: cinematic history documentary channel (name TBD). Market research and recommendations delivered for approval in docs/research/history-channel-market-research.md. Approval gate: no production, rendering, asset downloads or channel creation.
- 2026-12-01: History research revision 2 (after independent ChatGPT review, verdict APPROVE WITH CHANGES) added to the research doc on PR #8: direct-competitor video tables (Manuel Bravo, History in 3D, History Time, World of Antiquity), revised niche scores, name verification status, first-topic comparison (recommend aqueducts), licensed asset sources, pipeline and 45–60 s prototype benchmark plan. Awaiting owner approval; no production, downloads or rendering.
- 2026-12-01 17:17: Owner approved aqueduct topic, working name Chisel & Crown (pending owner trademark/domain checks) and the next step: per-asset licensed shortlist for the R8 prototype. NEXT TASK (new session): build that shortlist from docs/research/history-channel-market-research.md §R6–R8; no downloads.

### 2026-12-01 17:30 — Chisel & Crown first production test (30–45 s opening) — BLOCKED (partial)
- DONE (verified): narration generated locally with Kokoro-82M (kokoro-onnx, Apache-2.0), voice am_fenrir, 5 lines from R8 narration v0 (figures from R5), length 40.7 s. Audio kept outside the repo; delivered to the owner in chat.
- BLOCKER: the owner's PC is online, but this session has no shell on it. `execute_blender_code_for_cli` fails because BLENDER_PATH is not set. `execute_blender_code` fails because nothing is listening on localhost:9876 (the BlenderMCP addon server is not running). ComfyUI can't be triggered either. The cloud workspace has no GPU and no Blender, and it cannot reach asset CDNs (Poly Haven, ambientCG, Fab).
- Not done: assets, 3D scenes, ComfyUI plates, sound design, assembly, MP4. Nothing was rendered, downloaded or spent.
- NEXT: restore PC execution (device shell, or Blender running with the MCP addon on port 9876), then the R8 storyboard → render → assemble at 1920×1080, 24 fps.

### 2026-12-01 18:36 – 2026-12-02 08:50 — Chisel & Crown production test v0, audits and production-system correction
- Work done 2026-12-01 (VERIFIED, legacy test v0, not approved for publishing): Blender/MCP connection restored (owner enabled MCP add-on and Online Access); Poly Haven CC0 assets (~34 MB) in `Documents\ChiselCrown_Assets`; Blender scene `CC_film.blend` (procedural bridge to approximate dimensions, terrain, CC0 vegetation, 3 animated cameras); 3 Python engineering animations (route map + 17 m profile, 2.5 cm / 456 m gradient, inverted siphon); synthesized sound mix (−16 LUFS); title overlays; FFmpeg assembly script tested with stand-in clips only. ComfyUI used for test stills only (8 SDXL runs), not in the assembly. No final MP4 exists.
- Blender background render: only 16/388 frames (shot A) before the PC slept; stopped 2026-12-02 with owner approval. EEVEE 1080p ≈ 8.5–29 s/frame; world/volume fog made EEVEE output black or ~22–29 s/frame at 50 % and was removed.
- Read-only audits 2026-12-02: production and ComfyUI integration (findings in chat; key issues: R7.6 blocked AI reconstructions, Blender-default pipeline, approval gate bypassed in chat, narration versions 40.7 s vs 42.4 s, channel shown uncovered, bridge height ~50–52 m vs 47.4 m published, vegetation not verified, 627 MB Motor Thesis download).
- Owner decisions 2026-12-02 08:44–08:45: (1) revised R7.6 APPROVED; (2) Higgsfield: decision pending — earlier prohibition stays; (3) model downloads for W3–W5 tests approved (show size before each); (4) copy cloud files to PC and stop old render APPROVED — done (`ChiselCrown_test\legacy_v0_cloud\`, 19 files). Narration: use 40.7 s version; original file not found → regenerate identical text/voice when production resumes.
- Docs: R7 items 3, 4, 6 revised; new docs/COMFYUI_INTEGRATION.md (local API client plan, workflows W1–W6, mandatory scene pipeline, manifest, legacy inventory).
- NEXT: authorise Claude Code on the PC → build comfy_client.py → acceptance tests W1/W2 → model size check and approved downloads for W3–W5 → regenerate 40.7 s narration → scene list + reference briefs for owner approval.

### 2026-12-02 09:00–11:05 — ComfyUI integration acceptance + first EP01 key frames
- Claude Code authorised on the owner's PC; local client `comfy_client.py` (health, run, remote --server, auth via env var, run log runs.jsonl) built and used. Evidence files on the PC: `Documents\ChiselCrown_test\comfy\ACCEPTANCE_W1_W2.md`, `ACCEPTANCE_W3.md`, `ACCEPTANCE_W5.md`, `runs.jsonl`.
- W1, W2, W3 VERIFIED locally; W5 local works but too slow (44.5 min per 4 s clip, almost no motion); W5b on rented RTX 4090: 133 s, visible push-in, bridge stable (details in docs/COMFYUI_INTEGRATION.md).
- EP01 opening: narration regenerated to 40.70 s (same text and voice); scene list v1 (7 scenes) APPROVED by owner; 16 key-frame candidates for S01/S02/S04/S07 made with W1/W3; recommended picks S01 #2, S02 #3, S04 #3, S07 #3 (owner chose motion option B; picks assumed accepted).
- Open fact flag: gradient "2.5 cm over 456 m" (R5) vs Structurae "0.19 m/km" — must be reconciled before export. Dating: keep "first century AD" (pontdugard.fr c. 50 CE).
- Spend: RunPod $10 deposit by owner; test ~$0.30; pod terminated. No paid generators used.
- NEXT: motion clips for S01, S02, S04, S07 on a rented GPU (approval per session), retime diagrams to the 40.7 s narration, assemble, owner QC.

## 2026-12-02 — Launch priority change: Food Ledger first (owner decision)
- Owner decision: Food Ledger (Food Economics) becomes the first faceless production channel; the history channel (Chisel & Crown) is paused, assets and research preserved.
- Reason (verified in EP01 tests): ancient-history visuals depend on AI reconstructions that the owner judged "very AI / unprofessional"; free real footage of Pont du Gard was not found. Food economics topics have abundant licensed real footage (Pexels/Pixabay), enabling a Netflix-style documentary look at $0.
- Target style (owner): documentary, "like Netflix" — real footage, cinematic grade, minimal elegant titles, real music, gripping script.
- Next: pick first Food Ledger topic, write a source-backed 45–60 s cold open, assemble from licensed real footage in DaVinci Resolve Studio. No paid services.

## 2026-12-03 — Production workflow fixed by owner-approved skills
- Owner decision: all channel production follows the saved skills: cc-episode-pipeline, cc-visual-quality-gate, cc-sound-design, resolve-fusion-history-scenes (all channels), cinematic-motion-language, blender-cinematic-shot, blockout-to-ai-video.
- Verified lessons (Dec 2–3): code-built realistic objects in Blender (liquid chocolate, cocoa pods) and local fluid sims did not reach quality and froze the owner's laptop; Wan 2.2 14B T2V on RunPod A40 gave owner-approved quality in quality mode (~43 min/clip at 1280x704; ~17 min at 960x544), fast LightX2V mode (~4 min) looked flat/"AI".
- Food Ledger EP01 cold open (chocolate/cocoa prices) in progress: narration 30 s, s01 HQ pods shot approved by owner ("nu beidzot"), h04–h08 HQ shots rendering; Blender price chart drafted — historic line is approximate and must be replaced with ICCO annual data before publishing.
- Next video: use blockout-to-ai-video (Blender grey blockout approved by owner before any GPU spend).

## 2026-12-03 — Food Ledger EP01 cold open: draft 1 delivered
- Draft 1 (30.5 s, 1080p24, narration + owner's Suno track "The Weight of Memory" (paid plan, owner-confirmed), Wan 2.2 HQ clips, Blender price chart, grade + grain, −15 LUFS / −1.4 dBFS) delivered to the owner in chat. Assembly script and clips kept in the cloud workspace; licences in EP01/LICENSES.md (outside repo).
- Open items: store shot (h05b re-render was in progress when the pod was stopped — redo); beans shot is fast-mode and brighter than the rest; chart "$12,000" label small and historic line approximate (replace with ICCO data); loudness to −14 LUFS in final.
- RunPod pod 0niy1g5hojcmtp stopped; Terminate clicked but unconfirmed because the owner's PC disconnected — verify next session. Balance ~$6.70.
