# Stage 2C — Final Independent Camera-Only Implementation Audit (READ-ONLY)

**Project:** `E:\cafe 3d booking application`  
**Audit date:** 2026-12-23  
**Audit type:** Fresh, independent, read-only verification of the Stage 2C camera-only pass  
**Overall status:** **PARTIAL** — all approved camera-only corrections and full geometry preservation **PASS** programmatically; **FAIL: none** on approved requirements; direct visual inspection **NOT TESTED**; residual approved-geometry limitations disclosed.  
**Gates:** Stage 2 final approval: **PENDING HUMAN APPROVAL** · Stage 3: **NOT AUTHORIZED**  
**Compliance disclaimer:** No accessibility, fire, structural, egress, or building-code compliance is claimed or verified.

> **Coordinate convention:** All coordinates below are **Blender world space** (`x` = Spec X 0–25 m W–E, `y` = Spec Z 0–18 m S–N, `z` = vertical height, ground = 0). Rotations are evaluated Euler XYZ in degrees.  
> **Transparency:** This AI session's model has **no image-input capability**. Direct human or AI visual observation of the nine PNGs is **NOT TESTED** throughout. Every PASS/PARTIAL verdict is an **independent programmatic verification** computed from the `.blend` files and local PNG pixels, not from the implementation report's assertions.

---

## 1) Restrictions honored

- Only this audit report was created. No `.blend`, `.py`, PNG, JSON, report, backup, temp file, or autosave was modified, regenerated, deleted, or overwritten.
- Both `.blend` files were opened **read-only** in separate headless Blender 4.5.10 LTS processes; no save operations, no render regeneration, no in-memory scene saves.
- No architectural geometry, furniture, parenting, `_frame` placeholder, database, backend, application, or deployment change; no Git commits or pushes (workspace is not a Git repo).
- No Stage 2 approval granted and no Stage 3 work started.

---

## 2) Independently verified facts

### 2.1 Method (independent of implementation-report claims)

1. **Four reports read first:** `STAGE_2B_CAMERA_CORRECTION_PLAN.md`, `STAGE_2_COMPLETE_VISUAL_REVIEW.md`, `STAGE_2_FINAL_INDEPENDENT_AUDIT.md`, `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md`.
2. **Baseline hash checks** on current `.blend`/script and both `20261223_192924` backups; prior evidence JSON/report hash cross-check against `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` and prior render hashes against `STAGE_2_COMPLETE_VISUAL_REVIEW.md`.
3. **Two fresh single-file Blender snapshots** (separate processes, avoiding Blender's multi-file `open_mainfile` crash): current `restaurant_stage2_blockout.blend` and `restaurant_stage2_blockout.pre-stage2c.20261223_192924.blend`. Each object was fingerprinted on type, parent, `matrix_world`, `matrix_local`, `matrix_parent_inverse`, local location/rotation/scale, dimensions, hide flags, display type, collections, constraints, materials, and (for meshes) a SHA-256 of world-space vertices + polygon vertex/indices + material indices. Scene-level settings (units, resolution, format, engine, active camera, frame range, world, collections, materials, counts) were likewise fingerprinted.
4. **Full recursive field-by-field diff** of scene settings and all 167 objects between current and pre-Stage-2C snapshots, capturing **every difference including harmless ones**.
5. **Independent geometry checks** on the current scene: world bounding boxes for floor and exterior walls; wall-only `BVHTree` raycasts for all 13 openings plus solid-wall control rays; full-scene `scene.ray_cast` for first-occluder identification; `bmesh` topology/modifier/transform audit; furniture check against approved `docs/stage-2/restaurant-tables.blockout.json`.
6. **Independent camera checks:** evaluated transforms, constraints, lens/ortho/clip/shift/sensor data, `world_to_camera_view` projections of building bbox, footprint, tables, chairs, `_frame` objects, and intended targets, plus center-ray and intended-target LOS raycasts.
7. **Independent PNG checks:** PNG signature, resolution, bytes, SHA-256 vs report claims, pixel differences (>10 per channel) vs `renders_corrected/` and `renders/`, luminance statistics, grey-bin histogram, and a `CAM_top_down` wall-band region-of-interest (ROI) difference check.
8. **Script diff:** unified diff of pre-Stage-2C script backup vs current script.

### 2.2 Verified hashes (current, backups, prior evidence)

| Artifact | Independently computed SHA-256 | Expected / claimed | Result |
|---|---|---|---|
| `blender/restaurant_stage2_blockout.blend` | `5285ecfdf37f51ba32d8d3249d64eff462fc52d5c022d486f397e834c6cb8061` | `5285ECFD…` | **PASS** |
| `blender/scripts/stage2_blockout.py` | `eabf0787215f2c4ffb2978e0892d3332e47572fb6144c09139025ea71e54abcf` | `EABF0787…` | **PASS** |
| `blender/backups/restaurant_stage2_blockout.pre-stage2c.20261223_192924.blend` | `f609938718c82e8408c496b1d5939ac987599eea030823723a47eac7154f69e8` | `F6099387…` (baseline) | **PASS** |
| `blender/scripts/backups/stage2_blockout.pre-stage2c.20261223_192924.py` | `956b5f23d93cee4d4dacb11516412baeaa1ed8cffa3d9a8103fc3f28b75fca17` | `956B5F23…` (baseline) | **PASS** |
| `docs/stage-2/STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` | `f321494295aa2178049a5d5d6bb8840d7344918fa884923867578b75ce828d4b` | `F3214942…` | **PASS** |
| `docs/stage-2/corrected_evidence/blender-verification.json` | `7fd6f2a6fc5f4d7bd54ad952b817ba5f88150a9ee8f88fe45e3b1696d27142ae` | `7FD6F2A6…` | **PASS** |
| `docs/stage-2/corrected_evidence/mesh-quality.json` | `363fd12a26bad8148eb8ff9e7c1f340eaa87cb0cdf8562f487b6e65b157acad3` | `363FD12A…` | **PASS** |
| `docs/stage-2/corrected_evidence/clearance-analysis.json` | `6e0bcced3b3619c30eda46f662385caac89fd725cffd9f10132a1abe428781bb` | `6E0BCCED…` | **PASS** |
| `docs/stage-2/corrected_evidence/restaurant-tables.blockout.json` | `12c5d632a76bf8a0…` | `12C5D632…` | **PASS** |
| `docs/stage-2/corrected_evidence/blockout-summary.json` | `19be90da3ce8f5cd…` | `19BE90DA…` | **PASS** |
| `docs/stage-2/restaurant-tables.blockout.json` | `a5c017723d702c831ffc67c9c17bed1d5d31dbde30f3a687b674912c0bd660d0` | `A5C01772…` | **PASS** |
| `docs/stage-2/correction-backup-verification.json` | `d58afa129828d9b2aa4037e9e03b565b1cc23bfbc594b1d5337571770d3b7b0e` | `D58AFA12…` | **PASS** |
| `docs/stage-2/STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` | `f3c0a26ed6e63b1aa15a8fffa89704d999eb7a6779d305499f2d4d1dac15f401` | `F3C0A26E…` | **PASS** |
| `blender/backups/restaurant_stage2_blockout.pre-correction.blend` | `3ca98e14d236081e…` | `3CA98E14…` | **PASS** |
| `blender/scripts/backups/stage2_blockout.pre-correction.py` | `ff858c254e2b7986…` | `FF858C25…` | **PASS** |

`docs/stage-2/stage2c_evidence/` contains exactly 3 JSONs (`blockout-summary.json`, `mesh-quality.json`, `restaurant-tables.blockout.json`), byte-identical to their `corrected_evidence/` counterparts (`19be90da…`, `363fd12a…`, `12c5d632…`) — consistent with zero geometry changes.

### 2.3 Requirement A — Camera implementation and no unapproved camera settings

Unified script diff shows changes **only inside `add_cameras()`** (helper signature gains `aim=None`; `ortho_scale` `28→36`; `CAM_perspective` Z `16→26`; `CAM_iso_overview` Z `18→26`; `CAM_entrance`, `CAM_private_dining`, `CAM_window_dining` relocated/re-aimed with `TRACK_TO` removed and explicit static Euler rotation). `build_opening_markers()` and all other functions are byte-identical.

Scene-level diff (units, METRIC/1.0; 1920×1080 @100%; PNG; `BLENDER_EEVEE_NEXT`; active camera `CAM_perspective`; frame 1–250; world; 23 collections; 17 materials; 167 objects / 154 meshes / 9 cameras) = **0 differences**.

Camera snapshot diff = **exactly 6 changed cameras**; `CAM_front_south`, `CAM_main_dining`, `CAM_side_east` are **completely unchanged** on all fields. No unapproved camera setting changed (`clip_start`, `clip_end`, `sensor_width`, `sensor_fit`, `shift_x`, `shift_y`, `type`, `ortho_scale` for non-approved cameras, and all constraints other than the three approved `TRACK_TO` removals are identical).

| Camera | Approved target (Blender world) | Independently verified current state | Verdict |
|---|---|---|---|
| `CAM_private_dining` (C-CAM-01) | `(23.8, 9.0, 2.4)` → `(17.0, 9.0, 1.2)`, 24 mm, no `TRACK_TO` | loc `(23.8, 9.0, 2.4)`; rot `(79.992, 0.000, 90.000)`; view dir `(-0.984784, 0, -0.173785)`; lens `24.0`; constraints `[]` | **PASS** |
| `CAM_window_dining` (C-CAM-02) | `(19.6, 5.0, 2.2)` → `(19.6, 2.6, 0.9)`, 20 mm, no `TRACK_TO` | loc `(19.6, 5.0, 2.2)`; rot `(61.5571, 0, 180.000)`; view dir `(0, -0.879292, -0.476283)`; lens `20.0`; constraints `[]` | **PASS** |
| `CAM_top_down` (C-CAM-03) | `ortho_scale 28 → 36`; loc/rot unchanged | loc `(12.5, 9.0, 35.0)`, rot `(0, 0, 0)`, ORTHO `36.0`; only changed field `/data/ortho_scale` | **PASS** |
| `CAM_perspective` (C-CAM-04) | Z `16 → 26`; `TRACK_TO`, 35 mm preserved | loc `(-10.0, -12.0, 26.0)`; rot `(51.593, 0, -46.9749)`; `TRACK_TO`, `35.0` preserved | **PASS** |
| `CAM_iso_overview` (C-CAM-04) | Z `18 → 26`; `TRACK_TO`, 35 mm preserved | loc `(-8.0, -8.0, 26.0)`; rot `(47.5041, 0, -50.3322)`; `TRACK_TO`, `35.0` preserved | **PASS** |
| `CAM_entrance` (C-CAM-05) | `(8.0, 1.0, 2.2)` → `(8.0, 8.0, 1.2)`, 24 mm, no `TRACK_TO` (interior hall option) | loc `(8.0, 1.0, 2.2)`; rot `(81.8699, 0, 0)`; view dir `(0, 0.98995, -0.141421)`; lens `24.0`; constraints `[]` | **PASS** |
| `CAM_front_south`, `CAM_side_east` (C-CAM-06) | unchanged | 0 changed fields in snapshot; 0.0% pixel diff | **PASS** |
| `_frame` placeholders (C-CAM-07) | unchanged | 20 `_frame` objects, all identical to baseline on every field | **PASS** |
| Approved geometry/furniture/parenting (C-CAM-08) | unchanged | see §2.4 | **PASS** |

`C-P1-2` (`CAM_main_dining` relocation) was proposed in the Stage 2B read-only plan but **not** part of the approved C-CAM-01..08 set; it was intentionally not implemented and is not a deviation.

### 2.4 Requirement B — Full geometry preservation vs pre-Stage-2C backup (all differences)

- **Object name sets:** identical (167 objects, 154 meshes, 9 cameras). `objects_only_in_backup = []`, `objects_only_in_current = []`.
- **All 161 non-camera objects:** **0 field differences** — every mesh world-geometry SHA-256, matrix, transform, dimension, hide flag, display type, collection membership, constraint, material, parent, and `matrix_parent_inverse` identical.
- **All differences (complete list, including harmless):** only 6 camera objects. The changed field paths are:
  - `CAM_entrance`: `/location`, `/rotation_euler_deg`, `/view_direction`, `/aim_point_20m`, `/constraints` (`TRACK_TO` → `[]`), `/data/lens` (`28 → 24`).
  - `CAM_private_dining`: same 6 fields (`lens 28 → 24`, loc `(14.5, 6.0, 2.4) → (23.8, 9.0, 2.4)`).
  - `CAM_window_dining`: same 6 fields (`lens 28 → 20`, loc `(20.0, -1.5, 2.2) → (19.6, 5.0, 2.2)`).
  - `CAM_top_down`: `/data/ortho_scale` only (`28 → 36`).
  - `CAM_perspective`, `CAM_iso_overview`: `/location`, `/rotation_euler_deg`, `/view_direction`, `/aim_point_20m` only (Z elevation).
  - Derivation of `/aim_point_20m` follows necessarily from the changed transforms; **no harmless difference outside these 6 approved cameras exists**.
- **Floor / envelope:** `floor_slab` bbox `(0, 0, -0.2)` → `(25, 18, 0)` = 25×18×0.2 m; `wall_ext_south`/`north` `25.0 × 0.20 × 3.6`, `wall_ext_west`/`east` `0.20 × 17.6 × 3.6`, Z `0..3.6`.
- **Openings:** wall-only BVH rays clear at all 13 openings (`D-ENT-01`, `D-EXT-02/03`, `D-INT-01..13`); `D-INT-06` below sill hits `int_z13_pass_segment` at 1.94 m and above sill is wall-clear; 6 solid-wall control rays hit expected walls. Full-scene first hits are the known solid `_frame` placeholders where present.
- **D-INT-04 Option A:** 3.000 m structural gap; central bay probe rays at `Y = 8.6/9.0/9.4` are unobstructed, while `Y = 8.0/10.0` hit `D-INT-04_screen_panel_1`/`_3`; 4 posts + 2 panels preserved.
- **Furniture / parenting:** 12/12 table world locations match approved `restaurant-tables.blockout.json` (tolerance 1e-4), zero evaluated rotation offset, 48/48 child chairs retain non-identity `matrix_parent_inverse`; total seats = 48.
- **Mesh integrity:** 154/154 meshes have 0 non-manifold edges, 0 loose vertices, 0 loose edges, 0 degenerate faces (<1e-8 m²), 0 modifiers, 0 unapplied local rotation/scale on mesh objects.
- **20 `_frame` objects:** all identical to baseline; not hollowed, moved, resized, or deleted. (Note: the earlier `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` prose says "19 frame objects" while listing 20 names; the actual pre- and post-Stage-2C count is **20** — a pre-existing documentation typo, not a Stage 2C change.)

### 2.5 Requirement C — All nine Stage 2C renders

All 9 PNGs in `docs/stage-2/renders_stage2c/` are valid PNGs at `1920×1080`; all nine SHA-256 hashes **exactly match** `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md`; all nine `renders_corrected/` SHA-256 prefixes **exactly match** `STAGE_2_COMPLETE_VISUAL_REVIEW.md`; all nine `renders/` files remain present.

| # | Render | Bytes / SHA-256 (full) | Pixels >10 vs `renders_corrected/` (max) | Independently verified framing / LOS / crops | Programmatic verdict | Human visual |
|---|---|---|---|---|---|---|
| 1 | `CAM_top_down.png` | 1,824,036 / `45fc89f740744d7de2cc5621e5136128dcacd5bdb603af104d44c9aeae74fcdb` | 62.6052% (160) | All 8 bbox corners in frame: `u [0.1528, 0.8472]`, `v [0.0556, 0.9444]`; footprint corners in frame; 12/12 tables, 48/48 chairs, 6/6 screen centers clear/self, 0 hard blocks; 0.20 m wall band ≈ 10.67 px vertically; N/S wall-band ROIs change 80.17%/73.30% of pixels >10 vs prior (mean luminance ~119 vs ~56/~71) | **PASS** | **NOT TESTED** |
| 2 | `CAM_front_south.png` | 1,317,813 / `2fb54cc3a69041e3c6218bb555eb1d63e2d38907fb53dfe0dab64c748c94d828` | 0.0000% (0) | Unchanged south elevation; bbox `u [0.0833, 0.9167]`, `v [0.3222, 0.5356]`; center ray hits `wall_ext_south` at 20.0 m (expected); furniture behind wall; solid `_frame` placeholders fill openings; wall depth not visible perpendicular | **PARTIAL** (appropriate elevation; known placeholder/limitation) | **NOT TESTED** |
| 3 | `CAM_side_east.png` | 1,395,400 / `445da5f747244a37348958ecac505147e2a7f0698e7a970f590f02f1e9e21373` | 0.0000% (0) | Unchanged east elevation; bbox `u [0.0909, 0.9091]`, `v [0.2576, 0.5485]`; center ray hits `wall_ext_east` at 20.0 m (expected); same placeholder/depth limitations | **PARTIAL** | **NOT TESTED** |
| 4 | `CAM_perspective.png` | 1,783,526 / `c8e6a925040a7477a2efc556a45085964b2cb74b6f0f174202c892a588603184` | 32.6076% (154) | Center hits `floor_slab` at 41.852 m; bbox `u [0.0884, 0.8637]`, `v [-0.1564, 0.8822]` → **south footprint corners cropped**; 12/12 tables in frame: 9 clear/self, 3 hard blocked (`int_z5_west`, `int_z5_rec_left`, `int_x15_south`); chairs 35 clear/self, 4 furniture, 9 hard; screens 5/6 clear | **PARTIAL** (residual partition occlusion + crop) | **NOT TESTED** |
| 5 | `CAM_iso_overview.png` | 1,892,643 / `7d8f9205c0fe561b320b226e07c9e007be21a3a56ed399de6564eba28ac62d63` | 38.1045% (154) | Center hits `floor_slab` at 38.488 m; bbox `u [0.0458, 0.8852]`, `v [-0.2724, 0.9445]` → **south footprint corners cropped**; 12/12 tables clear/self (0 hard); chairs 35 clear/self, 5 furniture, 8 hard; screens 5/6 clear, 1 hard (`int_x17_dining_south`) | **PARTIAL** (residual crop + chair/screen occlusion) | **NOT TESTED** |
| 6 | `CAM_entrance.png` | 1,957,806 / `94d8a315ab1a0c79bcc6133265df007e1460646f8b9d609a054775f333ead9a0` | 86.6130% (142) | Interior hall option: `T04/T05/T07/T08` all in frame, **0 hard blockers** (chair/tabletop center hits only; UVs `T04 [0.416,0.391]`, `T05 [0.689,0.391]`, `T07 [0.446,0.491]`, `T08 [0.621,0.491]`); 7/12 tables in frame with 2 hard blocked by `int_z5_rec_left`; 8/48 chairs hard blocked; center ray hits `int_z13_mid` at 12.061 m; `D-ENT-01` behind camera | **PARTIAL** (intended tables pass; door not shown) | **NOT TESTED** |
| 7 | `CAM_main_dining.png` | 2,259,817 / `d7f6973b6c60653ae9cecef8c1560f9397a45fd64ec6a4bc2c16e2805dccb191` | 0.0000% (0) | Unchanged (outside approved C-CAM scope); center hits `int_z5_mid` at 2.881 m; 3/12 tables in frame (1 self `T05`, 1 furniture `T08`, 1 hard by `int_x11_front`); 6/6 screens hard blocked by `int_x11_front` | **PARTIAL** (pre-existing deficiency retained by approved scope) | **NOT TESTED** |
| 8 | `CAM_private_dining.png` | 2,020,652 / `d4e03cb00a28d027545c35a9070aa4107b494949fe0ca0fae4fbc441c6f02466` | 77.7543% (154) | **8/8 intended objects in frame**, all self-object center hits, 0 hard blockers: `T11 [0.229,0.124]`, `T12 [0.849,0.124]`, 4 posts + 2 panels; center ray hits `floor_slab` at 13.810 m through clear central bay; 10/12 tables in frame, 8 main-dining tables hard blocked by the two approved screen panels | **PASS (intended targets)** / **PARTIAL (whole scene)** | **NOT TESTED** |
| 9 | `CAM_window_dining.png` | 2,004,369 / `363ff60f5087bfccb4d72588f0fc4fb3980797a27682f3addfc0a0e3550f66f3` | 99.9973% (131) | **4/4 intended objects in frame**, 0 hard blockers: `T09 [0.856,0.446]`, `T10 [0.144,0.446]`, `W-01_frame [0.860,0.947]`, `W-02_frame [0.537,0.947]`; center hits `floor_slab` at 4.619 m; 2/12 tables and 3/20 frames in frame, all clear/self; **low luminance contrast** std `17.24` vs `33.29–50.92` elsewhere, 75.75% of pixels in the `[32,64)` grey bin | **PASS (framing/LOS)** / **PARTIAL (contrast)** | **NOT TESTED** |

Measured luminance mean/std independently reproduced: top_down `82.56/40.02`, front_south `74.26/33.29`, side_east `78.67/35.22`, perspective `76.82/36.45`, iso_overview `79.70/38.13`, entrance `112.41/50.92`, main_dining `79.11/42.65`, private_dining `132.37/43.49`, window_dining `55.06/17.24`. Pixel-diff bounding boxes vs `renders_corrected/` are full-frame for entrance/private/window, `[102,0,1818,1079]` for top_down, `[33,127,1746,1079]` for perspective, `[0,59,1789,1079]` for iso_overview, and `None` for the three unchanged views.

### 2.6 Requirement D — Backup hashes and prior evidence preservation

- Timestamped backups `20261223_192924` exist and match the pre-Stage-2C baseline hashes exactly (`F609938718C82E84…` for `.blend`, `956B5F23D93CEE4D…` for `.py`).
- All prior directories complete and unchanged: `docs/stage-2/renders/` (9 PNGs), `docs/stage-2/renders_corrected/` (9 PNGs, all prefixes verified against `STAGE_2_COMPLETE_VISUAL_REVIEW.md`), `docs/stage-2/corrected_evidence/` (5 JSONs, hashes verified against `STAGE_2_FINAL_INDEPENDENT_AUDIT.md`), all prior reports, `docs/stage-2/restaurant-tables.blockout.json`, `docs/stage-2/correction-backup-verification.json`, and both `pre-correction` backups (`3CA98E14…`, `FF858C25…`).
- Retained by policy: `blender/restaurant_stage2_blockout.blend1`, `blender/scripts/__pycache__/stage2_blockout.cpython-311.pyc`, and all eight `%TEMP%\opencode\stage2c_*` verification artifacts cited in the implementation report (all present).

---

## 3) Implementation-report claims (separated from verified facts)

| Claim in `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` | Independent verdict |
|---|---|
| Four mandatory reports read; baseline `F6099387`/`956B5F23` verified; timestamped backups created and hash-verified | **CORROBORATED** by backup hashes and preserved evidence (reading order itself cannot be independently proven after the fact) |
| Only `add_cameras()` edited; camera-only changes C-CAM-01..08 | **CORROBORATED** by unified script diff + 2-snapshot field diff |
| C-CAM-01..05 exact before/after transforms, lenses, constraints, aim points | **CORROBORATED** on all 6 changed cameras; 3 preserved cameras exact |
| C-CAM-06/07/08 preservation of elevations, 20 `_frame` objects, geometry, furniture, parenting | **CORROBORATED** (0 differences on all 161 non-camera objects) |
| `C-P1-2` intentionally not implemented (not in approved set) | **CORROBORATED** (`CAM_main_dining` 0 changed fields, 0.0% pixel diff) |
| Geometry/mesh/furniture/opening/D-INT-04 checks PASS | **CORROBORATED** independently (wall-only BVH, bmesh, approved JSON, central-bay rays) |
| Nine 1920×1080 PNG hashes, bytes, diffs vs `renders_corrected/`, luminance stats | **CORROBORATED** exactly for all 9 renders |
| Per-render framing/LOS/crop details and residual limitations in §4–§5 | **CORROBORATED** programmatically; note §4 row 7 says "1 clear/self" for `CAM_main_dining` and our classifier labels that table hit `SELF` (intended-target center on `table_T05`), consistent |
| Direct visual inspection **NOT TESTED** | **CORROBORATED** — this audit likewise claims no visual inspection |

No implementation-report claim was found to be contradicted by independent evidence.

---

## 4) Requirement-by-requirement verdict summary

| Requirement | Verdict | Basis |
|---|---|---|
| **A.** Camera implementation incl. no unapproved camera settings | **PASS** | All C-CAM-01..08 exact; only 6 approved cameras differ; scene-level settings diff = 0; no unapproved lens/ortho/clip/shift/sensor/constraint changes. Visual outcome **NOT TESTED** |
| **A.1** Human visual inspection of nine Stage 2C renders | **NOT TESTED** | No image-input capability; mandatory human review outstanding |
| **B.** Geometry preservation vs pre-Stage-2C backup, including all differences even harmless | **PASS** | 167 objects / 154 meshes; 161 non-camera objects 0 diffs; exactly 6 changed cameras listed exhaustively; 0 mesh/topology issues; floor, walls, openings, D-INT-04, 12 tables/48 seats, parenting fix, 20 `_frame` objects verified |
| **C.** All nine renders (hashes, framing, intended objects, LOS, crops, diffs vs `renders_corrected/`) | **PARTIAL** | All 9 valid 1920×1080 PNGs with verified hashes, diffs and programmatic framing/LOS; residual crops, interior-partition occlusions, unchanged solid `_frame` placeholders, unchanged `CAM_main_dining`, and `CAM_window_dining` low contrast remain; visual appearance **NOT TESTED** |
| **C.1** `CAM_top_down` | **PASS** (programmatic) | Full footprint + both 0.20 m wall bands in frame, 12/12 + 48/48 + 6/6 clear/self; visual **NOT TESTED** |
| **C.2** `CAM_front_south`, `CAM_side_east` | **PARTIAL** | Unchanged elevations (0.0% diff), solid placeholder limitation; visual **NOT TESTED** |
| **C.3** `CAM_perspective`, `CAM_iso_overview` | **PARTIAL** | Z=26 m applied, but residual south corner crops (`v -0.1564`, `-0.2724`) and interior-partition blocks remain; visual **NOT TESTED** |
| **C.4** `CAM_entrance` | **PARTIAL** | 4 intended tables clear of hard blockers; `D-ENT-01` behind camera; center ray `int_z13_mid` at 12.061 m; visual **NOT TESTED** |
| **C.5** `CAM_main_dining` | **PARTIAL** | Unchanged by approved scope; pre-existing occlusion retained; visual **NOT TESTED** |
| **C.6** `CAM_private_dining` | **PASS (intended targets)** / **PARTIAL (whole scene)** | 8/8 intended objects in frame, clear central-bay sightline; 8 main-dining tables behind approved panels; visual **NOT TESTED** |
| **C.7** `CAM_window_dining` | **PASS (framing/LOS)** / **PARTIAL (contrast)** | 4/4 intended objects in frame, 0 hard blockers; low luminance contrast (std 17.24, 75.75% in one grey bin); visual **NOT TESTED** |
| **D.** Timestamped backup hashes and prior evidence preservation | **PASS** | Both `20261223_192924` backups and all prior renders/evidence/reports/backups/temp outputs intact and hash-verified |

**Overall audit verdict: PARTIAL** — no **FAIL** on any approved Stage 2C requirement; visual sign-off **NOT TESTED**.

---

## 5) Unresolved issues

1. **Mandatory human visual review not performed** for all nine `renders_stage2c/` PNGs, especially `CAM_top_down.png` (0.20 m wall band), `CAM_private_dining.png` (central pass-through), `CAM_window_dining.png` (low contrast), `CAM_entrance.png` (interior hall framing), and the two unchanged elevations.
2. **Residual overview crops:** `CAM_perspective` (`v -0.1564`) and `CAM_iso_overview` (`v -0.2724`) crop south footprint corners at 35 mm; not changed because C-CAM-04 authorized Z elevation only.
3. **Residual interior-partition occlusion:** 3 hard-blocked tables in `CAM_perspective`, 8 hard-blocked chairs + 1 screen in `CAM_iso_overview`, 2 tables + 8 chairs in `CAM_entrance`; `CAM_top_down` remains the authoritative 12/12 + 48/48 unoccluded view.
4. **Solid `_frame` placeholders (20 objects):** openings read as filled panels in elevations and any exterior-to-interior view; hollowing requires separate geometry approval.
5. **`CAM_entrance` trade-off:** `D-ENT-01` is behind the camera and `int_z13_mid` is the center-ray target at 12.061 m; a level straight-through entrance sightline requires geometry changes outside Stage 2C scope.
6. **`CAM_window_dining` low contrast:** programmatic framing/LOS passes, but luminance std 17.24 and 75.75% concentration in the `[32,64)` grey bin need human judgment on acceptability.
7. **`CAM_main_dining` (`C-P1-2`) unchanged:** pre-existing `int_z5_mid` obstruction at 2.881 m remains; requires separate explicit authorization to relocate.
8. **Deferred / unverified from earlier gates:** R2 door swings, R3 restroom accessibility, and two-compartment restroom planning remain **DEFERRED / NOT TESTED**; no code or building-regulatory compliance is claimed.
9. **Pre-existing documentation typo:** `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` prose says "19 frame objects" while its list and the actual scene contain 20; no geometry impact.

---

## 6) Recommendations

1. **Perform human visual inspection of all nine PNGs** in `docs/stage-2/renders_stage2c/` before making any Stage 2 approval decision; record human PASS/FAIL/PARTIAL per view separately from these programmatic findings.
2. **Decide explicitly** whether the accepted evidence set is sufficient as-is (with `CAM_top_down` authoritative for full footprint/furniture and `CAM_private_dining` for the central pass-through), or whether to authorize a separate, narrowly scoped camera-only follow-up for `CAM_main_dining` (`C-P1-2`), overview framing/lens, or `CAM_window_dining` lighting/exposure.
3. **If see-through openings are required**, seek separate explicit approval for hollow `_frame` placeholder geometry (C-P2-2); do not treat it as a camera-only correction.
4. **Keep R2/R3 and all compliance questions out of Stage 2C sign-off**; handle them under their own explicitly authorized stage with qualified human review.
5. **Retain all backups and uncleaned artifacts** (`*.blend1`, `__pycache__`, `20261223_192924` backups, `renders/`, `renders_corrected/`, `corrected_evidence/`) until after human sign-off; this audit made no deletions.
6. **Stage 2 final approval and Stage 3 authorization remain separate human decisions** — neither is granted by this audit.

---

## 7) Final status & confirmations

- **Stage 2C camera-only implementation:** independently verified **PASS** on scope, exact transforms, and full geometry/parenting preservation; **no FAIL** on approved requirements.
- **Nine Stage 2C renders:** hashes and programmatic framing/LOS verified; overall **PARTIAL** due to documented residual limitations; **human visual inspection NOT TESTED**.
- **Backups and prior evidence:** **PASS** — intact and hash-verified.
- **No modifications made by this audit** except creation of this file; no renders regenerated, no deletions, no commits/pushes, no application/database/deployment changes, no Stage 3 work.
- **Stage 2 final approval:** **PENDING HUMAN APPROVAL** · **Stage 3:** **NOT AUTHORIZED**.
