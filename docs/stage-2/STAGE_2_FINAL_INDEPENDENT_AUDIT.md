# Stage 2 — Final Independent Post-Correction Audit (READ-ONLY)

**Project:** `E:\cafe 3d booking application`  
**Audit date:** 2026-12-23  
**Audit type:** Fresh, independent, read-only verification of the corrected Stage 2 Blender project  
**Status:** Corrections independently verified with **no FAIL on approved correction items**; visual inspection **NOT TESTED**; Stage 2 remains **AWAITING EXPLICIT HUMAN APPROVAL**; Stage 3 remains **NOT AUTHORIZED**.  
**Compliance:** No accessibility, fire, structural, egress, or building-code compliance is claimed or verified.

---

## 1) Restrictions honored

- No project files modified, saved, regenerated, or deleted; only this audit report was created.
- Blender `.blend` opened read-only in headless Blender 4.5.10 LTS; no save operations.
- No renders regenerated, no scripts modified, no booking application/database/backend/deployment touched, no Git commits.
- No Stage 2 approval granted on behalf of the human reviewer; Stage 3 not started.

---

## 2) Evidence inspected

| Evidence | Path | SHA-256 / status |
|---|---|---|
| Corrected Blender project | `blender/restaurant_stage2_blockout.blend` | `F609938718C82E8408C496B1D5939AC987599EEA030823723A47EAC7154F69E8` — opened read-only |
| Corrected generation script | `blender/scripts/stage2_blockout.py` | `956B5F23D93CEE4D4DACB11516412BAEAA1ED8CFFA3D9A8103FC3F28B75FCA17` — diffed against backup |
| Implementation report | `docs/stage-2/STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` | `F3C0A26ED6E63B1AA15A8FFFA89704D999EB7A6779D305499F2D4D1DAC15F401` |
| Corrected verification JSON | `docs/stage-2/corrected_evidence/blender-verification.json` | `7FD6F2A6FC5F4D7BD54AD952B817BA5F88150A9EE8F88FE45E3B1696D27142AE` |
| Mesh quality JSON | `docs/stage-2/corrected_evidence/mesh-quality.json` | `363FD12A26BAD8148EB8FF9E7C1F340EAA87CB0CDF8562F487B6E65B157ACAD3` |
| Clearance analysis JSON | `docs/stage-2/corrected_evidence/clearance-analysis.json` | `6E0BCCED3B3619C30EDA46F662385CAAC89FD725CFFD9F10132A1ABE428781BB` |
| Regenerated table metadata / summary | `docs/stage-2/corrected_evidence/restaurant-tables.blockout.json`, `blockout-summary.json` | `12C5D632...`, `19BE90DA...` |
| Original approved table metadata | `docs/stage-2/restaurant-tables.blockout.json` | `A5C017723D702C831FFC67C9C17BED1D5D31DBDE30F3A687B674912C0BD660D0` — reference baseline |
| Backup verification manifest | `docs/stage-2/correction-backup-verification.json` | `D58AFA129828D9B2AA4037E9E03B565B1CC23BFBC594B1D5337571770D3B7B0E` |
| Backups | `blender/backups/restaurant_stage2_blockout.pre-correction.blend`, `blender/scripts/backups/stage2_blockout.pre-correction.py` | `3CA98E14...`, `FF858C25...` — match manifest |
| Corrected renders | `docs/stage-2/renders_corrected/*.png` (9 files) | All present, 1920×1080; programmatic checks only |
| Original renders / original evidence | `docs/stage-2/renders/*.png`, `blender-verification.json`, `blockout-summary.json`, `stage-2-blockout-report.md`, `STAGE_2_INDEPENDENT_AUDIT.md`, `STAGE_2_CORRECTION_PLAN.md` | Present and unchanged |

---

## 3) Independent verification methodology

Checks were computed directly from the corrected `.blend`, **not taken on trust** from the implementation report or corrected verification JSON:

1. **Headless Blender read-only extraction** (separate temp script): scene units, object/mesh counts, world bounding boxes (`matrix_world @ vertex`), dimensions, rotations, parenting, collection membership.
2. **Wall-only BVH raycasting** (`BVHTree.FromObject` per wall object, transformed into local space) to independently confirm real structural openings in wall meshes, plus control rays through solid walls; separate full-scene `scene.ray_cast` to identify frame/panel blockers.
3. **Furniture verification against original approved metadata** (`docs/stage-2/restaurant-tables.blockout.json`): table world centers/rotations/dimensions/seat counts; recomputed expected chair world centers from the original seat-capacity rules; base and clearance-marker world positions; world-space overlap matrix (chair/chair, chair/wall, chair/table, marker/marker).
4. **Mesh integrity audit** via `bmesh`: non-manifold edges, loose vertices, loose edges, degenerate faces (<1e-8 m²), remaining modifiers, unapplied transforms.
5. **Script diff** between backup and corrected `stage2_blockout.py` to verify change scope.
6. **Programmatic PNG inspection** (signature, dimensions, SHA-256 vs original, pixel mean/stddev, mean absolute pixel difference vs original) and **camera center-ray obstruction analysis**.
7. **Visual inspection:** **NOT TESTED** — this audit session has no image-input capability; all nine PNGs are referenced for human visual review.

---

## 4) Independent geometry verification

### 4.1 Envelope & exterior walls (world bboxes, metres)

| Object | Verified dim | Verified world bbox | Expected | Result |
|---|---:|---|---|---|
| `floor_slab` | 25.0×18.0×0.2 | X 0..25, Y 0..18, Z −0.2..0 | 25×18 m footprint | **PASS** |
| `wall_ext_south` | 25.0×**0.2**×3.6 | X 0..25, Y 0.0..0.2, Z 0..3.6 | 0.20 m thick, height 3.6 | **PASS** |
| `wall_ext_north` | 25.0×**0.2**×3.6 | X 0..25, Y 17.8..18.0, Z 0..3.6 | 0.20 m thick, height 3.6 | **PASS** |
| `wall_ext_west` | **0.2**×17.6×3.6 | X 0.0..0.2, Y 0.2..17.8, Z 0..3.6 | 0.20 m thick, height 3.6 | **PASS** |
| `wall_ext_east` | **0.2**×17.6×3.6 | X 24.8..25.0, Y 0.2..17.8, Z 0..3.6 | 0.20 m thick, height 3.6 | **PASS** |

Units: METRIC / METERS, `scale_length = 1.0`. Ceiling blockout `ceiling_slab_blockout` present and hidden (viewport + render).

### 4.2 Interior openings — segment gaps + wall-only BVH raycast

Wall-only BVH raycasts at opening centers (z = 1.5 m) returned **no wall hit** for every opening below, while control rays through solid walls (`CONTROL_solid_south_wall` → `wall_ext_south`, `CONTROL_solid_north_wall` → `wall_ext_north`, `CONTROL_solid_z5_wall` → `int_x5_front`/`int_z5_rec_left`) hit as expected — validating the raycast method.

| Opening | Approved width (m) | Wall segment gap (m) | Wall-only raycast at center | Full-scene first hit | Result |
|---|---:|---:|---|---|---|
| D-ENT-01 (south main) | 2.0 | frame 2.0×0.24 | no wall hit | `D-ENT-01_frame` (symbolic solid box) | **PASS** (wall cutout) |
| D-EXT-02 (east rear exit) | 1.0 | frame 1.0 | no wall hit | `D-EXT-02_frame` | **PASS** |
| D-EXT-03 (north delivery) | 1.0 | frame 1.0 | no wall hit | `D-EXT-03_frame` | **PASS** |
| D-INT-01 | 3.0 | **3.0** | no wall hit | none | **PASS** |
| D-INT-03 | 2.4 | **2.4** | no wall hit | none | **PASS** |
| D-INT-04 | 3.0 | **3.0** | no wall hit | none at central bay | **PASS** |
| D-INT-05 | 1.0 | **1.0** | no wall hit | `D-INT-05_frame` | **PASS** |
| D-INT-06 (food pass) | 2.0×1.2 above sill 1.05 | cutout in `int_z13_pass_segment` | no wall hit at z=1.5; **hit `int_z13_pass_segment` at z=0.5** (below sill) | `D-INT-06_frame` | **PASS** |
| D-INT-07 / 08 / 09 | 0.9 each | **0.9 / 0.9 / 0.9** | no wall hit | respective `_frame` | **PASS** |
| D-INT-10 / 11 / 12 / 13 | 0.9 each | gaps in Z5/Z3.9 segments | no wall hit | `D-INT-12_frame` / `D-INT-13_frame` | **PASS** |

All 19 frame objects (`D-ENT-01_frame`, `D-EXT-02/03_frame`, `D-INT-05/06/07/08/09/10/11/12/13_frame`, `W-01..W-08_frame`) are present at original coordinates/dimensions. Symbolic frame boxes are solid placeholders that fill their opening volumes in full-scene raycasts — a pre-existing blockout convention, **not** a wall-cutout failure (documented as a limitation below).

### 4.3 D-INT-04 screen (Option A) and Zone J

| Element | Independently verified evidence | Result |
|---|---|---|
| Structural opening | `int_x17_dining_south` max Y = 7.5 → `int_x17_dining_north` min Y = 10.5 = **3.0 m** | **PASS** |
| Posts | 4: `D-INT-04_post_7.5`, `_8.5`, `_9.5`, `_10.5`, each 0.08×0.08×2.3 at X=17.0 | **PASS** |
| Panels | 2: `D-INT-04_screen_panel_1` (Y 7.52..8.48), `_3` (Y 9.52..10.48), each 0.04×0.96×2.2; `_2` absent | **PASS** |
| Central pass-through | Panel-free between 8.5 and 9.5 posts; face-to-face clear width = **0.92 m**; full-scene raycasts at Y=8.6, 9.0, 9.4 returned **None**; panels hit at Y=8.0 and 10.0 | **PASS** |
| Zone J BOH corridor (X 17..25, Y 13..18) | Bounded by `int_x17_boh_south/north`, `wall_ext_east/north`; served by `D-INT-09_frame` (0.9 m gap) and `D-EXT-02_frame` (1.0 m cutout); no dining furniture intrudes into the zone (only walls, floor, and the two door frame markers overlap the zone bbox) | **PASS** |

No accessibility or fire-egress compliance is claimed for the 0.92 m planning passage.

---

## 5) Furniture & parenting verification

All values computed in **world space** from `matrix_world`:

| Check | Expected | Independently measured | Result |
|---|---|---|---|
| Table objects | 12 (`table_T01`–`table_T12`) | 12 | **PASS** |
| Chair objects | 48 separate | 48 | **PASS** |
| Table bases / clearance markers | 12 / 12 | 12 / 12 | **PASS** |
| Table world positions vs original approved metadata | exact match | 12/12 exact (e.g., T01 [2.0, 7.2, 0.725] ↔ spec (2.0, 0, 7.2); T11 [20.6, 7.6, 0.725] ↔ spec (20.6, 0, 7.6)) | **PASS** |
| Table rotations | (0,0,0) | 12/12 (0,0,0) | **PASS** |
| Table dimensions (width×depth×height incl. base) | per original JSON | 12/12 exact (top 0.05 m at z=0.725, base to z=0.70; assembly height 0.75 m) | **PASS** |
| Seat distribution | 2,2,4,4,4,4,4,4,4,4,6,6 = 48 | 12/12 match | **PASS** |
| Chair world centers | script-derived approved layout offsets | 48/48 match within 0.001 m of expected world centers | **PASS** |
| Base world centers | equal table center X/Y | 12/12 equal | **PASS** |
| Clearance marker world centers & dimensions | table center; table + 1.8 m both axes | 12/12 equal (wire, `hide_render=True`) | **PASS** |
| Parenting / world transforms | children parented without world displacement | All bases/chairs/markers parented to their table top with non-identity `matrix_parent_inverse` (correct keep-transform parenting); no doubled offsets | **PASS** |
| New offsets or overlaps from parenting fix | none | Chair–chair overlaps: **0**; chair–wall overlaps: **0**; chair–table overlaps: **0** | **PASS** |

**Documented tight clearances (world-space, unchanged per R1):** T06/T07/T08 north chairs to Z=13 partition south face (Y=12.94) = **1.165 m** each; T12 north = **1.115 m**; T11–T12 chair-back gap = **1.150 m**. Main dining chair-to-chair aisles: 1.550 m (T03–T04), 1.550 m (T04–T05), 1.650 m (row1–row2).

**Clearance marker overlaps:** 6 visual wire-marker pairs (`T01/T03`, `T02/T06`, `T03/T04`, `T04/T05`, `T06/T07`, `T07/T08`) — visual aids only, not circulation proof. Matches `clearance-analysis.json`.

---

## 6) Mesh quality

Independent `bmesh` audit of all **154 mesh objects** in the corrected `.blend`:

| Check | Result | Previously affected objects (now clean) |
|---|---|---|
| Non-manifold edges | **0 across all 154 meshes** | `wall_ext_south` (was 6), `wall_ext_north` (6), `wall_ext_east` (6), `int_z13_pass_segment` (9) |
| Loose vertices | **0** | — |
| Loose edges | **0** | — |
| Degenerate faces (<1e-8 m²) | **0** | — |
| Remaining modifiers (Boolean or other) | **0** | — |
| Unapplied scale/rotation on mesh objects | **0** | — |
| Mesh integrity around wall openings | Confirmed by wall-only BVH raycasts (Section 4.2) | — |

Exact affected-object names from the pre-correction audit are listed above; **no remaining artifacts recorded** in `corrected_evidence/mesh-quality.json` (`remaining_artifacts: []`), consistent with independent findings.

---

## 7) Render verification

### 7.1 Programmatic checks (all 9 corrected PNGs)

| Render | Resolution | Bytes | SHA-256 differs from original | Mean abs pixel diff vs original | RGB stddev (corrected) | Programmatic status |
|---|---|---:|---|---:|---|---|
| `CAM_top_down.png` | 1920×1080 | 2,050,593 | yes | 4.8 / 4.8 / 4.9 | 44.2 / 43.6 / 43.4 | **PASS** |
| `CAM_front_south.png` | 1920×1080 | 1,317,813 | yes | 0.78 / 0.75 / 0.70 | 33.3 / 33.3 / 33.1 | **PASS** |
| `CAM_side_east.png` | 1920×1080 | 1,395,400 | yes | 0.43 / 0.43 / 0.42 | 35.4 / 35.3 / 34.9 | **PASS** |
| `CAM_perspective.png` | 1920×1080 | 1,801,216 | yes | 2.21 / 2.23 / 2.24 | 39.9 / 39.3 / 38.8 | **PASS** |
| `CAM_iso_overview.png` | 1920×1080 | 1,941,401 | yes | 3.37 / 3.41 / 3.46 | 41.8 / 41.2 / 40.8 | **PASS** |
| `CAM_entrance.png` | 1920×1080 | 1,787,204 | yes | 13.69 / 13.12 / 12.32 | 39.9 / 39.0 / 38.0 | **PASS** (framing caveat below) |
| `CAM_main_dining.png` | 1920×1080 | 2,259,817 | yes | 5.09 / 5.17 / 5.31 | 43.1 / 42.6 / 42.4 | **PASS** (framing caveat below) |
| `CAM_private_dining.png` | 1920×1080 | 2,029,276 | yes | 7.62 / 8.10 / 8.52 | 39.7 / 39.9 / 40.0 | **PASS** (framing caveat below) |
| `CAM_window_dining.png` | 1920×1080 | 1,990,339 | yes (metadata only) | **0.0 / 0.0 / 0.0** | 10.7 / 2.6 / 1.6 | **PARTIAL** — pixel-identical to original; low-variance bluish |

### 7.2 Camera framing obstruction evidence (center-ray, read-only)

| Camera | First hit along view direction | Distance | Interpretation |
|---|---|---:|---|
| `CAM_top_down` | `floor_slab` | 35.0 m | Expected overhead view |
| `CAM_front_south` | `wall_ext_south` | 20.0 m | Expected south elevation |
| `CAM_side_east` | `wall_ext_east` | 20.0 m | Expected east elevation |
| `CAM_perspective` | `floor_slab` | 37.76 m | Expected overview |
| `CAM_iso_overview` | `floor_slab` | 34.33 m | Expected overview |
| `CAM_window_dining` | **`W-02_frame`** | **1.82 m** | Camera placed immediately outside a solid placeholder window-frame box; explains uniform bluish, pixel-unchanged image; window dining interior not shown |
| `CAM_entrance` | **`W-08_frame`** | **6.25 m** | Center ray blocked by solid south window placeholder |
| `CAM_main_dining` | **`int_z5_mid`** | **2.88 m** | Camera south of Z=5 partition; center ray hits interior partition |
| `CAM_private_dining` | **`int_z13_east`** | **8.54 m** | Center ray terminates on Z=13 partition segment |

### 7.3 Visual inspection
**NOT TESTED.** This audit could not visually view any PNG (no image-input capability). Human visual review is still required for all nine corrected renders, especially `CAM_top_down.png`, `CAM_private_dining.png`, and the supplementary views listed in Section 7.2. Screenshot references are in `docs/stage-2/renders_corrected/`.

---

## 8) Differences from original approved design

| Area | Original (pre-correction) | Corrected (verified) | Approval basis |
|---|---|---|---|
| South/north exterior wall thickness | 0.40 m (defect) | **0.20 m** | C1 approved |
| West/east exterior wall thickness | 0.20 m | 0.20 m (unchanged) | C1 approved |
| Footprint / wall height / openings | 25×18 m / 3.6 m / approved gaps | unchanged | C1 approved |
| D-INT-04 screen | 3 solid panels blocking opening | **2 panels (`_1`, `_3`) + 4 posts; central 8.5–9.5 bay clear (0.92 m)** | C2 Option A approved |
| Mesh quality | 4 objects with 6/6/6/9 non-manifold edges | 0 non-manifold edges / loose verts across 154 meshes | C3 approved |
| Table/chair/marker world transforms | Children parented without keep-transform (doubled world offsets) | Keep-transform parenting; world positions equal approved layout | Defect fix implementing R1 approved layout |
| Table positions/rotations/seats/zones | 12 tables, 48 seats, approved coordinates | **identical** | R1 approved |
| Door swings / restroom accessibility | unmodeled / unverified | unchanged (deferred) | R2 / R3 deferred |

### Newly observed artifacts / metadata deltas (not geometry defects)
1. `blender/scripts/__pycache__/stage2_blockout.cpython-311.pyc` — leftover bytecode cache from in-memory root-cause import; harmless build artifact in `blender/scripts/`.
2. `blender/restaurant_stage2_blockout.blend1` — Blender auto-save copy created when overwriting the `.blend` (SHA-256 `1B741D50...`), additional to the verified pre-correction backup.
3. `docs/stage-2/corrected_evidence/restaurant-tables.blockout.json` uses short zone labels `main`, `window`, `private` whereas the original approved `docs/stage-2/restaurant-tables.blockout.json` uses `MainDining`, `WindowDining`, `PrivateDining`. Table IDs, positions, rotations, dimensions, and capacities are identical. Downstream web/app consumers should use the original approved zone vocabulary unless otherwise decided.

---

## 9) Remaining limitations & risks

| # | Limitation / risk | Status |
|---:|---|---|
| L1 | Human visual inspection of all 9 corrected renders | **NOT TESTED** |
| L2 | `CAM_window_dining.png` pixel-identical to original, low-variance bluish; center ray hits `W-02_frame` at 1.82 m (solid placeholder frame blocks view) | **PARTIAL** (pre-existing framing defect) |
| L3 | `CAM_entrance`, `CAM_main_dining`, `CAM_private_dining` center rays occluded by solid frame/partition placeholders | **PARTIAL** (pre-existing blockout convention) |
| L4 | Symbolic door/window frame boxes are solid volumes filling openings in full-scene raycasts, despite real wall cutouts | **PARTIAL** (pre-existing placeholder convention; relevant to any future circulation/egress modeling) |
| L5 | Corrected metadata JSON zone-label vocabulary differs from original approved metadata | **PARTIAL** (metadata only) |
| L6 | Door-swing clearance (R2 deferred) | **NOT TESTED** |
| L7 | Restroom accessibility / turning / fixture compliance (R3 deferred) | **NOT TESTED** |
| L8 | Accessibility, fire, structural, building-code, egress compliance | **NOT TESTED** (no claim) |
| L9 | Tight chair clearances (T06–T08 1.165 m, T12 1.115 m, T11–T12 1.150 m) and 6 visual clearance-marker overlaps | **PARTIAL** (documented, accepted as blockout conditions per R1; no tables moved) |
| L10 | Leftover `__pycache__` and `.blend1` files | **NOTE** (housekeeping only) |

---

## 10) PASS / FAIL / PARTIAL / NOT TESTED matrix

| ID | Audit item | Result | Exact evidence reference |
|---:|---|---|---|
| F-01 | Corrected `.blend` and script readable; backups verified | **PASS** | SHA-256 hashes Section 2; `correction-backup-verification.json` |
| F-02 | Exact 25 × 18 m floor footprint | **PASS** | `floor_slab` bbox (0,0,-0.2)–(25,18,0) |
| F-03 | All four exterior walls 0.20 m thick | **PASS** | Section 4.1 world bboxes |
| F-04 | Wall height 3.6 m | **PASS** | All 4 exterior wall Z dims 3.6 |
| F-05 | Approved interior/exterior wall openings | **PASS** | Section 4.2 segment gaps + wall-only BVH raycasts + control rays |
| F-06 | D-INT-04 total opening 3.0 m | **PASS** | `int_x17_dining_south` 7.5 → `int_x17_dining_north` 10.5 |
| F-07 | D-INT-04 central clear passage ≈0.92 m | **PASS** | 0.92 m face-to-face between 8.5/9.5 posts; raycasts at Y=8.6/9.0/9.4 = None |
| F-08 | D-INT-04 4 posts + 2 remaining panels | **PASS** | `D-INT-04_post_7.5/8.5/9.5/10.5`, `screen_panel_1`, `screen_panel_3` |
| F-09 | Zone J BOH corridor | **PASS** | Section 4.3; `D-INT-09_frame`, `D-EXT-02_frame`, no dining furniture intrusion |
| F-10 | 12 tables / 48 chairs / 12 bases / 12 markers | **PASS** | Section 5 object counts vs original metadata |
| F-11 | Table positions, rotations, dimensions, capacities | **PASS** | 12/12 exact vs `docs/stage-2/restaurant-tables.blockout.json` |
| F-12 | Chair world positions | **PASS** | 48/48 within 0.001 m of recomputed expected world centers |
| F-13 | Parenting / world transforms; no new offsets/overlaps | **PASS** | Non-identity `matrix_parent_inverse`; 0 chair–chair, chair–wall, chair–table overlaps |
| F-14 | Clearance marker positions/dimensions | **PASS** | 12/12 at table center, table+1.8 m, wire/non-render |
| F-15 | Non-manifold edges / loose vertices / modifiers / degenerate faces | **PASS** | 0 across 154 mesh objects; 0 modifiers |
| F-16 | Boolean / opening mesh integrity | **PASS** | Wall-only BVH raycasts + control rays (Section 4.2) |
| F-17 | Corrected renders present, 1920×1080, non-blank, changed | **PASS** | Section 7.1 programmatic PNG checks |
| F-18 | Window dining framing | **PARTIAL** | `CAM_window_dining.png` pixel-identical to original; `W-02_frame` hit at 1.82 m |
| F-19 | Supplementary camera framing (entrance/main/private) | **PARTIAL** | Section 7.2 center-ray obstructions |
| F-20 | Human visual inspection of 9 corrected PNGs | **NOT TESTED** | No image input in this session; `docs/stage-2/renders_corrected/` |
| F-21 | Corrected metadata zone labels vs approved vocabulary | **PARTIAL** | `main/window/private` vs `MainDining/WindowDining/PrivateDining`; all other fields identical |
| F-22 | Tight clearances and marker overlaps documented | **PASS (documented)** | Section 5; `clearance-analysis.json` |
| F-23 | Door-swing clearance | **NOT TESTED** | R2 deferred |
| F-24 | Restroom accessibility | **NOT TESTED** | R3 deferred |
| F-25 | Accessibility / fire / structural / building-code compliance | **NOT TESTED** | No claim |
| F-26 | No new geometry FAIL introduced by corrections | **PASS** | Sections 4–6; no FAIL items |

---

## 11) Exact evidence references

- Corrected Blender scene: `blender/restaurant_stage2_blockout.blend`
- Corrected script: `blender/scripts/stage2_blockout.py` (backup: `blender/scripts/backups/stage2_blockout.pre-correction.py`)
- Corrected scene backup: `blender/backups/restaurant_stage2_blockout.pre-correction.blend`
- Backup manifest: `docs/stage-2/correction-backup-verification.json`
- Implementation report: `docs/stage-2/STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md`
- Independent corrected evidence: `docs/stage-2/corrected_evidence/blender-verification.json`, `mesh-quality.json`, `clearance-analysis.json`, `restaurant-tables.blockout.json`, `blockout-summary.json`
- Original approved table metadata: `docs/stage-2/restaurant-tables.blockout.json`
- Corrected screenshots for human visual review: `docs/stage-2/renders_corrected/CAM_top_down.png`, `CAM_front_south.png`, `CAM_side_east.png`, `CAM_perspective.png`, `CAM_iso_overview.png`, `CAM_entrance.png`, `CAM_main_dining.png`, `CAM_private_dining.png`, `CAM_window_dining.png`
- Prior audit/plan: `docs/stage-2/STAGE_2_INDEPENDENT_AUDIT.md`, `docs/stage-2/STAGE_2_CORRECTION_PLAN.md`

---

## 12) Audit conclusion

All approved Stage 2 corrections (C1, C2, C3, R1) and the parenting fix were independently verified against the corrected Blender scene with **no FAIL on geometry, furniture, parenting, opening, screen, or mesh-quality checks**. Exterior walls are 0.20 m on all four sides, footprint is exactly 25×18 m, height 3.6 m, D-INT-04 has the approved 3.0 m opening with two fixed panels and a 0.92 m clear central bay, 12 tables/48 seats match original approved coordinates and rotations in world space, and all 154 meshes are free of non-manifold edges and loose geometry.

Remaining items are **NOT TESTED** (human visual inspection of renders, door swings, restroom accessibility, regulatory compliance) or **PARTIAL** (supplementary camera framing occluded by solid placeholder frames/partitions, window dining render pixel-unchanged, metadata zone-label vocabulary, documented tight clearances and marker overlaps).

**Stage 2 remains awaiting explicit human approval. Stage 3 remains NOT AUTHORIZED.**
