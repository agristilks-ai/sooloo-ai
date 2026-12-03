# TILKSWEB — Video Production Guide / SOP V1.0
Owner request 2026-11-29: a practical step-by-step guide with no silent skipped steps. Derived from the approved Master Plan V2.4 and Visual Roadmap. This is a proposed operating procedure, not a claim that the pipeline is installed or tested. Instructions are for Windows on the existing workstation; WSL is optional for tools that require it. No new purchases authorized.

## 0. How to use this guide — mandatory
Use one active job at a time for the first pilot. Every numbered step has an action, observable output and pass condition. ChatGPT/Claude must explain in Latvian: **where to click or type, exact command if relevant, expected screen/output, how to verify, and what to do if it fails**. Never say "install", "configure", "connect", "render" or "publish" as a single unexplained step. Do not assume folders, accounts, tools, credentials or prior steps exist. Ask owner to confirm only when a manual action is needed; do not make them repeat confirmed information. Show one actionable step at a time during guided setup; when running an authorized automated operation, log each substep and its evidence. Stop at a failed prerequisite; diagnose before continuing. Never mark a step complete without evidence. Optional steps may be N/A only with recorded reason. Preserve working files and avoid exposing secrets.
Roles: Owner (O) approves budget, editorial decisions and publishing; ChatGPT (G) researches/plans/reviews; Claude Code (C) works with local files/code/test/render when available. Either assistant may perform a role when capable; don't pretend local access. Do not wait for the entire Media OS or all five channels to be built.
Status vocabulary: NOT_STARTED, IN_PROGRESS, BLOCKED, PASS, N/A. Record actual evidence, file path, command/result, timestamp, cost and next step in the private job log.

## Standard episode sequence — owner-approved 2026-12-03 (all channels)
This is the mandatory order for every video on every channel. It refines sections B–F below; where they differ, this sequence controls. Gate = owner approval required before continuing. Detailed methods live in the saved skills: cc-episode-pipeline, blockout-to-ai-video, blender-cinematic-shot, cinematic-motion-language, resolve-fusion-history-scenes, cc-sound-design, cc-visual-quality-gate.

| Stage | Step | Output | Gate |
|---|---|---|---|
| A. Idea and text | 1. Topic + rough idea, developed together | concept note | Owner |
| | 2. Source-backed script with a gripping cold open | script + source registry | Owner |
| | 3. Narration recorded (Kokoro) — timing master | narration.wav + timing.json | — |
| B. Direction (no GPU spend) | 4. Shot list: per line what is seen, camera move, lens | shot list | Owner |
| | 5. Blender grey blockout, striped-pill stand-ins; owner reviews in viewport (Space) and gives notes until approved | blockout .blend | Owner |
| | 6. Reference frames for locations/characters from blockout stills | reference images | Owner |
| C. Production (RunPod) | 7. Draft video clips (fast mode) guided by blockout; fix blockout/prompt | draft clips | — |
| | 8. Final clips in quality mode; state cost first | final clips + cost log | Owner (cost) |
| D. Edit (DaVinci Resolve Studio) | 9. Cut to narration, one consistent grade, film grain | timeline | — |
| | 10. Motion graphics (numbers, maps, charts) per cinematic-motion-language | graphics layers | — |
| | 11. Sound: licensed music, real SFX synced to motion, clear voice, −14 LUFS / ≤ −1 dBTP | mix + SFX-only WAV | — |
| E. Check and deliver | 12. Quality gate: contact sheets, transitions, facts, licences | QC report | Owner |
| | 13. Final MP4, title, description, YouTube altered/synthetic-content disclosure; owner publishes | upload package | Owner publishes |

## A. One-time setup (repeat checks before each job)
| ID | Action (in order) | Evidence / pass |
|---|---|---|
| A01 | O selects Windows user account, working drive and accessible project location; open File Explorer using Win+E. Check free disk space in This PC. | Enough space for source files, temporary frames and export; estimate per pilot before rendering. |
| A02 | Open PowerShell (Start → type PowerShell → open). Run `Get-Location`, `Get-PSDrive -PSProvider FileSystem`. Choose a writable non-public folder; e.g. create `$HOME\TILKSWEB\video-projects` with `New-Item -ItemType Directory -Force -Path "$HOME\TILKSWEB\video-projects"`. | Folder exists, accessible; location recorded. |
| A03 | Check existing tools individually: `git --version`, `node --version`, `npm --version`, `py --version`, `ffmpeg -version`, `ffprobe -version`, `claude --version`. Use `Get-Command <name>` if needed. Check Blender/ComfyUI only if selected for this job. | Actual version/path or missing list. Don't assume installations or API access. |
| A04 | C checks project-supported versions from the chosen renderer's package manifest/docs. For missing tools provide official download link or verified package ID, exact installation and PATH instructions, owner approval, reopen PowerShell, rerun version check. For WSL if needed check `wsl --status` first and document separate setup/restart. | Required commands pass; optional components not installed merely to test. |
| A05 | Verify GitHub access to public project and private archive (read first); inspect git status/current branch in existing clone, or clone into a new folder with Git credentials handled by official login flow. Read AGENTS.md, CLAUDE.md, Master Plan, Status and this guide. No secrets in chat or Git. | Correct repository and revision; working tree safe. Record private archive originals still missing if so. |
| A06 | Verify PR #2, tests, live Studio and migration status independently if working on Media OS. Local pilot can proceed separately with a documented blocker; do not deploy or modify D1 to make a video. | Real test results or blocker. |
| A07 | Select only required renderer (first pilot: simple SVG/browser/Remotion or FFmpeg; Blender if justified). Verify local dependencies, licenses and install from known lockfile/source; inspect third-party scripts before execution. Smoke-test 3–5 second render, open MP4, inspect with ffprobe. | Test video plays with correct dimensions, fps and audio if present. |
| A08 | Choose permitted narration method and check availability, terms, quota and estimated cost; use existing or free commercially permitted option first. If credentials needed, O sets local secret via approved method, verify connection without printing keys. Never assume subscription includes API usage. | Voice test audio with documented rights; no unapproved paid call. |
| A09 | Set up private project log, backup strategy and local output location; .gitignore secrets, raw footage, large renders and private sources. Agree a job budget, including compute and retry caps; default no incremental paid calls unless explicitly approved. | Budget recorded; files isolated from public GitHub. |
| A10 | Create or verify correct YouTube channel/account with O (sign in manually, check handle, permissions and current upload/verification limits). Do not create extra channels just for testing. Record channel ID privately; publishing credentials stay local. | Correct channel confirmed or publishing blocked; local production can continue. |

## B. Every video — idea, evidence and script
| ID | Action (in order) | Evidence / pass |
|---|---|---|
| B01 | Select channel, mode (Faceless or Creator), audience, format, target duration and one original topic. For first pilot propose one 30–60 s original English Short; long-form stays primary after technical pilot. | O approves job brief and budget. |
| B02 | Create unique job ID and folders under private workspace: brief/, research/, script/, audio/, storyboard/, assets/, scenes/, edit/, export/, publish/, logs/. Open in editor; create job log and manifest. | Paths verified; no overwriting old jobs. |
| B03 | Research comparable videos and audience questions using available legal sources; log URLs, dates, sample limits, outlier metrics if available. Manual research is fine for pilot. Do not copy scripts or visuals. | Original angle and concrete audience payoff. |
| B04 | Find authoritative sources for claims; read original relevant passages; record title, publisher, URL, date, page/time and claim IDs. Record conflicting evidence and limitations. | Evidence register; no invented citations. |
| B05 | Draft working title, hook, audience promise and 3-beat story. Outline scene concepts and estimated duration. | O approves direction before expensive production. |
| B06 | Write original English narration, not a rewrite of competitors; use channel's storytelling style. For founder use authentic personal experience and actual results only. | Versioned script text and claim links. |
| B07 | Independent fact/rights and editorial review: each material claim checked, uncertainty stated, misleading hooks removed. For science/survival validate accuracy and avoid dangerous oversimplification. | No unresolved critical flags; approved script locked. |
| B08 | Read script aloud or preview sample voice; estimate duration using real voice pace, check pronunciation, revise then lock. | Approved script version and pronunciation notes. |

## C. Audio-first production
| ID | Action (in order) | Evidence / pass |
|---|---|---|
| C01 | Faceless: select licensed voice and test short sample. Creator: O films authentic A-roll using existing camera/mic, check battery/storage, framing, focus, exposure, lighting, sound, room noise and test recording before full recording. | Sample accepted. |
| C02 | Faceless: generate approved narration within budget; Creator: copy footage safely, retain originals, choose takes, transcribe and align without changing meaning. | Source audio/footage saved, duration known. |
| C03 | Listen to full audio, correct mispronunciation, distortion, clipped endings and awkward pauses; regenerate only affected sections if feasible. | Clean approved narration. |
| C04 | Generate actual word or segment timings from narration (local or approved timing provider); save JSON/SRT with start/end timestamps. Verify against listening. | Timing is monotonic, within audio duration, matches words. |
| C05 | Set project format (Short 1080x1920 9:16; long 1920x1080 16:9; fps chosen and recorded, e.g. 30). Create timeline using real audio duration. | Manifest includes dimensions, fps, duration and audio path. |

## D. Storyboard, assets and animation
| ID | Action (in order) | Evidence / pass |
|---|---|---|
| D01 | Split actual narration into scene beats; each scene has ID, start/end, narration, purpose, framing, visual action, text, sound, source/claim IDs and asset needs. Include hook, payoff, transitions. | Full timeline covered; no unexplained gaps or overlap. |
| D02 | Choose cheapest suitable visual technique per shot: existing original SVG/diagram, local procedural animation, Three.js, Blender, licensed stock or approved generated footage. Creator uses purposeful A-roll, B-roll and graphics. | Shot list with cost and dependencies. |
| D03 | Define reusable style: palette, typography, safe margins, channel character reference (if used), voice and camera behavior. Original designs only. | Style sheet and reference assets. |
| D04 | Create/download authorized assets; document source/license/attribution; check file formats and resolution. Never copy Anime Explainer code/assets without permission; archive is architectural reference. | Asset register and actual files. |
| D05 | Build minimal test scene with selected renderer. Preview locally, verify exact time sampling and visible content; then implement remaining scenes. For optional VFX define trigger + timestamp + change + preserve. | Scene previews, repeatable rendering, no unnecessary paid generation. |
| D06 | Review representative frames and motion, scientific accuracy, text legibility and visual consistency. Independent critic for complex scenes; bounded corrections. | Each scene accepted or flagged; regenerate only failing scene. |
| D07 | Assemble timed scenes, narration, subtitles, music/SFX with commercial rights. Keep speech clear, avoid clipped audio, use deliberate transitions and safe areas. | Editable timeline/scene manifest and synced audio. |
| D08 | Export low-cost draft or preview at suitable quality. Watch from start to finish; note timestamped issues. Correct and recheck. | O accepts preview; no unreviewed scene. |

## E. Final render and quality gate
| ID | Action (in order) | Evidence / pass |
|---|---|---|
| E01 | Check available disk space, render dependencies, target dimensions/fps, expected render time; record job budget. | Ready to render; optional GPU/temperature monitoring. |
| E02 | Run actual renderer command from chosen implementation, capture exit code and log. Never invent a command for an unimplemented engine; document exact successful command. | MP4 exists, process exit success. |
| E03 | Probe output with `ffprobe -v error -show_format -show_streams "PATH_TO_FINAL.mp4"` (replace path). Check width, height, fps, duration, audio stream and no truncation; open with actual player. | Technical metadata and playback pass. |
| E04 | Watch final exported MP4 in full, not just preview: hook, pace, source accuracy, continuity, pronunciation, subtitle sync/spelling, mobile readability, audio, transitions, artifacts, end. Check different-scene cuts for mixed resolutions. Apply the mandatory cinematic standard: purposeful composition, lighting/depth, channel-specific art direction, coherent grading, camera motion, visual continuity, narration relevance, 3D/2D clarity and absence of cheap AI slideshow/filler or distracting effects. Review representative frames and actual motion; log specific deficiencies and evidence rather than claiming a quality score without review. | Timestamped QC report; all critical issues fixed. |
| E05 | Verify final script claims, rights and attribution against actual edit. Check synthetic-content disclosure needs against current YouTube rules before upload. | Source/rights gate passes; O approves exact final version. |
| E06 | Produce package: MP4, corrected captions, title alternatives, description with Sources & References, credits/disclosures, thumbnail(s) suited to format, and cost/time log. For full long-form package, proposed three thumbnail options and two Shorts, each independently QC'd. | Files exist and are readable; thumbnails and other visual assets meet approved cinematic identity, mobile readability and truthful presentation. Pilot extras N/A if not needed. |

## F. Upload and publish — human approval
| ID | Action (in order) | Evidence / pass |
|---|---|---|
| F01 | O opens YouTube Studio in browser, signs in and confirms correct channel (verify profile/channel switcher). Confirm current upload UI, policies and channel eligibility; do not rely on outdated UI or assume monetization. | Correct account/channel. |
| F02 | In Studio, select Create/Upload videos or current equivalent; choose exact approved MP4. Enter approved title, description and relevant credits, set audience accurately; add thumbnail/captions where supported. Complete applicable disclosures and settings; do not guess. | Private draft, metadata matches package. |
| F03 | Set visibility Private initially. Wait for upload and processing, check HD playback, captions, copyright checks and restrictions. Review player on desktop/mobile where possible. | Private upload link and checks; if flags, fix before publishing. |
| F04 | O explicitly approves public visibility or specific schedule, including timezone. Only then change visibility/schedule and confirm the platform result. | Actual published/scheduled status, URL and date. Otherwise remains private. |
| F05 | Record video ID, URL, package version, publish time and actual costs; retain originals and backup. Update project status with sanitized evidence; private job logs outside public repo. | Job can be reproduced and traced. |

## G. Learn and repeat
| ID | Action (in order) | Evidence / pass |
|---|---|---|
| G01 | Record analytics snapshots after reasonable windows (e.g. 24h, 7d, 28d) when data is available; not a scheduled promise. Review views, retention, CTR where applicable, watch time, comments, costs. | Actual metrics, missing data marked. |
| G02 | Identify one improvement hypothesis, compare with next video; do not treat small samples as proof. | Next test and reason. |
| G03 | Archive validated scenes and skill changes with license/version and examples. Run regression/evaluation checks before promoting automation. Record owner time and full cost; decide whether to scale. | Reusable asset library updated, no unchecked automation. |

## Job folder / state template
```text
video-projects/<channel>/<job-id>/
  brief/brief.md
  research/sources.csv
  research/claims.csv
  script/narration.md
  audio/narration.wav
  audio/timing.json
  storyboard/scenes.json
  assets/rights.csv
  scenes/
  edit/timeline.json
  export/final.mp4
  export/captions.srt
  publish/metadata.md
  logs/steps.md
  logs/qc.md
  logs/costs.csv
```
These paths are proposed, not created files. Adapt renderer-specific paths explicitly and document mappings. Keep secrets, raw materials and media out of public GitHub.

## Live guided mode
Start with A01 (or first unverified prerequisite) and display only the next action, expected output and how to confirm. If O sends a screenshot/error, inspect it, explain one fix, retry same step and record result. Do not advance just because installation was attempted. When a step is automated, C reports exact command, exit code and output path. Finish every session with completed IDs, blockers and next ID. Never skip B04/B07/D04/E03/E04/E05 or F04 for publication. No publishing or new expenditure without authorization.

## First practical milestone
One original English 30–60-second Short, local MP4 export, full evidence and quality checks. A short is an engineering pilot, not a pivot to Shorts-only. Proposed duration/format require owner approval; topic not selected. After success, make a full original long-form video, validate each channel and scale gradually. Founder-led work may proceed independently.
