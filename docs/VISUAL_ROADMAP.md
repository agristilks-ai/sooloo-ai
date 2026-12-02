# TILKSWEB — Visual Roadmap V2.4
Derived from [Master Plan](MASTER_PLAN.md). Live implementation status: [PROJECT_STATUS.md](PROJECT_STATUS.md). This is a visual execution map, not a new strategic plan or time commitment. Reference style: owner-supplied Whimsical screenshot; underlying reference text is not legible and was not used.

**Legend:** green = previously merged (live verification pending); amber = verify next; blue = planned; grey = optional/deferred. No runtime changes implied.

## 1. Business and production system

```mermaid
flowchart LR
  O["Owner: decisions, budget, approval"] --> M["Media OS"]
  K["Private research and operational knowledge"] --> M
  M --> R["Research and evidence"]
  R --> S["Original script and voice timing"]
  S --> V["Storyboard, visual assets, animation"]
  V --> E["Render and editing"]
  E --> Q{"Fact, rights, technical and editorial QC"}
  Q -->|Revise| V
  Q -->|Owner approves| Y["YouTube publishing"]
  Y --> A["Analytics and cost reports"]
  A --> R
  Y --> I["Ad revenue / relevant affiliates / sponsorship"]
  A --> F["Validated repeatable workflows"]
  F -.-> P["Future products / SaaS / Academy"]
  classDef planned fill:#20334a,stroke:#74a0d0,color:#fff
  class O,M,K,R,S,V,E,Q,Y,A,I,F planned
```

## 2. Execution roadmap — follow gates, not all tasks at once

```mermaid
flowchart TD
  A["01 FOUNDATION"] --> A1["Website code merged"] --> A2["Verify live website and Studio"] --> A3["Review PR #2 and tests"] --> A4["Verify D1, migration, permissions"] --> G1{"Foundation verified?"}
  G1 --> B["02 FIRST VIDEO PILOT"] --> B1["Choose one original topic"] --> B2["Verify primary sources and asset rights"] --> B3["Script and narration timing"] --> B4["Storyboard and reusable SVG / 3D scene"] --> B5["Local MP4 render and QC"] --> G2{"Owner approves pilot?"}
  G2 --> C["03 RESEARCH SYSTEM"] --> C1["Competitor radar"] --> C2["Comments and replies"] --> C3["Outlier and topic opportunity ranking"] --> C4["Source / claim register"] --> C5["Private book and operational KB"] --> G3{"Evidence workflow validated?"}
  G3 --> D["04 PRODUCTION SYSTEM"] --> D1["Channel-specific skills"] --> D2["Character and voice library"] --> D3["Timed scene and asset manifest"] --> D4["SVG / Three.js / Blender library"] --> D5["Preview, Builder & Critic"] --> D6["Render, captions, sound, thumbnails and Shorts"] --> G4{"Full original long-form video passes?"}
  G4 --> E["05 PUBLISH AND LEARN"] --> E1["YouTube authorization and policy check"] --> E2["Owner approves private upload / schedule"] --> E3["CTR, retention, watch time"] --> E4["Costs, revenue and experiment lab"] --> G5{"Repeatable quality and economics?"}
  G5 --> F["06 SCALE CHANNELS"] --> F1["Science"] & F2["Survival"] & F3["Food Economics"] & F4["History (first priority)"]
  F1 & F2 & F3 & F4 --> F5["Validated production capacity and buffer"] --> F6["Automation registry, evaluation and daily brief"]
  A --> P["PARALLEL: FOUNDER CHANNEL"] --> P1["Authentic A-roll and personal voice"] --> P2["Cinematic B-roll, graphics, demonstrations"] --> P3["Founder pilot and approved publishing"] --> P4["Audience, optional opt-in newsletter"]
  F6 & P4 -.-> Z["07 FUTURE — validate demand first"] --> Z1["Digital products"] & Z2["SaaS"] & Z3["Academy / community"]
  classDef merged fill:#1f513b,stroke:#75bd94,color:#fff
  classDef verify fill:#5a4324,stroke:#e4b66a,color:#fff
  classDef planned fill:#20334a,stroke:#74a0d0,color:#fff
  classDef future fill:#303640,stroke:#8b95a5,color:#fff
  class A1 merged
  class A2,A3,A4,G1 verify
  class A,B,B1,B2,B3,B4,B5,G2,C,C1,C2,C3,C4,C5,G3,D,D1,D2,D3,D4,D5,D6,G4,E,E1,E2,E3,E4,G5,F,F1,F2,F3,F4,F5,F6,P,P1,P2,P3 planned
  class P4,Z,Z1,Z2,Z3 future
```

## 3. Workstreams and acceptance gates

| Stage | Deliverable | Exit condition |
|---|---|---|
| 01 Foundation | Verified Studio + reviewed PR #2 | Tests and deployment evidence; no existing data lost |
| 02 Pilot | One original short MP4 | Source and rights traceability, good output, measured cost/time, owner approval |
| 03 Research | Repeatable topic and evidence workflow | Pagination and source validation; no unsupported material claims |
| 04 Production | One original long-form package | Preview/render, consistent assets, audio, factual/rights/technical QC |
| 05 Publish | Approved upload and analytics | Measured performance and actual cost, no unapproved external action |
| 06 Scale | Four faceless channels | Each channel pilot validated; capacity and cost permit expansion |
| Parallel founder | Authentic cinematic channel | Original A-roll, purposeful visuals, owner-approved video |
| 07 Future | Products, SaaS, Academy | Proven internal results, demand, security, commercial rights and economics |

## 4. Cross-cutting work (not a reason to postpone first video)
- Cost optimizer, provider registry, usage caps; no new subscription without approval.
- Private archive and local SQLite/FTS5 KB; raw ZIP upload pending.
- Reusable skills, task registry, bounded agent evaluation, independent quality checks.
- Remote workstation and thermal monitoring; optional browser automation, Survival LLM, Anime Explainer architecture reference and video-to-video effects only when justified.
- AI learning library; optional Facebook and multilingual expansion deferred.

**Current next task:** inspect PR #2, run tests and verify live deployment; then first short pilot. Founder content may begin in parallel. Existing target: four faceless long videos + eight Shorts per channel per four weeks and four founder videos only after capacity validation. No deadlines or earnings guarantees.

## 5. Detailed execution instructions
Use [Video Production Guide / SOP V1.0](VIDEO_PRODUCTION_GUIDE.md) for every video. The roadmap shows dependencies; the SOP defines each manual action, expected evidence, failure recovery protocol and approval gate. Do not skip steps or treat planning as execution.
