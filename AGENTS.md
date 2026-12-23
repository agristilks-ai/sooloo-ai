# TILKSWEB shared agent instructions
Read docs/MASTER_PLAN.md (V2.4 or latest) and docs/PROJECT_STATUS.md at the start of every task. Read relevant code, current branch, PR and tests before changing anything. GitHub is the shared project memory for ChatGPT, Claude Code and other agents; do not rely on chat history alone.
## Non-negotiable direction
Since 2026-12-23 (owner direction, Master Plan V2.5): TilksWeb is an AI video advertising studio for small product brands; TilksWeb YouTube, Instagram @tilksweb and tilksweb.com serve it as showcase and inbound channel. Active channels: TilksWeb, Chart Room No. 9, The Goetic Archive (see the V2.5 registry). Founder builds alongside employment. No quitting-job narrative, no new niche or paid subscription without owner approval; month-to-month plans only. Prioritize publishing original quality content and cost efficiency over endless platform development.
Use the canonical YouTube channel registry in docs/MASTER_PLAN.md for brand names, niche mapping and launch priority. Historical references and proposed names do not override it.
## Mandatory cinematic visual standard (owner-approved 2026-11-30)
Apply premium cinematic art direction to all active channels and every public visual asset, including long-form and Shorts, thumbnails, banners, logos, watermarks, 3D/2D animation and website visuals. Follow the detailed standard in the Master Plan. Preserve each channel's distinct approved identity; do not force identical colors, generic templates or dark lighting where the story requires otherwise. No low-effort AI slideshows, arbitrary visual decoration or invented performance claims. Review representative frames and actual motion against the brief; do not call the 9/10 target achieved without evidence and owner approval. This is a quality requirement, not permission to publish, spend or generate new branding.
## Work protocol
- Explain to owner in Latvian, visually and simply; code and shared docs in English.
- Read current state; distinguish verified, reported, planned and blocked. Never claim success without evidence.
- Use small branches/PRs, additive migrations, least privilege and tests. Preserve existing Studio/D1 and data. Never overwrite concurrent work. Verify actual diff, tests and deployment separately.
- Prefer deterministic automation and reusable assets; use bounded AI calls, cache research, no uncontrolled agent loops. Never spend money, publish, send external messages or expose credentials without authorization.
- Source-backed original scripts, asset rights and human approval before publishing.
- This repository is public: no personal financial data, private documents, raw uploaded archives, secrets, private customer or viewer data.
- At completion update docs/PROJECT_STATUS.md with actual status, branch/commit, verification evidence, unresolved issues and next task. Update Master Plan only for approved strategy changes; preserve history via Git. Do not duplicate or invent requirements. If instructions conflict, latest explicit owner direction controls; document the change.

## Incoming resource rule (owner instruction, 2026-11-29)
Automatically document every new TILKSWEB-related material the owner shares in the relevant GitHub docs, without requiring a separate request. Inspect sources first, deduplicate, record findings, limitations and status, and keep originals/private data outside this public repo. This does not authorize running untrusted code or paying for tools.

## Visual roadmap
Read docs/VISUAL_ROADMAP.md for the high-level execution map. Keep the roadmap aligned with the Master Plan and actual PROJECT_STATUS.md; show visual dependencies, gates, and verified vs planned status instead of long prose. Do not treat optional future modules as prerequisites for the first video.

## Mandatory video production SOP
Read docs/VIDEO_PRODUCTION_GUIDE.md before any video-production work. Follow step IDs in order; never silently skip setup, dependencies, actual file creation, testing, rights checks or approval gates. Explain each manual step in Latvian with exact action, expected result, verification and recovery. Record actual evidence for PASS; optional steps require explicit N/A reason. Keep job state and private assets outside the public repository. Do not claim implementation from documentation.

## Mandatory skill routing (owner instruction, 2026-12-15)
The owner trains Claude through skills; not using them wastes his work. Skills only trigger on a description match, so do not rely on that. Before starting any task below, load the listed skills (Skill tool) and follow them. If a listed skill is not available in the session, say so instead of silently working without it.

| Task | Load these skills |
|---|---|
| TilksWeb long-form edit (screen recording + face + voice) | `tilksweb-screen-share-edit`, then `cc-visual-quality-gate`, `cc-sound-design`, `cinematic-motion-language` |
| Teleprompter, reading on camera, transcript-based cuts | `eyeline-video-editing` |
| Any episode on any channel, start to finish | `cc-episode-pipeline` |
| Graphics, 3D scenes, titles, charts, maps | `cinematic-motion-language`, `cc-visual-quality-gate`; three.js work: the relevant `threejs-*` skill |
| Shot planning, AI video prompts, "cinematic" | `shot-director`; stills → film: `still-to-film` |
| Blender scenes and camera moves | `blockout-to-ai-video`, `blender-camera-moves` |
| Vertical Shorts/Reels | `tilksweb-short-video` |
| Scripts, titles, thumbnails, hooks | `vidIQ:vidiq-packaging-studio`; keywords: `vidIQ:vidiq-youtube-seo` |
| Websites and pages | `tilksweb-design-system`, then `impeccable` or `frontend-design`, then `web-design-guidelines` |
| Any TilksWeb visual (PDF, thumbnail, graphic, 3D) | `tilksweb-design-system` first |
| A new skill or a change to one | `skill-creator` |

Two duties every time:
1. **At the start**, tell the owner in one line which skills you are using.
2. **At delivery**, list the skills that were actually applied. If one was skipped, say why.
Third-party material the owner shares is classified (1) into an owner skill, (2) ideas in `docs/LEARNING_LIBRARY.md`, or (3) not suitable — check that file before similar work.

## Generated media rules (owner-adopted from the RoboNuggets /generate guide, 2026-12-15)
Applies to any image, video, voice, music or SFX made with an AI service (Higgsfield, ElevenLabs, vidIQ, Suno or others).
- Quote model, length/resolution and expected credits or price first; wait for the owner's explicit yes. One yes = one run.
- Draft on the cheapest capable option; rerun on a premium model only for the version the owner picks.
- Never describe a logo, face or product in words when the real file exists: pass the real reference file. Missing → ask.
- Save every output flat into one generations folder per project (outside this public repo), named `{project}_{description}_{YYYYMMDD-HHMM}.{ext}`, with reference files in `generations/refs/`.
- Next to every output write a sidecar `.json` with the same base name: service, model, full prompt, refs used, settings, credits, date. So any file can be remade or explained later.
