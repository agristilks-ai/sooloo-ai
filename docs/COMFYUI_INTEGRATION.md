# Chisel & Crown — ComfyUI integration and scene pipeline

Status: PLANNED (owner-approved direction 2026-12-02). Nothing in this document is implemented yet unless marked VERIFIED.
Governing rule: R7.6 (revised) in docs/research/history-channel-market-research.md.

## 1. Direct local Claude Code → ComfyUI API
- Runtime: Claude Code on the owner's PC calls the local ComfyUI API at `http://127.0.0.1:8188` (Comfy Desktop). Cloud sessions cannot reach localhost; the browser-pane / Blender-Python route used on 2026-12-01 is a fallback only.
- Client (to build): `tools/comfy/comfy_client.py`
  1. health: `GET /system_stats`, `GET /object_info`, `GET /models/<type>`
  2. load a saved API-format workflow + its node map; inject parameters (prompt, negative, seed, size, input image, denoise)
  3. `POST /upload/image` for guides/references; `POST /prompt`; progress via `/ws?clientId=` or polling `/history/<prompt_id>`
  4. download outputs via `/view`; write a run record: scene_id, workflow id+version, params, seed, model file, prompt_id, timings, peak VRAM (`nvidia-smi`)
- Prerequisites: Claude Code authorised on the PC; Comfy Desktop running.
- Acceptance tests (evidence recorded in PROJECT_STATUS.md): health check; 1 text→image; 1 image→image; 1 image→video (after W5 model approval).
- VERIFIED 2026-12-01 (indirect route): ComfyUI 0.46.3; checkpoint `sd_xl_base_1.0.safetensors`; 8 successful SDXL runs at 1344×768, 30–32 steps, ~26 s, no OOM. Peak VRAM not measured. Other model folders not inspected.

## 2. Saved, reusable workflows (`workflows/comfy/<id>.json` + `<id>.map.json` + README)
| ID | Purpose | 6 GB status |
|---|---|---|
| W1 cc_still_t2i_sdxl | key frame from text brief | VERIFIED 2026-12-02 via local client: 29.6 s, peak 5.3 GB (1344×768, 30 steps) |
| W2 cc_still_i2i_guide | key frame from sketch/blockout/Blender guide | VERIFIED 2026-12-02: 31.3 s, peak 5.3 GB; output looks CG at denoise 0.58 |
| W3 cc_structure_controlnet | geometry-faithful frame from Blender depth guide | VERIFIED 2026-12-02: diffusers/controlnet-depth-sdxl-1.0-small fp16 (320 MB, openrail++, SHA256 checked); ~28–30 s, peak 5.4–5.6 GB; 3 tiers held in 13/13 bridge images; exact arch counts not reliable |
| W4 cc_upscale | upscale to ≥1920×1080 | NOT TESTED — needs upscaler model |
| W5 cc_i2v_motion | image→video motion clip | LOCAL (Wan2.2 TI2V-5B Q4_K_M GGUF + ComfyUI-GGUF, Apache 2.0): PASS but 44.5 min per 4 s clip, peak 5.9 GB, almost no motion (no ModelSamplingSD3). W5b CLOUD (RunPod RTX 4090, fp16 model, ModelSamplingSD3 shift 8): PASS, 133 s wall clock, peak 19.7 GB, visible slow push-in, bridge stable. Owner-approved test cap $5; ~$0.30 spent; pod terminated |
| W6 cc_inpaint_fix | remove anachronisms / local fixes | NOT TESTED |
Rules: fixed seeds recorded; versions bumped on any change; no workflow used in production before its acceptance test passes.

## 2b. Compute decision (2026-12-02)
Local RTX 4050 6 GB: key frames (W1–W3). Image-to-video (W5b) on a rented RTX 4090 (RunPod, ~$0.89/h Secure Cloud, per-ms billing) only with owner approval of service and cap per session; terminate the pod after each session. Paid generators (Higgsfield etc.) remain not approved.

## 3. Mandatory scene-by-scene pipeline (based on the approved narration)
1. Lock narration (audio + timing.json) — single source of truth. Current decision: 40.7 s version (to be regenerated with identical text and voice am_fenrir; the 42.4 s file is kept as legacy).
2. Scene list: scene_id, start/end, narration text, claim IDs, purpose, technique, framing, motion, sound, on-screen text, label.
3. Reference brief per scene: sources, dimensions, materials, prohibited anachronisms.
4. Key frames (W1–W3): max 4 candidates × max 3 rounds per scene.
5. Historical + visual review; owner approves hero key frames.
6. Motion: W5, 2.5D camera move, deterministic animation, optional Blender; paid generators only per section 5.
7. Scene QC on the actual motion clip (not stills).
8. Register in manifest with status.
9. Assembly from manifest.
10. Full-watch QC, disclosure check, owner approval of the exact export.
No scene enters assembly without status APPROVED.

## 4. Technique hierarchy
ComfyUI reconstruction (default for environments) · deterministic diagrams/motion graphics (default for numbers and mechanisms) · Blender (optional, see R7.4) · licensed stock · paid generation (gated).

## 5. Paid generators (Higgsfield or other)
NOT APPROVED. Owner decision on Higgsfield pending (2026-12-02); the owner's earlier "never Higgsfield" rule stays in force until replaced. If approved later: per-call quote (model, count, resolution, credits, EUR), explicit owner approval of that amount, per-scene cap, same QC/labelling, cost logged in the manifest, commercial terms checked.

## 6. Asset entry to final assembly
- Private folder (outside the public repo): `ChiselCrown/<episode>/scenes/<scene_id>/{refs,candidates,approved}/`
- `manifest.json` entry per asset: scene_id, start, end, narration, claim_ids, technique, source (workflow+version+seed+model | provider job id+cost | blend file+camera | script), path, resolution, fps, duration, licence, on-screen label, status (draft/approved/rejected), approver, date.
- Assembly conforms every clip to 1920×1080, 24 fps, common grade; reads APPROVED entries only; stops and reports if any scene is missing.

## 7. Preserved legacy test v0 (nothing deleted)
- PC `Documents\ChiselCrown_test\`: narration.wav (42.4 s), timing.json, CC_film.blend, CC_aqueduct_scene.blend, Blender/ComfyUI test images, 16 EEVEE frames of shot A (render stopped 2026-12-02 by owner approval), `legacy_v0_cloud\` (3 Python engineering animations, synthesized sound mix, title overlays, assembly script and source scripts).
- PC `Documents\ChiselCrown_Assets\polyhaven\` (CC0 textures + HDRI, ~34 MB).
- ComfyUI output/input subfolder `ChiselCrown/`.
