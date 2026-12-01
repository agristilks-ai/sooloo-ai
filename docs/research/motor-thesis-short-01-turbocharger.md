# Motor Thesis — Short #1 (new topic): How a Turbocharger Actually Works
Date: 2026-12-01. Owner direction: replaces the Slate Truck topic as the first Motor Thesis video. Format: premium 45–60 s automotive engineering documentary. Status: research + asset audit; nothing downloaded.

## Slate Truck project
ARCHIVED 2026-12-01 by owner decision (not deleted). Research, locked narration v3.1 and Kokoro voice pilot remain in `motor-thesis-short-01-topic-research.md`; local audio and samples kept outside the repo.

## Verified engineering claims (Garrett Motion primary sources)
- Turbine is driven by waste exhaust gas and drives the compressor, which draws in and compresses ambient air (Garrett newsroom "How a turbocharger works").
- Turbine and compressor wheels sit on the same shaft and spin at the same speed (Garrett Installer Connect course notes L1).
- Speeds: largest Garrett turbos up to ~63,000 rpm, smallest >300,000 rpm; wheel tip >1,900 km/h at full speed (Garrett newsroom).
- Denser compressed air → more air mass per cylinder → more fuel can be burned → more power for a given displacement (Garrett Turbo Tech 101 Basic).
- Charge-air cooler (intercooler) cools compressed air to raise density and resist detonation; wastegate bypasses exhaust to limit boost/overspeed; BOV prevents compressor surge (Garrett basic guide).
- Turbine creates exhaust backpressure; pressure and temperature drop across the turbine supply the compressor's power (Garrett Turbo Tech 101).
- Hook wording caution: a turbo reuses exhaust ENERGY, it does not feed exhaust gas back into the engine (that is EGR). Proposed hook: "What if your engine could turn its own wasted exhaust into more power?"

## Owner-supplied Sketchfab models — audit
| Model | License | Size | Verdict |
|---|---|---|---|
| "Turbocharger" by Lame3D models (8c7fcc0d…) | CC BY 4.0 stated | 48.2k tris | REJECT for now: uploader states "a model that I did not make" — CC BY grant is not valid if uploader lacks rights; original author unknown |
| "Turbocharger (w/ supports)" by arjuntripathi2k10 (e1167ee5…) | CC BY 4.0 | 14.6k tris | Low detail; 1:64 scale-model print asset with print supports — not premium; usable only as fallback after cleanup |
| "Car Turbocharger" (086dde20…) | not verified | — | Page not readable from Claude's tools; owner/browser check needed |
Materials/PBR and part separation not stated on any page; must be inspected after download (owner approval needed for download/login).

## Wider free-model search — 2026-12-01 (Sketchfab listings, CC BY 4.0 = commercial OK with attribution)
| Model | Author | Tris | Note |
|---|---|---|---|
| Car Turbocharger (d6b04f7d…) | Kappa_3D | 805.9k | "Complete model of a car turbocharger", Blender — top candidate for macro/cutaway |
| Car Turbocharger (086dde20…, owner link #2) | ml-design | 276.1k | "Simple turbocharger modeled in Blender 3.0", high-poly — second candidate |
| Turbocharger Compressor Wheel (2c0669ec…) | Marcel (MarcelBittrich) | 22.2k | single compressor wheel — macro insert shots |
| Turbocharger (624d65ab…) | _JooL_ | 10.8k | materials only, low detail — reject |
Not yet verified: actual geometry quality, separable rotating parts, materials. Requires owner visual check in the Sketchfab 3D viewer, then download approval (free Sketchfab login). Attribution required in the video description for every CC BY asset.

## Selected model inspected — 2026-12-01
Owner chose ml-design "Car Turbocharger" (CC BY 4.0; attribution required). Owner downloaded the zip (FBX 7.4, 7.8 MB + 16 PNG PBR textures: albedo/metalness/roughness-or-gloss/normal for copper, metal, metal-rough, metalblack). Inspection in Blender 5.3: one merged mesh, 276,102 tris, real-world size ~26.7 × 26.6 × 23.9 cm; separates into 53 loose parts (housings, wheel/blade sets, bolts) → exploded view feasible; rotating-wheel grouping still to be identified. Textures were not linked in the FBX; relinked by script. CPU preview render (Cycles 48 spp, 720×1280) confirms credible cast/polished metal look; lighting/framing of the preview not final. Asset kept outside the public repo.
