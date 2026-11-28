# TILKSWEB — Master Plan V2.2
Updated: 2026-11-28. Approved strategic direction; not a claim of implemented functionality.

## Business model
Independent AI Venture Studio. Own ventures, not client agency work. Four English-language faceless YouTube channels are initial cash-flow experiments, not the final business: Animated Science, Animated Survival, Food Economics, Automotive Intelligence. YouTube long-form first, Shorts supplementary. No filming, personal voice recording or routine manual editing for the four faceless channels. A separate fifth, founder-led channel explicitly uses the founder's real face and voice. Human approval and editorial responsibility remain mandatory. Long-term assets: Media OS, proprietary Video Engine, potential subscription SaaS, digital products and Academy after demonstrated results.

## Production targets
Per four-week cycle, target four long-form videos and eight Shorts per channel (16 long-form and 32 Shorts overall), only after pilot validation. Initial duration hypotheses: Science 12–18 min, Survival 15–25, Food and Automotive 8–12. Owner's target on work rotation: 15–30 min/day after stabilization, not measured. Build and test one complete video first, then one per channel; scale only if quality, cost and workload are acceptable. Maintain a two-week content buffer once viable.

## Founder-led YouTube channel and Skool strategy
A fifth YouTube channel serves a different purpose from the four faceless cash-flow channels: build trust, document the founder's real journey and develop an audience for the future Academy and SaaS. Working positioning: **Building an AI Business After 40**. English-language content; authentic on-camera appearances and personal narration, supported by AI research, scripting and editing. Do not portray unearned success, fabricate income or present untested workflows as proven.

Start documenting the business now rather than waiting for success. Proposed cadence: one video per week, four per four-week cycle, with batch filming during the founder's 14 days off. Initial planning allowance: 1.5–2.5 owner hours per week (not measured and additional to faceless-channel review time). Use existing camera, microphone and tripod before buying equipment.

Content pillars: building TILKSWEB in public; starting an AI business after 40 while employed; developing four faceless channels; building and testing the proprietary Video Engine; transparent experiments, failures, actual costs and verified results. Initial working titles:
- I'm 45 and Starting an AI Business From Scratch
- How I'm Building a Business While Working Full-Time
- My Plan to Build 4 Faceless YouTube Channels
- Building My Own AI Video Generator
- ChatGPT vs Claude: Building a Real Business
- How Much Does It Cost to Start an AI Business?
- My First 30 Days Building TILKSWEB
- Can AI Help Me Escape My 9-to-5?

Audience path: founder-led YouTube → potential free Skool community → paid Academy after demonstrable results → optional TILKSWEB SaaS adoption. Community launch, pricing and course curriculum are not yet approved. Keep the four faceless channels operationally distinct; protect private research, credentials and commercially sensitive channel data when filming. Obtain permission before showing workplace footage or other people. The personal channel does not require completion of the automated Video Engine to start.

## Founder-led cinematic production standard
The personal channel must not be a basic talking-head channel. It is a premium cinematic build-in-public format with the founder's authentic face and voice anchoring the story. Use purposeful A-roll, cinematic real or AI-generated B-roll, 3D animated explainers and diagrams, dynamic screen recordings, kinetic typography, polished transitions, color correction, music and sound design. Visuals must illustrate the specific point being narrated rather than serve as random decoration. Clearly distinguish illustrative AI footage from real events and demonstrations. Creative references include documentary storytelling and premium technology explainers; establish an original TILKSWEB visual identity rather than copying creators.

For a ten-minute video, initial illustrative mix: 30% A-roll, 25% B-roll, 20% 3D animation, 15% software demonstrations, 10% typography/data graphics. Adjust to the story rather than enforce quotas. Owner involvement estimate: 85–150 minutes per video after optimization, potentially more during pilots. Batch filming during days off.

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
18. Founder-led YouTube channel — parallel workstream starting early, not a dependency on phases 1–17; authentic personal brand and future Skool audience.
19. Creator Mode — cinematic A-roll/B-roll production, 3D explainers, motion graphics and automated editing.
20. Personal Brand & Skool Funnel — founder-led content, community and future education products.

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

## Video Engine production modes
- **Faceless Mode:** four cash-flow channels; AI narration, channel-specific original visuals, automated editing and export, no founder filming.
- **Creator Mode:** founder-led channel; ingest authentic A-roll, transcribe and align narration, identify visual explanation opportunities, produce a timed B-roll and graphics plan, select licensed footage or generate relevant assets, create 3D explainers (candidate Three.js/Blender), animated screen demonstrations, motion graphics (candidate Remotion), kinetic typography, captions, color correction, audio cleanup, music and sound effects. Assemble an editable scene timeline, allow individual insert replacement and regeneration, provide preview and founder approval before final export. Preserve original footage and genuine spoken meaning. Creator Mode is a future SaaS capability as well as an internal workflow.
- Validate a founder-led pilot against premium documentary/creator editing standards, B-roll relevance, 3D explanatory value, visual continuity, actual owner time, editing effort and cost. No claim of full automation before practical validation.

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
