# Stage 2C — Camera-Only Correction Implementation & Verification Report

**Project:** `E:\cafe 3d booking application`  
**Date:** 2026-12-23  
**Scope:** Camera-only corrections **C-CAM-01..08** from the human-approved Stage 2B camera plan; nine new 1920×1080 renders in `docs/stage-2/renders_stage2c/`  
**Status:** **IMPLEMENTED AND PROGRAMMATICALLY VERIFIED — AWAITING HUMAN VISUAL REVIEW**  
**Gates:** Stage 2 final approval: **PENDING HUMAN APPROVAL** · Stage 3: **NOT AUTHORIZED**  
**Compliance disclaimer:** No accessibility, fire, structural, egress, or building-code compliance is claimed or verified.

> **Coordinate convention:** All camera locations, aim points, rotations, and geometry coordinates below are **Blender world space** (`x` = Spec X 0–25 m W–E, `y` = Spec Z 0–18 m S–N, `z` = vertical height, ground = 0). Rotations are evaluated Euler XYZ in degrees.  
> **Transparency:** Direct visual observation of the nine PNGs is **NOT TESTED** — this AI session's model has no image-input capability. Every PASS/PARTIAL verdict below is an **AI-assisted programmatic verification** (camera transforms, `world_to_camera_view` projections, first-occluder `scene.ray_cast` line-of-sight, geometry/mesh comparison, and local PNG pixel statistics). Human visual inspection remains mandatory.

---

## 1) Mandatory pre-implementation safeguards — PASS

Four required reports were read in full before any edit:

| Report | Purpose |
|---|---|
| `docs/stage-2/STAGE_2B_CAMERA_CORRECTION_PLAN.md` | Approved C-CAM-01..08 camera-only scope and exact transforms |
| `docs/stage-2/STAGE_2_COMPLETE_VISUAL_REVIEW.md` | AI-assisted 9-render deficiency review |
| `docs/stage-2/STAGE_2_FINAL_INDEPENDENT_AUDIT.md` | Independent geometry/mesh/furniture PASS baseline |
| `docs/stage-2/STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` | Stage 2 correction implementation record |

**Baseline SHA-256 verification (STOP condition) — matched exactly:**

| Artifact | Required prefix | Verified SHA-256 |
|---|---|---|
| `blender/restaurant_stage2_blockout.blend` | `F6099387` | `F609938718C82E8408C496B1D5939AC987599EEA030823723A47EAC7154F69E8` |
| `blender/scripts/stage2_blockout.py` | `956B5F23` | `956B5F23D93CEE4D4DACB11516412BAEAA1ED8CFFA3D9A8103FC3F28B75FCA17` |

**Timestamped pre-Stage-2C backups created and hash-verified (`20261223_192924`):**

| Backup | SHA-256 | Matches baseline |
|---|---|---|
| `blender/backups/restaurant_stage2_blockout.pre-stage2c.20261223_192924.blend` | `F609938718C82E8408C496B1D5939AC987599EEA030823723A47EAC7154F69E8` | YES |
| `blender/scripts/backups/stage2_blockout.pre-stage2c.20261223_192924.py` | `956B5F23D93CEE4D4DACB11516412BAEAA1ED8CFFA3D9A8103FC3F28B75FCA17` | YES |

No STOP condition triggered. All prior renders, evidence JSONs, reports, backups, and autosaves were preserved unchanged.

---

## 2) Exact implementation — decision by decision

Only `add_cameras()` (`blender/scripts/stage2_blockout.py`, lines 605–652) was edited. A camera-only `aim` parameter was added to the local `make_cam()` helper to set an explicit static Euler rotation in place of `TRACK_TO`; it does not affect any scene geometry, render setting, or opening-frame placeholder. The scene was regenerated headlessly with Blender 4.5.10 LTS using `--background --factory-startup --python blender/scripts/stage2_blockout.py -- --out ... --render-dir docs/stage-2/renders_stage2c --evidence-dir docs/stage-2/stage2c_evidence`.

| Decision | Camera / item | Before (exact) | After (exact) | Programmatic result |
|---|---|---|---|---|
| **C-CAM-01** | `CAM_private_dining` | Loc `(14.5, 6.0, 2.4)`; rot `(77.490, 0.000, 33.690)`; lens `28 mm`; `TRACK_TO CAM_target_center` | Loc `(23.8, 9.0, 2.4)`; rot `(79.992, 0.000, 90.000)`; lens `24 mm`; **no constraint**, aim `(17.0, 9.0, 1.2)`; view dir `(-0.9848, 0.0000, -0.1738)` | **PASS** — 8/8 intended objects in frame (`T11` UV `[0.229, 0.124]`, `T12` `[0.849, 0.124]`, all 4 D-INT-04 posts + 2 screen panels); 6/6 D-INT-04 objects clear/self; center ray hits `floor_slab` at 13.810 m through the clear central bay; central-bay probe rays at `Y=8.6/9.0/9.4` unobstructed, `Y=8.0/10.0` hit the two fixed panels |
| **C-CAM-02** | `CAM_window_dining` | Loc `(20.0, -1.5, 2.2)`; rot `(87.338, 0.000, 35.538)`; lens `28 mm`; `TRACK_TO CAM_target_center` | Loc `(19.6, 5.0, 2.2)`; rot `(61.557, 0.000, 180.000)`; lens `20 mm`; **no constraint**, aim `(19.6, 2.6, 0.9)`; view dir `(0.0000, -0.8793, -0.4763)` | **PASS (framing/LOS)** — `T09` `[0.856, 0.446]`, `T10` `[0.144, 0.446]`, `W-01_frame` `[0.860, 0.947]`, `W-02_frame` `[0.537, 0.947]`: 4/4 in frame, 0 hard blockers; center ray hits `floor_slab` at 4.619 m. See pixel-quality caveat in §5 |
| **C-CAM-03** | `CAM_top_down` | `ortho_scale = 28.0 m`; loc `(12.5, 9.0, 35.0)`; rot `(0, 0, 0)` | `ortho_scale = 36.0 m`; loc/rot unchanged; coverage `36.0 × 20.25 m` (X `-5.5..30.5`, Y `-1.125..19.125`) | **PASS** — all 8 building bbox corners in frame: UV `u [0.1528, 0.8472]`, `v [0.0556, 0.9444]`; 12/12 tables, 48/48 chairs, 6/6 screen objects in frame and unoccluded; 0.20 m wall band ≈ 10.7 px vertically |
| **C-CAM-04** | `CAM_perspective` | Loc `(-10.0, -12.0, 16.0)`; rot `(64.926, 0.000, -46.975)` | Loc `(-10.0, -12.0, 26.0)`; rot `(51.593, 0.000, -46.975)`; `TRACK_TO`, `35 mm` preserved | **PASS (elevation change)** — center ray hits `floor_slab` at 41.852 m; 12/12 tables in frame (9 clear/self, 3 hard blocked by interior partitions only); 35/48 chairs clear/self; 5/6 screens clear. Residual south bbox corner crop (`v -0.1564`) documented in §5 |
| **C-CAM-04** | `CAM_iso_overview` | Loc `(-8.0, -8.0, 18.0)`; rot `(58.375, 0.000, -50.332)` | Loc `(-8.0, -8.0, 26.0)`; rot `(47.504, 0.000, -50.332)`; `TRACK_TO`, `35 mm` preserved | **PASS (elevation change)** — center ray hits `floor_slab` at 38.488 m; 12/12 tables clear/self (0 hard); 6/6 screens in frame (5 clear, 1 hard by `int_x17_dining_south`); 35/48 chairs clear/self. Residual south bbox corner crop (`v -0.2724`) documented in §5 |
| **C-CAM-05** | `CAM_entrance` | Loc `(8.0, -6.0, 2.2)`; rot `(87.806, 0.000, -16.699)`; lens `28 mm`; `TRACK_TO CAM_target_center` | Loc `(8.0, 1.0, 2.2)`; rot `(81.870, 0.000, 0.000)`; lens `24 mm`; **no constraint**, aim `(8.0, 8.0, 1.2)`; view dir `(0.0000, 0.9899, -0.1414)` | **PASS (interior hall option)** — `T04/T05/T07/T08` all in frame with 0 hard blockers (only nearby chairs/tabletops at their centers); 7/12 tables in frame, 2 hard blocked by `int_z5_rec_left`; 8/48 chairs hard blocked; center ray hits `int_z13_mid` at 12.061 m. `D-ENT-01` is behind the camera (not shown) |
| **C-CAM-06** | `CAM_front_south`, `CAM_side_east` | Front `(12.5, -20.0, 3.0)`, rot `(90, 0, 0)`, ORTHO `30.0`; Side `(45.0, 9.0, 3.0)`, rot `(90, 0, 90)`, ORTHO `22.0` | **Unchanged** (exact transform and data equality verified) | **PASS (preservation)** — 0.0% pixel difference vs `renders_corrected/`, SHA-256 identical to prior renders |
| **C-CAM-07** | Solid `_frame` opening markers | 20 `_frame` objects, solid boxes filling openings | **Unchanged** — not hollowed, resized, moved, or deleted; all 20 transforms/dimensions/parents identical to baseline | **PASS (preservation)** |
| **C-CAM-08** | All approved geometry, furniture, parenting | 167 objects / 154 meshes; 25×18 m; 12 tables / 48 seats; parenting fix retained | **Unchanged** — no wall, partition, opening, screen, table, chair, reception, Zone J, or `_frame` edits | **PASS (preservation)** — see §3 |

**Important scope note:** The Stage 2B read-only plan additionally proposed `C-P1-2` (relocating `CAM_main_dining`). That item was **not included** in the human-approved C-CAM-01..08 Stage 2C decision set, so `CAM_main_dining` was intentionally left **unchanged**. See §5.

---

## 3) Geometry & mesh preservation verification — PASS

Independent read-only Blender comparison of the pre-Stage-2C backup `.blend` vs the regenerated `.blend`:

| Check | Result | Evidence |
|---|---|---|
| Object name set | **Identical** — 167 objects, 154 meshes, 9 cameras, 36 `table_T*` (12 table tops + 24 leaf parts), 48 `chair_T*` | `stage2c_verification.json` |
| Floor slab | **PASS** — bbox `(0, 0, -0.2)` to `(25.0, 18.0, 0.0)` = exactly 25×18×0.2 m | `stage2c_verification.json` |
| Exterior walls | **PASS** — south/north `25.0 × 0.20 × 3.6`, west/east `0.20 × 17.6 × 3.6`; all at Z `0..3.6` | `stage2c_verification.json` |
| All 13 openings + sill control | **PASS** — wall-only BVH rays through `D-ENT-01`, `D-EXT-02/03`, `D-INT-01..13` all clear; `D-INT-06` below sill hits `int_z13_pass_segment`, above sill clear; 6 solid-wall control rays hit expected walls | `stage2c_openings.json` |
| D-INT-04 Option A | **PASS** — 3.000 m structural gap; 4 posts at `X=17.0, Y=7.5/8.5/9.5/10.5`; panels `_1` `(17.0, 8.0, 1.1)` and `_3` `(17.0, 10.0, 1.1)`; `Y=8.6/9.0/9.4` rays clear, `Y=8.0/10.0` hit panels | `stage2c_verification.json`, `stage2c_openings.json` |
| `_frame` objects | **PASS** — all 20 identical to baseline (`frames_identical_to_baseline: true`) | `stage2c_verification.json` |
| 12 tables / 48 seats | **PASS** — every table world location matches approved `docs/stage-2/restaurant-tables.blockout.json`, zero rotation offset, exact capacity, all 48 child chairs retain non-identity `matrix_parent_inverse` parenting fix | `stage2c_verification.json` |
| Mesh integrity | **PASS** — 154/154 meshes: 0 non-manifold edges, 0 loose vertices, 0 loose edges, 0 degenerate faces, 0 modifiers; `cleanup_performed: []`, `remaining_artifacts: []` in `stage2c_evidence/mesh-quality.json` | `stage2c_verification.json`, `stage2c_evidence/mesh-quality.json` |
| Prior evidence preserved | **PASS** — `corrected_evidence/blender-verification.json` (`7FD6F2A6…`), `mesh-quality.json` (`363FD12A…`), `clearance-analysis.json` (`6E0BCCED…`), `restaurant-tables.blockout.json` (`12C5D632…`), `blockout-summary.json` (`19BE90DA…`) hashes match `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` exactly | SHA-256 |

---

## 4) Nine Stage 2C renders — paths, hashes, diffs, and per-render status

All nine PNGs in `docs/stage-2/renders_stage2c/` are valid `1920×1080` PNG files rendered at 100% with EEVEE. Prior `docs/stage-2/renders/`, `docs/stage-2/renders_corrected/`, and `docs/stage-2/corrected_evidence/` were **not modified**; the nine `renders_corrected/` SHA-256 prefixes match `STAGE_2_COMPLETE_VISUAL_REVIEW.md` exactly.

| # | Render (`docs/stage-2/renders_stage2c/…`) | Bytes | SHA-256 | Pixels >10 vs `renders_corrected/` | Programmatic status | Human visual status |
|---|---|---|---|---|---|---|
| 1 | `CAM_top_down.png` | 1,824,036 | `45fc89f740744d7de2cc5621e5136128dcacd5bdb603af104d44c9aeae74fcdb` | 62.605% (max 160) | **PASS** — full 25×18 m and both 0.20 m walls in frame; 12/12 tables, 48/48 chairs, 6/6 screens unoccluded | **NOT TESTED** |
| 2 | `CAM_front_south.png` | 1,317,813 | `2fb54cc3a69041e3c6218bb555eb1d63e2d38907fb53dfe0dab64c748c94d828` | 0.000% (max 0) | **PARTIAL** — unchanged south elevation (`u [0.0833, 0.9167]`, `v [0.3222, 0.5356]`); solid `_frame` placeholders fill openings; wall depth not visible in elevation | **NOT TESTED** |
| 3 | `CAM_side_east.png` | 1,395,400 | `445da5f747244a37348958ecac505147e2a7f0698e7a970f590f02f1e9e21373` | 0.000% (max 0) | **PARTIAL** — unchanged east elevation (`u [0.0909, 0.9091]`, `v [0.2576, 0.5485]`); same placeholder/depth limitations | **NOT TESTED** |
| 4 | `CAM_perspective.png` | 1,783,526 | `c8e6a925040a7477a2efc556a45085964b2cb74b6f0f174202c892a588603184` | 32.608% (max 154) | **PARTIAL** — 12/12 tables in frame, 9 clear/self, 3 hard blocked by interior partitions (`int_z5_west`, `int_z5_rec_left`, `int_x15_south`); 35/48 chairs clear/self; 5/6 screens clear; south footprint corners cropped (`v -0.1564`) | **NOT TESTED** |
| 5 | `CAM_iso_overview.png` | 1,892,643 | `7d8f9205c0fe561b320b226e07c9e007be21a3a56ed399de6564eba28ac62d63` | 38.105% (max 154) | **PARTIAL** — 12/12 tables clear/self (0 hard); 6/6 screens in frame (5 clear, 1 hard); 35/48 chairs clear/self; south footprint corners cropped (`v -0.2724`) | **NOT TESTED** |
| 6 | `CAM_entrance.png` | 1,957,806 | `94d8a315ab1a0c79bcc6133265df007e1460646f8b9d609a054775f333ead9a0` | 86.613% (max 142) | **PARTIAL** — interior hall view; `T04/T05/T07/T08` in frame, 0 hard blockers; 7/12 tables in frame with 2 hard blocked by `int_z5_rec_left`; `D-ENT-01` behind camera | **NOT TESTED** |
| 7 | `CAM_main_dining.png` | 2,259,817 | `d7f6973b6c60653ae9cecef8c1560f9397a45fd64ec6a4bc2c16e2805dccb191` | 0.000% (max 0) | **PARTIAL** — unchanged by approved scope; center ray hits `int_z5_mid` at 2.881 m; 3/12 tables in frame (1 clear/self, 1 furniture, 1 hard) | **NOT TESTED** |
| 8 | `CAM_private_dining.png` | 2,020,652 | `d4e03cb00a28d027545c35a9070aa4107b494949fe0ca0fae4fbc441c6f02466` | 77.754% (max 154) | **PASS (intended targets)** / **PARTIAL (whole-scene)** — `T11`, `T12`, all 4 posts and 2 panels in frame; clear central-bay sightline; 8/10 in-frame tables hard blocked are main-dining tables behind the approved screen panels | **NOT TESTED** |
| 9 | `CAM_window_dining.png` | 2,004,369 | `363ff60f5087bfccb4d72588f0fc4fb3980797a27682f3addfc0a0e3550f66f3` | 99.997% (max 131) | **PASS (framing/LOS)** / **PARTIAL (pixel contrast)** — `T09`, `T10`, `W-01_frame`, `W-02_frame` 4/4 in frame, 0 hard blockers; low luminance contrast (std 17.24; 75.8% of pixels in the `[32, 64)` grey bin) flagged for human review | **NOT TESTED** |

`renders_stage2c/` luminance mean/std by render: top_down `82.56/40.02`, front_south `74.26/33.29`, side_east `78.67/35.22`, perspective `76.82/36.45`, iso_overview `79.70/38.13`, entrance `112.41/50.92`, main_dining `79.11/42.65`, private_dining `132.37/43.49`, window_dining `55.06/17.24`.

---

## 5) Deviations, residual limitations, and blockers

1. **No unapproved geometry or settings changed.** `Compare-Object` of the pre-Stage-2C script backup vs the new script shows differences **only** inside `add_cameras()`; `build_opening_markers()` (lines 438–474) and all other functions are byte-identical.
2. **`C-P1-2` (`CAM_main_dining`) not implemented.** It appeared in the Stage 2B proposed plan but **not** in the human-approved C-CAM-01..08 Stage 2C decision list. `CAM_main_dining` remains unchanged (0.0% pixel diff). If desired, this requires a separate explicit human authorization.
3. **Solid `_frame` placeholders (C-CAM-07).** All 20 `_frame` objects remain solid opaque boxes; elevations and any exterior-to-interior eye-level view therefore show filled panels rather than voids. Hollowing them is a separate geometry change and was **not** performed.
4. **Residual interior-partition occlusion.** Raising `CAM_perspective` and `CAM_iso_overview` to Z=26 m removed exterior-wall occlusion of tables but left 3 and 0 hard table blocks respectively from approved 3.6 m interior partitions; `CAM_entrance` has 2 hard-blocked in-frame tables from `int_z5_rec_left`. `CAM_top_down` remains the authoritative 12/12 + 48/48 unoccluded evidence view.
5. **Overview bbox corner crops.** Building 8-corner bbox UV `v` reaches `-0.1564` (`CAM_perspective`) and `-0.2724` (`CAM_iso_overview`) — the south footprint corners are cropped at 35 mm; no C-CAM decision authorized lens or position changes beyond Z elevation, so this is disclosed rather than altered.
6. **`CAM_entrance` trade-off.** The approved interior hall option `(8.0, 1.0, 2.2)` → `(8.0, 8.0, 1.2)` clears the `W-08_frame`/`D-ENT-01_frame` occlusion but places `D-ENT-01` behind the camera and still has `int_z13_mid` as the center-ray target at 12.061 m. A level straight-through entrance sightline would require geometry changes and was explicitly excluded.
7. **`CAM_window_dining` low contrast.** Programmatic framing/LOS passes 4/4 intended targets with 0 hard blockers, but the new render is notably dim and low-contrast (luminance std 17.24 vs 33–51 for other views, 75.8% in one 32-level grey bin). Human visual review should decide whether this is acceptable for the blockout.
8. **Direct visual inspection: NOT TESTED.** No human or AI visual judgment of any PNG appearance is claimed.
9. **Backups/autosaves retained.** `blender/restaurant_stage2_blockout.blend1`, `blender/scripts/__pycache__/stage2_blockout.cpython-311.pyc`, both pre-Stage-2C backups, and all earlier backups were left untouched.

---

## 6) Modified / created files and hashes

**Modified:**

| File | Before SHA-256 | After SHA-256 |
|---|---|---|
| `blender/scripts/stage2_blockout.py` | `956B5F23D93CEE4D4DACB11516412BAEAA1ED8CFFA3D9A8103FC3F28B75FCA17` | `EABF0787215F2C4FFB2978E0892D3332E47572FB6144C09139025EA71E54ABCF` |
| `blender/restaurant_stage2_blockout.blend` | `F609938718C82E8408C496B1D5939AC987599EEA030823723A47EAC7154F69E8` | `5285ECFDF37F51BA32D8D3249D64EFF462FC52D5C022D486F397E834C6CB8061` |

**Created (all new; no prior evidence overwritten):**
- `blender/backups/restaurant_stage2_blockout.pre-stage2c.20261223_192924.blend` — `F609938718C82E8408C496B1D5939AC987599EEA030823723A47EAC7154F69E8`
- `blender/scripts/backups/stage2_blockout.pre-stage2c.20261223_192924.py` — `956B5F23D93CEE4D4DACB11516412BAEAA1ED8CFFA3D9A8103FC3F28B75FCA17`
- `docs/stage-2/renders_stage2c/` — 9 PNGs (hashes in §4)
- `docs/stage-2/stage2c_evidence/` — `blockout-summary.json`, `mesh-quality.json`, `restaurant-tables.blockout.json` (generator output in a new directory)
- `docs/stage-2/STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` — this report

**Preserved unchanged:** `docs/stage-2/renders/*.png`, `docs/stage-2/renders_corrected/*.png`, `docs/stage-2/corrected_evidence/*`, `docs/stage-2/restaurant-tables.blockout.json`, `docs/stage-2/correction-backup-verification.json`, all prior reports, all earlier backups/autosaves. No booking application, database, backend, deployment, or configuration files were touched.

**Verification evidence (outside workspace, read-only outputs):** `%TEMP%\opencode\stage2c_verification.json`, `stage2c_openings.json`, `stage2c_camera_visibility.json`, `stage2c_pixel_analysis.json`, `stage2c_verify.py`, `stage2c_openings.py`, `stage2c_camera_visibility.py`, `stage2c_pixel_check.py`.

---

## 7) Git status and commits

`git -C "E:\cafe 3d booking application" status --short` reports `?? blender/` and `?? docs/`. The workspace is **not a Git repository**; **no commits, pushes, or Git history changes were made**.

---

## 8) Final status and required human decisions

- **Stage 2C camera-only implementation:** **COMPLETE** — C-CAM-01..08 applied and programmatically verified with **no FAIL** on approved corrections and **no geometry/parenting regressions**.
- **Human visual inspection:** **NOT TESTED / REQUIRED** — please inspect all nine PNGs in `docs/stage-2/renders_stage2c/`, with particular attention to `CAM_top_down.png` (0.20 m wall band), `CAM_private_dining.png` (central pass-through), `CAM_window_dining.png` (contrast), `CAM_entrance.png` (interior hall framing), and the two unchanged elevations.
- **Stage 2 final approval:** **PENDING HUMAN APPROVAL** — not granted by this report.
- **Stage 3:** **NOT AUTHORIZED** — not started.
- **Deferred / not tested:** R2 door swings, R3 restroom accessibility, hollow `_frame` placeholders, `C-P1-2` `CAM_main_dining` relocation. No accessibility, fire, structural, egress, or building-code compliance is claimed.
