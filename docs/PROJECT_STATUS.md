# TILKSWEB — shared project status
Updated 2026-11-29. This is a documentation checkpoint, not a fresh code/deployment audit.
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
| Skills, agent team, SVG/3D library, video pipeline | Planned | No confirmed end-to-end render |
| Remote control, browser automation, survival library | Optional candidates | Availability, setup, costs unverified |
| YouTube publishing, analytics, revenue | Planned / unverified | No verified new channel output or revenue in this checkpoint |
| SIA | Planned | Registration not confirmed |
## Next actionable task
Check PR #2, actual repository state, tests and deployment; report blockers. Then implement/run the smallest original short-video pipeline using verified sources, audio timing, one reusable procedural scene and local MP4 export. Do not wait for every module. Record actual costs, owner minutes and quality. No paid calls or public uploads without authorization.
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
