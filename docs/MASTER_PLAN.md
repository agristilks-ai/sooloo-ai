# TILKSWEB — Master Plan V2.0
Updated: 2026-11-28. Approved strategic direction; not a claim of implemented functionality.

## Business model
Independent AI Venture Studio. Own ventures, not client agency work. Four English-language faceless YouTube channels are initial cash-flow experiments, not the final business: Animated Science, Animated Survival, Food Economics, Automotive Intelligence. YouTube long-form first, Shorts supplementary. No filming, personal voice recording or routine manual editing. Human approval and editorial responsibility remain mandatory. Long-term assets: Media OS, proprietary Video Engine, potential subscription SaaS, digital products and Academy after demonstrated results.

## Production targets
Per four-week cycle, target four long-form videos and eight Shorts per channel (16 long-form and 32 Shorts overall), only after pilot validation. Initial duration hypotheses: Science 12–18 min, Survival 15–25, Food and Automotive 8–12. Owner's target on work rotation: 15–30 min/day after stabilization, not measured. Build and test one complete video first, then one per channel; scale only if quality, cost and workload are acceptable. Maintain a two-week content buffer once viable.

## Roadmap
1. Public website — code merged to main; production verification required.
2. Media OS foundation — PR #2, testing; manual channel portfolio, competitor records and idea library.
3. Competitor Radar — manual capture first, automated discovery later.
4. YouTube Comment Intelligence — retrieve public comments and replies with pagination, quota handling and policy compliance.
5. Viral Opportunity Engine — configurable outlier/VPH/evergreen filters, audience gaps, evidence and original angles. Initial research hypotheses: outlier >20x, exceptional >50x, VPH >100 for videos older than 3 months or >20 for videos older than a year; validate rather than treat as universal rules.
6. AI Research Engine — independent credible sources, claim tracking and factual verification.
7. Script Quality Engine — channel-specific narrative, hooks, retention, originality.
8. AI Storyboard Engine — timed scenes, visual briefs, asset manifests.
9. AI Visual Engine — consistent characters, diagrams, illustrations, 2D/3D motion and selected generated footage.
10. AI Voice Engine — licensed voices, pronunciation, timing, per-channel identity.
11. **Video Engine — internal Kutly alternative** — complete video assembly and orchestration.
12. Thumbnail & Shorts Engine — three original thumbnail options and two derivative Shorts per long-form video.
13. Quality Control — factual, editorial, rights, audio, visual and technical checks; owner sign-off.
14. Publishing Automation — authorized YouTube OAuth/API, private upload, processing checks, explicit approval and schedule.
15. Analytics & Finance — retention, CTR, watch time, costs, revenue, provider usage and budgets.
16. SaaS commercialization — only after validated internal use.
17. Academy — teach proven workflows and results, not promises.

## Video Engine specification
Build a proprietary orchestration and rendering system, not a clone of Kutly code or proprietary assets. Integrate interchangeable licensed AI providers rather than train foundation models. Input: approved idea, research, channel profile, language, length, budget and style. Output: MP4, captions, thumbnail alternatives, Shorts, metadata and source/rights records.

- Original researched script and retention-oriented narrative.
- Structured storyboard with narration and shot timings.
- Generated images, consistent characters, 2D/3D animation, optional AI video clips.
- AI voiceover, pronunciation, music and sound effects with commercial-use rights.
- Programmatic editing, transitions, captions and export via candidate Remotion/FFmpeg stack.
- Per-scene preview, replacement and regeneration without rerendering unrelated assets where practical.
- Multiple languages eventually; English first.
- Persistent jobs, idempotency, retry/resume, cancellation, per-job and daily spend limits, audit logs and asset versioning.
- Human approval before publishing; avoid repetitive mass-produced or reused content. Verify current YouTube policies before launch.

## Candidate architecture
Existing private Studio on Cloudflare Pages + D1 for metadata; R2 for media assets (not yet confirmed provisioned). Separate asynchronous render worker on local or cloud compute; Pages request handlers must not be used for long-running video rendering. Queue/orchestration choice pending prototype. Candidate providers: Workers AI / other LLM APIs, Supadata, YouTube Data API, Returbe, ComfyUI / fal.ai, ElevenLabs, Remotion, FFmpeg. No provider subscription or integration is assumed approved or operational. Kutly may be evaluated as a benchmark or temporary production tool, not a dependency of the final engine.

## Validation gates
- One short end-to-end pilot, then one full original long-form video per channel.
- Record actual elapsed time, owner minutes, cost per finished minute, regeneration rate, visual consistency, factual/rights errors, output quality.
- Compare against a suitable existing tool using equivalent quality and duration.
- Establish budget caps and reliable retries before increasing throughput.
- Commercialize only after repeatable internal results, demand validation, license review, secure multi-tenant isolation, billing, privacy and support readiness.

## Working rules
Plan → research → design → architecture → build → test → launch → scale. Preserve existing Studio and database; use additive migrations and tested branches. Never claim a feature works merely because code or mockups exist. No autonomous publishing or paid provider calls without configured authorization and limits. Estimates of cost, time and income are hypotheses until measured. The roadmap does not authorize purchasing services or deploying untested changes.
