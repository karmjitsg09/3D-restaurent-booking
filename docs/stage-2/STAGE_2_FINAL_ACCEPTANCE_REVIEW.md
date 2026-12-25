# Stage 2 — Final Acceptance Review (Consolidated, Read-Only)

**Project:** `E:\cafe 3d booking application`  
**Review date:** 2026-12-24  
**Type:** Consolidated read-only acceptance preparation, combining the six existing Stage 2 reports with fresh independent technical checks and fresh programmatic inspection of the nine Stage 2C renders  
**Status:** **PREPARED — AWAITING HUMAN VISUAL INSPECTION AND EXPLICIT HUMAN APPROVAL**  
**Gates:** Stage 2 final approval: **PENDING HUMAN APPROVAL** (not granted here) · Stage 3: **NOT AUTHORIZED** (not started)  
**Compliance disclaimer:** No accessibility, fire, structural, egress, or building-code compliance is claimed, verified, or assumed.

> **Transparency on visual inspection:** This session's model **cannot ingest images** (local PNG read returned `this model does not support image input`). Therefore **human visual inspection is NOT TESTED**, and no by-eye aesthetic, lighting, or occlusion judgment is claimed. All render findings below are explicitly labeled **programmatically inspected** and are reproducible from local files.  
> **Tools used:** Local file reads, SHA-256 hashing, headless Blender 4.5.10 LTS read-only scene extraction, and Python/PIL/numpy pixel analysis. **Browse MCP was not used** — all evidence is local.

---

## 0) Scope, status legend, and restrictions honored

### 0.1 Status legend

| Status | Meaning in this report |
|---|---|
| **PASS** | Requirement verified by direct, reproducible evidence in this review or cited independent audits. |
| **FAIL** | Requirement demonstrably not met. |
| **PARTIAL** | Core requirement met, but a documented limitation, caveat, or residual defect remains. |
| **NOT TESTED** | Not evaluated here; requires human visual inspection, a deferred stage, or qualified professional review. |

### 0.2 Prior documents read in full

1. `docs/stage-2/STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md`
2. `docs/stage-2/STAGE_2_FINAL_INDEPENDENT_AUDIT.md`
3. `docs/stage-2/STAGE_2_COMPLETE_VISUAL_REVIEW.md`
4. `docs/stage-2/STAGE_2B_CAMERA_CORRECTION_PLAN.md`
5. `docs/stage-2/STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md`
6. `docs/stage-2/STAGE_2C_FINAL_INDEPENDENT_AUDIT.md`

Supporting references: `docs/stage-1/stage-1-floor-plan-validation.md` (approved door schedule), `docs/stage-2/stage-2-blockout-report.md`, `docs/stage-2/restaurant-tables.blockout.json`, `docs/stage-2/correction-backup-verification.json`, `docs/stage-2/blender-verification.json`, `docs/stage-2/corrected_evidence/*`, `docs/stage-2/stage2c_evidence/*`.

### 0.3 Restrictions honored

- **No Blender geometry modified:** no walls, openings, doors, furniture, materials, parenting, or `_frame` placeholders changed.
- **No camera settings modified:** current `.blend` and `stage2_blockout.py` read-only; script diff checked against backup only.
- **No renders regenerated;** no PNG overwritten or deleted.
- **No application code, database, backend, deployment, or configuration modified.**
- **No Git commits, pushes, or history changes.**
- **Stage 3 not started; Stage 2 not approved.**
- Only this report was created inside the project. Temporary verification scripts/JSONs were written exclusively to `C:\Users\Karmjit.S.G\AppData\Local\Temp\opencode\stage2_final_acceptance\` (outside the project).

---

## 1) Consolidated requirement matrix

Statuses below cover every required investigation item. Each row gives its evidence source and explanation.

| ID | Requirement | Status | Evidence source | Explanation |
|---|---|---|---|---|
| **A-01** | Approved **25 × 18 m** footprint | **PASS** | Fresh read-only Blender extraction of `blender/restaurant_stage2_blockout.blend`; `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` §4.1; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.4 | `floor_slab` world bbox X `0.0..25.0`, Y `0.0..18.0`, Z `-0.2..0.0` → exactly `25.0 × 18.0 × 0.2 m` (450 m²). Units `METRIC`, `scale_length = 1.0`. |
| **A-02** | Exterior wall **thickness 0.20 m** and **height 3.60 m** on all four sides | **PASS** | Fresh Blender envelope bboxes; `STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` §4.1 (C1 root cause); both independent audits | `wall_ext_south` `25.0 × 0.20 × 3.6` (Y 0.0..0.2), `wall_ext_north` `25.0 × 0.20 × 3.6` (Y 17.8..18.0), `wall_ext_west` `0.20 × 17.6 × 3.6` (X 0.0..0.2), `wall_ext_east` `0.20 × 17.6 × 3.6` (X 24.8..25.0), all Z 0..3.6. South/north were 0.40 m before C1 (`FAST`→`EXACT` boolean solver fix). **Visual** direct measurement of the 0.20 m wall band in renders remains **NOT TESTED** (§3–§4). |
| **A-03** | All approved **door openings** (D-ENT-01, D-EXT-02/03, D-INT-01..13) and food pass D-INT-06 | **PASS** (wall cutouts & dimensions) / **PARTIAL** (visual representation) | Fresh wall-segment bbox gap measurements + local wall-plane BVH raycasts + frame dimensions; `docs/stage-1/stage-1-floor-plan-validation.md` §door schedule; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.4 | All 16 door openings plus D-INT-06 pass verified clear at their centers with no wall hit; segment gaps and frame dimensions match approved widths (2.0, 1.0, 1.0, 3.0, 2.8, 2.4, 3.0, 1.0, 0.9×7, and 2.0×1.2 m pass above 1.05 m sill); solid control ray hits `wall_ext_south`. **Caveat:** all 20 `_frame` objects remain solid opaque placeholder boxes filling opening volumes, so elevations/exterior views show filled panels rather than voids — see VQ-03. |
| **A-04** | **D-INT-04** 3.0 m opening and central pass-through (Option A) | **PASS** | Fresh Blender wall-gap + object bbox + full-scene central-bay raycasts; `STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` §4.2; `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` §4.3; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.4 | `int_x17_dining_south` max Y 7.5 → `int_x17_dining_north` min Y 10.5 = **3.000 m** structural gap. Four posts `D-INT-04_post_7.5/8.5/9.5/10.5` (0.08×0.08×2.3 at X=17.0); two fixed panels `_1` (Y 7.52..8.48) and `_3` (Y 9.52..10.48), each 0.04×0.96×2.2; `_2` absent. Full-scene rays at Y=8.6/9.0/9.4 return **None**; Y=8.0/10.0 hit panels `_1`/`_3`. Clear face-to-face width between 8.5/9.5 posts = **0.92 m** (planning dimension only; **no** egress/accessibility compliance claimed). |
| **A-05** | **12 tables and 48 seats** | **PASS** | Fresh Blender object/world-transform check vs `docs/stage-2/restaurant-tables.blockout.json`; `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` §5; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.4 | 12 `table_T01`–`table_T12`, **48 separate `chair_T*` objects** (seat distribution 2,2,4,4,4,4,4,4,4,4,6,6 = 48), 12 bases, 12 wire clearance markers. 12/12 table world centers, dimensions, and zero rotations match approved metadata (max deviation < 0.001 m); 48/48 chairs retain non-identity `matrix_parent_inverse` (world positions correct, no doubled offsets). |
| **A-06** | **Six approved camera changes** (Stage 2C C-CAM-01..05, six cameras) | **PASS** | Fresh two-blend camera snapshot diff (current vs `pre-stage2c.20261223_192924.blend`); unified script diff; `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` §2; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.3 | Exactly **6 cameras changed** and **3 cameras unchanged** (`CAM_front_south`, `CAM_side_east`, `CAM_main_dining`); 0 non-camera object differences in our snapshot; script diff confined to `add_cameras()` lines 614–651. Exact transforms in §2.6. Visual outcome of those cameras remains **NOT TESTED** (§4). |
| **A-07** | **Original evidence and backups preserved** | **PASS** | Fresh SHA-256 of all 70 project files; `docs/stage-2/correction-backup-verification.json`; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.2, §2.6 | All originals (`docs/stage-2/renders/`, `blender-verification.json`, `blockout-summary.json`, `restaurant-tables.blockout.json`, `stage-2-blockout-report.md`, `STAGE_2_INDEPENDENT_AUDIT.md`, `STAGE_2_CORRECTION_PLAN.md`), intermediate evidence (`renders_corrected/`, `corrected_evidence/`), reports, and all four backups (`pre-correction` ×2, `pre-stage2c.20261223_192924` ×2) match previously recorded hashes. Details in §2.7. |
| **A-08** | **Nine latest Stage 2C renders** present and programmatically valid | **PASS** (file integrity) / **PARTIAL** (visual adequacy) | Fresh PIL/numpy inspection of all 9 PNGs in `docs/stage-2/renders_stage2c/`; `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` §4; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.5 | 9/9 valid `1920×1080` PNGs; all SHA-256 hashes match Stage 2C reports exactly; all non-blank; 6 changed vs `renders_corrected/`, 3 unchanged by approved scope. Residual visual-quality issues documented in §3 and §5. |
| **A-09** | **Human visual inspection** of the nine Stage 2C renders | **NOT TESTED** | Local PNG read error: `this model does not support image input`; all six prior reports likewise state visual inspection `NOT TESTED` | No human or AI by-eye observation is claimed. Mandatory human review of all nine PNGs remains open; checklist in §4. |
| **A-10** | Mesh integrity / non-manifold geometry (C3) | **PASS** | Fresh `bmesh` audit of all 154 mesh objects; `corrected_evidence/mesh-quality.json`; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.4 | 0 non-manifold edges, 0 loose vertices, 0 loose edges, 0 degenerate faces (<1e-8 m²), 0 modifiers across 154 meshes. No cleanup artifacts recorded (`cleanup_performed: []`, `remaining_artifacts: []`). |
| **A-11** | **Building-code / accessibility / fire / egress / structural compliance** | **NOT TESTED** | `docs/stage-1/stage-1-floor-plan-validation.md` §egress notes; all Stage 2 reports' compliance disclaimers | Must **not** be assumed from planning-level geometry. See §6 for explicit list of untested items. |

**No FAIL was found on any approved Stage 2 / 2C technical requirement.** Overall acceptance status is **PARTIAL** pending human visual inspection and human decisions on documented residual limitations.

---

## 2) Independently verified technical results

Fresh read-only checks executed in this review (not taken on trust from prior reports):

- Headless **Blender 4.5.10 LTS** (`--background --factory-startup`), opening `blender/restaurant_stage2_blockout.blend` and `blender/backups/restaurant_stage2_blockout.pre-stage2c.20261223_192924.blend` in **separate processes**, with no save or render operation.
- World bounding boxes via `matrix_world @ bound_box`; wall-only `BVHTree.FromObject` raycasts at each opening plane (0.5 m before center, 1.0 m length) plus solid control rays; full-scene `scene.ray_cast` for D-INT-04 central-bay probes; `bmesh` topology audit; `world_to_camera_view`-independent camera transform comparison; SHA-256 recomputation of all project files; Python `difflib` comparison of stage2 script backups.

### 2.1 Envelope (fresh Blender extraction)

| Object | Dimensions (m) | World bbox min → max (m) | Status |
|---|---|---|---|
| `floor_slab` | 25.0 × 18.0 × 0.2 | (0, 0, −0.2) → (25, 18, 0) | **PASS** |
| `wall_ext_south` | 25.0 × **0.2** × **3.6** | (0, 0.0, 0) → (25, 0.2, 3.6) | **PASS** |
| `wall_ext_north` | 25.0 × **0.2** × **3.6** | (0, 17.8, 0) → (25, 18.0, 3.6) | **PASS** |
| `wall_ext_west` | **0.2** × 17.6 × **3.6** | (0.0, 0.2, 0) → (0.2, 17.8, 3.6) | **PASS** |
| `wall_ext_east` | **0.2** × 17.6 × **3.6** | (24.8, 0.2, 0) → (25.0, 17.8, 3.6) | **PASS** |
| `ceiling_slab_blockout` | 25.0 × 18.0 × 0.12 | present, hidden in viewport and render | **PASS** (reference) |

Scene settings: `METRIC`, `scale_length 1.0`, `1920×1080 @ 100%`, `BLENDER_EEVEE_NEXT`, active camera `CAM_perspective`, **167 objects / 154 meshes / 9 cameras / 20 `_frame` objects**.

### 2.2 Approved door openings and food pass (fresh wall-plane raycasts + segment gaps)

Approved schedule source: `docs/stage-1/stage-1-floor-plan-validation.md` lines 93–108; `docs/stage-2/stage-2-blockout-report.md` §4.2.

| Opening | Approved width (m) | Wall-segment gap / frame evidence (m) | Wall-plane BVH center ray | Status |
|---|---:|---|---|---|
| `D-ENT-01` (south main) | 2.00 | `D-ENT-01_frame` 2.0 × 0.24 × 2.4 | no wall hit | **PASS** |
| `D-EXT-02` (east rear exit) | 1.00 | `D-EXT-02_frame` 0.24 × 1.0 × 2.1 | no wall hit | **PASS** |
| `D-EXT-03` (north delivery) | 1.00 | `D-EXT-03_frame` 1.0 × 0.24 × 2.1 | no wall hit | **PASS** |
| `D-INT-01` (reception→main) | 3.00 | `int_z5_rec_left` max X 6.5 → `int_z5_mid` min X 9.5 = **3.0** | no wall hit | **PASS** |
| `D-INT-02` (waiting→window) | 2.80 | `int_x15_south` max Y 1.2 → `int_x15_north` min Y 4.0 = **2.8** | no wall hit | **PASS** |
| `D-INT-03` (waiting→main) | 2.40 | `int_z5_mid` max X 11.8 → `int_z5_right` min X 14.2 = **2.4** | no wall hit | **PASS** |
| `D-INT-04` (main→private) | 3.00 | `int_x17_dining_south` max Y 7.5 → `int_x17_dining_north` min Y 10.5 = **3.0** | no wall hit | **PASS** |
| `D-INT-05` (kitchen service) | 1.00 | `D-INT-05_frame` 1.0 × 0.16 × 2.1; gap `int_z13_mid` 8.5 → `int_z13_east` 9.5 = **1.0** | no wall hit | **PASS** |
| `D-INT-06` (food pass) | 2.00 × 1.20, sill 1.05 | `D-INT-06_frame` 2.0 × 0.16 × 1.2 (Z 1.05..2.25); cutout in `int_z13_pass_segment` | no wall hit at z=1.5; **hit `int_z13_pass_segment` at z=0.5** (below sill) | **PASS** |
| `D-INT-07` (kitchen→service) | 0.90 | `D-INT-07_frame` 0.16 × 0.9 × 2.1; gap `int_x10_south` 15.0 → `int_x10_north` 15.9 = **0.9** | no wall hit | **PASS** |
| `D-INT-08` (service→storage) | 0.90 | `D-INT-08_frame` 0.16 × 0.9 × 2.1; gap 15.0 → 15.9 = **0.9** | no wall hit | **PASS** |
| `D-INT-09` (storage→Zone J) | 0.90 | `D-INT-09_frame` 0.16 × 0.9 × 2.1; gap 15.0 → 15.9 = **0.9** | no wall hit | **PASS** |
| `D-INT-10` (WC-1 entry) | 0.90 | `D-INT-10_frame` 0.9 × 0.16 × 2.1; `int_z5_west` 1.2 → `int_z5_rest_mid` 2.1 = **0.9** | no wall hit | **PASS** |
| `D-INT-11` (WC-2 entry) | 0.90 | `D-INT-11_frame` 0.9 × 0.16 × 2.1; `int_z5_rest_mid` 2.9 → `int_z5_rec_left` 3.8 = **0.9** | no wall hit | **PASS** |
| `D-INT-12` (WC-1 door) | 0.90 | `D-INT-12_frame` 0.9 × 0.14 × 2.1; `rest_partition_z39_left` 1.2 → `_mid` 2.1 = **0.9** | no wall hit | **PASS** |
| `D-INT-13` (WC-2 door) | 0.90 | `D-INT-13_frame` 0.9 × 0.14 × 2.1; `rest_partition_z39_mid` 2.9 → `_right` 3.8 = **0.9** | no wall hit | **PASS** |
| `CONTROL_solid_south` | — | solid wall at X=12.5 | **hit `wall_ext_south` at 0.4 m** (method control) | **PASS** |

### 2.3 D-INT-04 Option A (fresh check)

| Element | Freshly measured value | Status |
|---|---|---|
| Structural opening | `int_x17_dining_south` max Y = 7.5 → `int_x17_dining_north` min Y = 10.5 = **3.000 m** | **PASS** |
| Posts (4) | `post_7.5`, `post_8.5`, `post_9.5`, `post_10.5`, each 0.08 × 0.08 × 2.3 at X=17.0 | **PASS** |
| Panels (2) | `screen_panel_1` Y 7.52..8.48, `screen_panel_3` Y 9.52..10.48, each 0.04 × 0.96 × 2.2; `screen_panel_2` absent | **PASS** |
| Central pass-through | Face-to-face clear width between 8.5 and 9.5 posts = **0.92 m**; full-scene rays at Y=8.6, 9.0, 9.4 → **None**; Y=8.0 → `screen_panel_1`, Y=10.0 → `screen_panel_3` | **PASS** (planning only; no code claim) |

### 2.4 Furniture, parenting, mesh integrity (fresh check)

- Table count **12**; chair count **48**; bases **12**; 0.9 m wire clearance markers **12** (`hide_render = True` — non-rendered aids).
- 12/12 table world centers, dimensions (top 0.05 m at z=0.725; assembly 0.75 m high), and rotations `(0,0,0)` match `docs/stage-2/restaurant-tables.blockout.json`; seat capacities 2+2+4+4+4+4+4+4+4+4+6+6 = **48**.
- 48/48 chairs have non-identity `matrix_parent_inverse` (keep-transform parenting intact).
- `bmesh`: **0 non-manifold edges, 0 loose vertices, 0 loose edges, 0 degenerate faces, 0 modifiers** across 154 mesh objects.
- Documented tight clearances and 6 wire-marker overlap pairs remain unchanged (`docs/stage-2/corrected_evidence/clearance-analysis.json`): T06/T07/T08 north 1.165 m, T12 north 1.115 m, T11–T12 1.150 m; main dining aisles 1.550 m / 1.550 m / 1.650 m. **Planning-level only, not a circulation simulation or code check.**

### 2.5 Six approved camera changes (fresh current-vs-backup diff)

The approved Stage 2C set **C-CAM-01..05** comprises **six changed cameras**; **C-CAM-06..08** were preservation decisions. Exact independently measured differences:

| Decision | Camera | Pre-Stage-2C baseline | Current `.blend` | Status |
|---|---|---|---|---|
| C-CAM-01 | `CAM_private_dining` | `(14.5, 6.0, 2.4)`, 28 mm, `TRACK_TO CAM_target_center` | `(23.8, 9.0, 2.4)`, rot `(79.992°, 0°, 90°)` → `(17.0, 9.0, 1.2)`, **24 mm**, no constraint | **PASS** |
| C-CAM-02 | `CAM_window_dining` | `(20.0, −1.5, 2.2)`, 28 mm, `TRACK_TO` | `(19.6, 5.0, 2.2)`, rot `(61.557°, 0°, 180°)` → `(19.6, 2.6, 0.9)`, **20 mm**, no constraint | **PASS** |
| C-CAM-03 | `CAM_top_down` | ORTHO `ortho_scale 28.0`, `(12.5, 9.0, 35.0)`, rot `(0,0,0)` | ORTHO **`ortho_scale 36.0`**, loc/rot unchanged; coverage `36.0 × 20.25 m` (all 8 bbox corners in frame) | **PASS** |
| C-CAM-04 | `CAM_perspective` | `(-10.0, -12.0, 16.0)`, 35 mm, `TRACK_TO` | `(-10.0, -12.0, **26.0**)`, rot `(51.593°, 0°, −46.975°)`, 35 mm, `TRACK_TO` preserved | **PASS** |
| C-CAM-04 | `CAM_iso_overview` | `(-8.0, -8.0, 18.0)`, 35 mm, `TRACK_TO` | `(-8.0, -8.0, **26.0**)`, rot `(47.504°, 0°, −50.332°)`, 35 mm, `TRACK_TO` preserved | **PASS** |
| C-CAM-05 | `CAM_entrance` | `(8.0, −6.0, 2.2)`, 28 mm, `TRACK_TO` | `(8.0, **1.0**, 2.2)`, rot `(81.870°, 0°, 0°)` → `(8.0, 8.0, 1.2)`, **24 mm**, no constraint (interior hall option) | **PASS** |
| C-CAM-06 | `CAM_front_south`, `CAM_side_east` | `(12.5, −20.0, 3.0)` ORTHO 30; `(45.0, 9.0, 3.0)` ORTHO 22 | **Unchanged** (0 changed fields; 0.0% pixel diff) | **PASS** (preservation) |
| — | `CAM_main_dining` | `(8.5, 2.5, 2.4)`, 28 mm, `TRACK_TO` | **Unchanged** — `C-P1-2` was proposed in the Stage 2B plan but **not** in approved C-CAM-01..08; requires separate authorization | **PARTIAL** (see VQ-02) |
| C-CAM-07 | `_frame` placeholders | 20 solid box objects | **Unchanged** — all 20 identical; not hollowed, moved, resized, or deleted | **PASS** (preservation) |
| C-CAM-08 | Approved geometry / furniture | 167 objects / 154 meshes / 12 tables / 48 chairs | **Unchanged** — 0 non-camera differences in fresh two-blend snapshot; `stage2c_evidence/` 3 JSONs byte-identical to `corrected_evidence/` counterparts | **PASS** (preservation) |

Script diff (pre-Stage-2C backup vs current `blender/scripts/stage2_blockout.py`): changes only at lines **614, 624–626, 635, 644–648, 650–651**, entirely inside `add_cameras()`; all other functions (including `build_opening_markers()`) byte-identical.

### 2.6 Original evidence and backups — SHA-256 verification (fresh hashes)

| Artifact | Freshly computed SHA-256 | Recorded expectation | Status |
|---|---|---|---|
| `blender/restaurant_stage2_blockout.blend` | `5285ecfdf37f51ba32d8d3249d64eff462fc52d5c022d486f397e834c6cb8061` | `5285ECFD…` (Stage 2C report/audit) | **PASS** |
| `blender/scripts/stage2_blockout.py` | `eabf0787215f2c4ffb2978e0892d3332e47572fb6144c09139025ea71e54abcf` | `EABF0787…` | **PASS** |
| `blender/backups/restaurant_stage2_blockout.pre-correction.blend` | `3ca98e14d236081ea85a0ff117edb31587b885a82cfed00bbbb33b357b7002d2` | `3CA98E14…` (backup manifest) | **PASS** |
| `blender/scripts/backups/stage2_blockout.pre-correction.py` | `ff858c254e2b79865e1b42b600610c7bca5a78850344ca078825b77598485925` | `FF858C25…` | **PASS** |
| `blender/backups/restaurant_stage2_blockout.pre-stage2c.20261223_192924.blend` | `f609938718c82e8408c496b1d5939ac987599eea030823723a47eac7154f69e8` | `F6099387…` (Stage 2C baseline) | **PASS** |
| `blender/scripts/backups/stage2_blockout.pre-stage2c.20261223_192924.py` | `956b5f23d93cee4d4dacb11516412baeaa1ed8cffa3d9a8103fc3f28b75fca17` | `956B5F23…` | **PASS** |
| `docs/stage-2/restaurant-tables.blockout.json` | `a5c017723d702c831ffc67c9c17bed1d5d31dbde30f3a687b674912c0bd660d0` | `A5C01772…` (approved baseline) | **PASS** |
| `docs/stage-2/correction-backup-verification.json` | `d58afa129828d9b2aa4037e9e03b565b1cc23bfbc594b1d5337571770d3b7b0e` | `D58AFA12…` | **PASS** |
| `docs/stage-2/corrected_evidence/blender-verification.json` | `7fd6f2a6fc5f4d7bd54ad952b817ba5f88150a9ee8f88fe45e3b1696d27142ae` | `7FD6F2A6…` | **PASS** |
| `docs/stage-2/corrected_evidence/mesh-quality.json` | `363fd12a26bad8148eb8ff9e7c1f340eaa87cb0cdf8562f487b6e65b157acad3` | `363FD12A…` | **PASS** |
| `docs/stage-2/corrected_evidence/clearance-analysis.json` | `6e0bcced3b3619c30eda46f662385caac89fd725cffd9f10132a1abe428781bb` | `6E0BCCED…` | **PASS** |
| `docs/stage-2/corrected_evidence/restaurant-tables.blockout.json` | `12c5d632a76bf8a02564453a464eb9bb9e2d0cdc963f12212d6692c354a41504` | `12C5D632…` | **PASS** |
| `docs/stage-2/corrected_evidence/blockout-summary.json` | `19be90da3ce8f5cd391c54012f4e3d15fca84e286c47f7b23fa62f31583d0221` | `19BE90DA…` | **PASS** |
| `docs/stage-2/renders/` (9 PNGs) | all 9 present; `CAM_top_down` `9113de21…`, `CAM_window_dining` `9b2af82a…` | unchanged originals (`STAGE_2_COMPLETE_VISUAL_REVIEW.md`) | **PASS** |
| `docs/stage-2/renders_corrected/` (9 PNGs) | all 9 full hashes match prefixes in `STAGE_2_COMPLETE_VISUAL_REVIEW.md` §3 | unchanged | **PASS** |
| `docs/stage-2/stage2c_evidence/` (3 JSONs) | byte-identical to `corrected_evidence/` counterparts | consistent with zero geometry change | **PASS** |
| `docs/stage-2/renders_stage2c/` (9 PNGs) | all 9 full hashes match `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` §4 and `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.5 | exact match | **PASS** |

### 2.7 Workspace, Git state, and housekeeping observations

- `git status --short` reports `?? blender/` and `?? docs/`; the directory **is** a Git repository on branch `master` with **zero commits** (`git log -1` → `fatal: your current branch 'master' does not have any commits yet`). Prior reports described it as "not a Git repository"; that wording is imprecise, but **no commits or pushes have been made** and Git history is unchanged. **PASS** (no Git state modification).
- Retained housekeeping artifacts (not deleted, not modified): `blender/restaurant_stage2_blockout.blend1` (= pre-Stage-2C baseline `F6099387…`), `blender/scripts/__pycache__/stage2_blockout.cpython-311.pyc`, and 10 auxiliary helper scripts in `blender/scripts/` (`_list_cams.py`, `_patch.py`…`_patch6.py`, `_render_missing.py`, `_verify.py`, `_verify2.py`) created during earlier implementation/verification work. These are outside the formal deliverable list and should be reviewed for cleanup only after sign-off. **NOTE**.
- Pre-existing documentation typo: `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` prose says "19 frame objects" while its list and the actual scene contain **20**. No geometry impact. **NOTE**.

---

## 3) Programmatically inspected render results — all nine Stage 2C PNGs

### 3.1 Method

Fresh Python/PIL/numpy inspection of every PNG in `docs/stage-2/renders_stage2c/`: PNG validity, exact resolution, byte size, SHA-256, luminance mean/std (`0.2126R + 0.7152G + 0.0722B`), mean horizontal/vertical gradient magnitude (edge density), dominant 32-level grey bin share, per-channel max difference and `% pixels >10` vs matching `docs/stage-2/renders_corrected/` PNG, plus region-of-interest checks on `CAM_top_down.png`. Camera projection and first-occluder line-of-sight evidence are cited from `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` §4 and `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.5 (independently computed in those audits).

### 3.2 Per-render results

| # | File (`renders_stage2c/`) | Bytes / SHA-256 prefix | Luminance mean / std | Dominant grey bin | Edge density (x/y) | Pixels >10 vs `renders_corrected` | Programmatic status | Key programmatic evidence |
|---:|---|---:|---:|---|---:|---:|---|---|
| 1 | `CAM_top_down.png` | 1,824,036 / `45fc89f7` | 82.56 / 40.02 | `[32,64)` 59.37% | 1.049 / 1.096 | **62.605%** (max 160) | **PASS** | All 8 building bbox corners in frame (`u [0.1528, 0.8472]`, `v [0.0556, 0.9444]`); 12/12 tables, 48/48 chairs, 6/6 D-INT-04 objects unoccluded; 0.20 m wall band ≈10.67 px vertically; N/S wall-band ROIs change 99.9%/90.3% of pixels >10 vs prior render |
| 2 | `CAM_front_south.png` | 1,317,813 / `2fb54cc3` | 74.26 / 33.29 | `[32,64)` 81.06% | 0.514 / 0.624 | **0.000%** (max 0) | **PARTIAL** | Unchanged correct south elevation (`u [0.0833, 0.9167]`, `v [0.3222, 0.5356]`); center ray hits `wall_ext_south` at 20.0 m (expected); solid `_frame` boxes fill openings; depth not visible perpendicular |
| 3 | `CAM_side_east.png` | 1,395,400 / `445da5f7` | 78.67 / 35.22 | `[32,64)` 74.73% | 0.520 / 0.604 | **0.000%** (max 0) | **PARTIAL** | Unchanged correct east elevation (`u [0.0909, 0.9091]`, `v [0.2576, 0.5485]`); center ray hits `wall_ext_east` at 20.0 m; same placeholder/depth limitations |
| 4 | `CAM_perspective.png` | 1,783,526 / `c8e6a925` | 76.82 / 36.45 | `[32,64)` 69.48% | 1.101 / 1.069 | **32.608%** (max 154) | **PARTIAL** | 12/12 tables in frame (9 clear/self, 3 hard blocked by `int_z5_west`, `int_z5_rec_left`, `int_x15_south`); 35/48 chairs clear/self; 5/6 screens clear; south footprint corners cropped (`v −0.1564`) |
| 5 | `CAM_iso_overview.png` | 1,892,643 / `7d8f9205` | 79.70 / 38.13 | `[32,64)` 63.58% | 1.208 / 1.174 | **38.105%** (max 154) | **PARTIAL** | 12/12 tables clear/self (0 hard); 35/48 chairs clear/self (8 hard, 5 furniture); 5/6 screens clear, 1 hard; south footprint corners cropped (`v −0.2724`) |
| 6 | `CAM_entrance.png` | 1,957,806 / `94d8a315` | 112.41 / 50.92 | `[32,64)` 34.38% | 0.735 / 0.700 | **86.613%** (max 142) | **PARTIAL** | Interior hall option: `T04/T05/T07/T08` in frame with 0 hard blockers; 7/12 tables in frame with 2 hard blocked by `int_z5_rec_left`; 8/48 chairs hard blocked; center ray hits `int_z13_mid` at 12.061 m; `D-ENT-01` behind camera |
| 7 | `CAM_main_dining.png` | 2,259,817 / `d7f6973b` | 79.11 / 42.65 | `[32,64)` 63.43% | 0.899 / 0.816 | **0.000%** (max 0) | **PARTIAL** | Unchanged (outside approved C-CAM scope); center ray hits `int_z5_mid` at 2.881 m; 3/12 tables in frame (1 self `T05`, 1 furniture `T08`, 1 hard by `int_x11_front`); 6/6 screens hard blocked |
| 8 | `CAM_private_dining.png` | 2,020,652 / `d4e03cb0` | 132.37 / 43.49 | `[160,192)` 41.89% | 0.877 / 0.722 | **77.754%** (max 154) | **PASS** (intended targets) / **PARTIAL** (whole scene) | 8/8 intended objects in frame (`T11`, `T12`, 4 posts, 2 panels), 0 hard blockers; center ray hits `floor_slab` at 13.810 m through clear central bay; 8 main-dining tables hard blocked by approved screen panels |
| 9 | `CAM_window_dining.png` | 2,004,369 / `363ff60f` | **55.06 / 17.24** | `[32,64)` **77.97%** | 0.494 / 0.508 | **99.997%** (max 131) | **PASS** (framing/LOS) / **PARTIAL** (contrast) | `T09`, `T10`, `W-01_frame`, `W-02_frame` 4/4 in frame, 0 hard blockers; center ray hits `floor_slab` at 4.619 m; **low luminance contrast** (std 17.24 vs 33.29–50.92 elsewhere; ~78% of pixels in one grey bin) |

**Direct visual observation: NOT TESTED for all 9 renders.**

### 3.3 Programmatic correction signals

- **C1 wall thickness signal in `CAM_top_down.png`:** north and south wall-band ROIs (projected from Y 17.8..18.0 and 0.0..0.2 at `ortho_scale 36`) changed **90.3% / 99.9%** of pixels >10 vs `renders_corrected/`, with mean luminance ~144.5 / 142.8 vs ~56 / ~71 previously — quantitatively consistent with the newly included 0.20 m wall bands (≈10.7 px tall) entering the frame.
- **C2 central pass-through signal:** at screen X≈17, the D-INT-04 central-bay ROI (Y 8.5..9.5) and the two retained panel ROIs (Y 7.52..8.48, 9.52..10.48) all show substantial pixel change vs `renders_corrected/` because the whole footprint was re-framed by `ortho_scale 28→36`; therefore this render no longer isolates panel `_2` removal by a localized diff as the prior `ortho_scale 28` render did. **The 0.92 m clear central bay is verified geometrically (§2.3) and via `CAM_private_dining` LOS**, not by a differential pixel claim in this render.
- **C-CAM-02 substantive change:** `CAM_window_dining.png` changed **99.997%** of pixels vs `renders_corrected/` (which was pixel-equivalent to the original bluish frame close-up), confirming the camera relocation eliminated the `W-02_frame` blockage; however low contrast remains (§5 VQ-01).
- **Unchanged views:** `CAM_front_south.png`, `CAM_side_east.png`, `CAM_main_dining.png` are pixel-identical (0.000% diff) to `renders_corrected/`, consistent with C-CAM-06 and the exclusion of `C-P1-2`.

---

## 4) Human visual inspection — **NOT TESTED**

**No human visual sign-off has been performed.** This model cannot ingest images; the local read of `docs/stage-2/renders_stage2c/CAM_top_down.png` returned `this model does not support image input`. Prior reports also recorded human visual inspection as `NOT TESTED`. No aesthetic, lighting-quality, material-appearance, or by-eye occlusion judgment is made anywhere in this document.

**Required human checklist (all 9 PNGs in `docs/stage-2/renders_stage2c/`):**

| Priority | Render | What the human reviewer should judge |
|---:|---|---|
| 1 | `CAM_top_down.png` | Full 25×18 m footprint inside frame; visible 0.20 m north/south wall bands; 12 tables/48 chairs legible; D-INT-04 two panels + clear central bay |
| 2 | `CAM_private_dining.png` | Private dining `T11`/`T12`, 4 posts + 2 panels, and clear central pass-through; whether 8 blocked main-dining tables behind panels are acceptable |
| 3 | `CAM_window_dining.png` | Whether low contrast (mean 55.06, std 17.24, ~78% in `[32,64)`) is acceptable for blockout evidence; `T09`/`T10` and `W-01`/`W-02` legibility |
| 4 | `CAM_entrance.png` | Interior hall framing of `T04/T05/T07/T08`; acceptability of `D-ENT-01` being behind the camera |
| 5 | `CAM_perspective.png`, `CAM_iso_overview.png` | Overall readability; south footprint corner crops; residual interior-partition occlusion |
| 6 | `CAM_front_south.png`, `CAM_side_east.png` | Elevation height/width/opening placement; acceptability of solid `_frame` placeholders reading as filled panels |
| 7 | `CAM_main_dining.png` | Confirm whether pre-existing `int_z5_mid` obstruction is acceptable or needs separate authorization of `C-P1-2` |

Record human PASS / FAIL / PARTIAL per view **separately** from the programmatic statuses in §3 before any approval decision.

---

## 5) Remaining visual-quality issues and unresolved requirements

None of the items below were modified in this review; all are **recommendations / decisions for the human reviewer**.

### 5.1 Visual-quality and evidence issues

| ID | Issue | Status | Evidence source | Impact / recommendation |
|---|---|---|---|---|
| **VQ-01** | `CAM_window_dining.png` low contrast / dim interior | **PARTIAL** | Fresh pixel stats: mean 55.06, std 17.24, 77.97% in `[32,64)`; `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` §5.7 | Framing/LOS PASS (4/4 targets, 0 hard blockers), but visual legibility requires human judgment; a separately approved lighting/exposure or camera tweak may be needed. |
| **VQ-02** | `CAM_main_dining.png` unchanged; `C-P1-2` not implemented | **PARTIAL** | Fresh camera diff (0 changed fields); 0.0% pixel diff; center ray hits `int_z5_mid` at 2.881 m; 6/6 screens hard blocked | `C-P1-2` was proposed in Stage 2B but **not** in approved C-CAM-01..08. Requires separate explicit authorization to relocate `CAM_main_dining`. |
| **VQ-03** | 20 solid `_frame` placeholder boxes fill door/window openings | **PARTIAL** | Fresh `_frame` count/bboxes; full-scene first hits `D-ENT-01_frame`, `D-EXT-02_frame`, `W-02_frame`, etc.; `STAGE_2B_CAMERA_CORRECTION_PLAN.md` §1 | Wall cutouts are real (§2.2), but elevations and exterior→interior views show filled panels. Hollowing frames (`C-P2-2`) is a **geometry change** requiring separate approval; not camera-only. |
| **VQ-04** | Overview south-footprint corner crops + residual partition occlusion | **PARTIAL** | Prior projection evidence: `CAM_perspective` `v −0.1564`, 3 hard-blocked tables; `CAM_iso_overview` `v −0.2724`, 8 hard-blocked chairs + 1 screen; `CAM_entrance` 2 tables + 8 chairs hard blocked | C-CAM-04 authorized Z elevation only; lens/position changes were out of scope. `CAM_top_down` remains authoritative for 12/12 tables and 48/48 chairs. |
| **VQ-05** | `CAM_entrance` trade-off | **PARTIAL** | `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.5, §5.5 | Interior hall view clears `W-08_frame`/`D-ENT-01_frame` but `D-ENT-01` is behind the camera and `int_z13_mid` is the center-ray hit at 12.061 m. A level straight-through entrance sightline would require geometry changes. |
| **VQ-06** | No perspective/supplementary render depicts all 12 tables + 48 chairs | **PARTIAL** | `STAGE_2_COMPLETE_VISUAL_REVIEW.md` §5.4; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.5 | Only `CAM_top_down.png` provides complete 12/12 + 48/48 unoccluded visual coverage. |
| **VQ-07** | 0.20 m wall thickness not directly measurable in elevation renders | **PARTIAL** | `STAGE_2_COMPLETE_VISUAL_REVIEW.md` §6; fresh `CAM_top_down` wall-band ROI diffs | Front/side orthographic elevations view exterior faces only; top-down wall band ≈10.7 px is the only render-based signal, with 0.20 m thickness technically proven by Blender geometry (§2.1). A cutaway/corner camera (`C-P2-1`) would be optional and separately approved. |
| **VQ-08** | Corrected/stage2c table metadata uses short zone labels | **PARTIAL** | `docs/stage-2/corrected_evidence/restaurant-tables.blockout.json` and `stage2c_evidence/…` (`main`, `window`, `private`) vs approved `docs/stage-2/restaurant-tables.blockout.json` (`MainDining`, `WindowDining`, `PrivateDining`) | Metadata-only vocabulary difference; all IDs, positions, rotations, dimensions, capacities identical. Downstream consumers should use the original approved vocabulary unless a decision changes it. |
| **VQ-09** | Tight chair clearances and 6 wire-marker overlaps (documented, unchanged) | **PARTIAL** | `docs/stage-2/corrected_evidence/clearance-analysis.json`; `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` §5 | T06/T07/T08 north 1.165 m, T12 north 1.115 m, T11–T12 1.150 m; marker overlaps `T01/T03`, `T02/T06`, `T03/T04`, `T04/T05`, `T06/T07`, `T07/T08`. Visual-only markers (`hide_render = True`); not circulation proof and not code compliance. No tables moved per R1. |
| **VQ-10** | Documentation / housekeeping discrepancies | **NOTE** | §2.7 | "19 frame objects" typo in `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` (actual 20); Git repo wording; `.blend1`, `__pycache__`, auxiliary `_patch*.py`/`_verify*.py` helper scripts retained. No geometry impact; cleanup decision deferred until after sign-off. |

### 5.2 Deferred requirements (not part of Stage 2 acceptance)

| ID | Deferred item | Status | Evidence source | Explanation |
|---|---|---|---|---|
| **D-01** | **R2** — Door leaves and swing-clearance markers | **NOT TESTED** | `STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` §4.5, V-22; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §5.8 | Explicitly deferred by human decision; no leaves or swing arcs modeled. Swing conflicts and swept clearance remain unverified. |
| **D-02** | **R3** — Restroom accessibility, turning radii, fixture compliance; two-compartment planning detail | **NOT TESTED** | `STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` §4.5, V-23; `docs/stage-1/stage-1-floor-plan-validation.md` §restrooms | Explicitly deferred by human decision; no accessibility markers or claims added. |
| **D-03** | Hollow `_frame` opening placeholders (`C-P2-2`) | **NOT TESTED** | `STAGE_2B_CAMERA_CORRECTION_PLAN.md` §3 P2-2; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §5.4 | Requires separate explicit geometry approval; not executed in Stage 2C. |
| **D-04** | `CAM_main_dining` relocation (`C-P1-2`) and optional overview lens/corner-detail camera (`C-P2-1`) | **NOT TESTED** | `STAGE_2B_CAMERA_CORRECTION_PLAN.md` §3; `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` §5.2 | Not in approved C-CAM-01..08 set; requires separate authorization. |
| **D-05** | Stage 3+ scope: final materials/textures, detailed furniture, final lighting/decor, GLB/GLTF export, booking app/DB/backend/UI integration | **NOT TESTED** | `docs/stage-2/stage-2-blockout-report.md` §6 S2-20, S2-21; all Stage 2 reports | Out of Stage 2 scope by design; **Stage 3 NOT AUTHORIZED**. |

---

## 6) Building-code and accessibility compliance — **NOT TESTED**

**Compliance must not be assumed from blockout geometry.** No accessibility, fire, structural, egress, or building-code compliance is claimed or verified in Stage 2, and this review does not change that. The following remain explicitly untested and require qualified professional review in a later authorized stage:

- **Fire / life safety:** occupant load, travel distances, number and width of exits, panic hardware, exit signage, emergency lighting, fire-rated assemblies, D-EXT-02 rear exit and D-ENT-01 main entrance compliance, and D-INT-04 screen behavior relative to egress (`docs/stage-1/stage-1-floor-plan-validation.md` §egress notes).
- **Accessibility:** accessible entrance/threshold, door clear widths and hardware, restroom turning clearances and grab-bar layout, transfer spaces, WC-1/WC-2 fixture heights, and the **0.92 m** D-INT-04 central bay (a planning dimension only, **not** an accessible clear-width determination).
- **Door swings and circulation:** R2 swing arcs, swept paths, and clearances from chairs to doors/partitions (planning gaps in `clearance-analysis.json` are not a human-movement simulation or code check).
- **Structure / envelope / MEP:** wall structural adequacy, slab and ceiling construction, acoustic/fire ratings, HVAC, plumbing, electrical, and exterior discharge paths.
- **Thresholds and landings:** D-ENT-01, D-EXT-02, D-EXT-03 levels and exterior approach/delivery paths.

---

## 7) Acceptance status and required human decisions

| Gate / item | Status |
|---|---|
| Approved 25 × 18 m footprint, 0.20 m × 3.6 m exterior walls | **PASS** (independently verified geometry) |
| All approved door openings + D-INT-06 pass | **PASS** (wall cutouts/dimensions); **PARTIAL** (solid `_frame` visual representation) |
| D-INT-04 3.0 m opening + central pass-through (0.92 m planning bay) | **PASS** (no compliance claim) |
| 12 tables / 48 seats, approved positions & keep-transform parenting | **PASS** |
| Six approved Stage 2C camera changes, full geometry preservation, mesh integrity | **PASS** |
| Original evidence, backups, and nine Stage 2C render hashes | **PASS** |
| Nine Stage 2C renders — programmatic validity and visibility | **PARTIAL** (documented crops, occlusions, unchanged views, `CAM_window_dining` contrast; no FAIL on approved changes) |
| Direct human visual inspection of all nine renders | **NOT TESTED** |
| Deferred items (R2, R3, hollow frames, `C-P1-2`, Stage 3) | **NOT TESTED / DEFERRED** |
| Building-code / accessibility / fire / egress / structural compliance | **NOT TESTED** (must not be assumed) |
| **Stage 2 final approval** | **PENDING HUMAN APPROVAL — NOT GRANTED** |
| **Stage 3 authorization** | **NOT AUTHORIZED — NOT STARTED** |

**Decisions required from the human reviewer (no action taken by this review):**
1. Visually inspect all nine PNGs in `docs/stage-2/renders_stage2c/` and record human PASS/FAIL/PARTIAL per view (§4).
2. Decide whether the current evidence set is acceptable as-is (with `CAM_top_down` authoritative for full footprint/furniture and `CAM_private_dining` for the central pass-through), or authorize a separate narrowly scoped follow-up for VQ-01 (`CAM_window_dining` contrast), VQ-02 (`C-P1-2`), VQ-04 (overview framing), VQ-03 (hollow `_frame` geometry), or VQ-07 (cutaway/corner view).
3. Decide whether the metadata zone-label vocabulary difference (VQ-08) and housekeeping artifacts (VQ-10) require action.
4. Keep R2/R3 and all code/accessibility questions outside Stage 2 sign-off and assign them to their own authorized review with qualified professionals.
5. Issue or withhold **explicit Stage 2 approval** and, separately, **Stage 3 authorization**.

**Stopped after producing this report. No files other than this document were created inside the project. Waiting for human review.**
