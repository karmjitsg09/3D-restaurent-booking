# Stage 2B — Camera & Render Deficiency Investigation / Correction Plan (READ-ONLY)

**Project:** `E:\cafe 3d booking application`  
**Date:** 2026-12-23  
**Type:** Read-only investigation + proposed correction planning  
**Scene under investigation:** `blender/restaurant_stage2_blockout.blend` (SHA-256 `F609938718C82E8408C496B1D5939AC987599EEA030823723A47EAC7154F69E8`)  
**Generator under investigation:** `blender/scripts/stage2_blockout.py` (SHA-256 `956B5F23D93CEE4D4DACB11516412BAEAA1ED8CFFA3D9A8103FC3F28B75FCA17`)  
**Reports read:** `docs/stage-2/STAGE_2_COMPLETE_VISUAL_REVIEW.md`, `docs/stage-2/STAGE_2_FINAL_INDEPENDENT_AUDIT.md`, `docs/stage-2/STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md`  
**Final status:** Stage 2 approval remains **PENDING HUMAN APPROVAL** · Stage 3 remains **NOT AUTHORIZED**

> **Coordinate convention:** Every `(x, y, z)` in this document is **Blender world space**, where `x` = Spec X (0–25 m W–E), `y` = Spec Z (0–18 m S–N), `z` = vertical height (ground = 0). Rotation values are **evaluated** Blender Euler XYZ in degrees (constraint-driven where `TRACK_TO` applies).  
> **Method:** Read-only Blender 4.5.10 LTS headless extraction of all 9 cameras, `world_to_camera_view` projections of intended targets, and first-occluder `scene.ray_cast` line-of-sight checks. Candidate corrections were tested **in memory only** (temporary cameras created and removed; `.blend` never saved). Supporting evidence: `%TEMP%\opencode\stage2b_camera_investigation.json`, `%TEMP%\opencode\stage2b_candidate_refinement.json`.  
> **Visual limitation:** Direct visual observation of the nine PNGs is still **NOT TESTED** (this model has no image input). All findings are programmatic/geometrical.

---

## 1) Global root-cause summary

All nine cameras are created in `blender/scripts/stage2_blockout.py` lines **605–652**; opening-frame placeholders are created in lines **438–474**; render resolution 1920×1080 in lines **682–684**; materials in lines **738–754**.

| Root cause | Exact source | Affected cameras | Category |
|---|---|---|---|
| All 5 supplementary/overview perspective cameras share one `TRACK_TO CAM_target_center` empty at `(12.5, 9.0, 1.6)` | `stage2_blockout.py:609, 624–628, 642–649` | `CAM_perspective`, `CAM_iso_overview`, `CAM_entrance`, `CAM_main_dining`, `CAM_private_dining`, `CAM_window_dining` | **Camera targeting + framing** |
| Door/window `_frame` objects are **solid boxes filling their openings**, not hollow perimeters; window frames use opaque bluish `MAT_frame_glass_blockout` (0.35, 0.50, 0.58) | `stage2_blockout.py:438–471`, `742–743` | `CAM_window_dining`, `CAM_entrance`, plus all façade/opening views | **Occlusion geometry (placeholder markers)** |
| Exterior walls are 0.20 m thick × 3.6 m high; interior partitions are 3.6 m high; low eye-level cameras (2.2–2.4 m) outside or behind partitions cannot see over them | Approved C1 geometry; `wall_ext_*`, `int_*` objects | `CAM_front_south`, `CAM_side_east`, `CAM_entrance`, `CAM_main_dining`, `CAM_perspective`, `CAM_iso_overview` | **Occlusion by approved geometry** |
| `CAM_top_down` `ortho_scale = 28` gives 15.75 m vertical coverage at 16:9 → Y = 1.125..16.875; north/south exterior walls cropped | `stage2_blockout.py:633` | `CAM_top_down` | **Framing** |
| `reception_back_wall_panel` at `(8.0, 0.35, 1.8)`, dims `(3.2, 0.1, 1.4)`, and `reception_counter` at `(8.0, 1.2, 0.55)`, dims `(2.8, 0.7, 1.1)`, stand directly behind `D-ENT-01` | Approved Zone J/reception blockout | `CAM_entrance` (any straight axial outside-to-interior view) | **Occlusion by approved geometry** |

**Crucial distinction:** Only the first two items involve non-approved camera/placeholder-marker definitions. Exterior walls, interior partitions, reception furniture, openings, tables, chairs, and D-INT-04 panels are **approved geometry** and must not be altered by a camera-only pass.

---

## 2) Per-camera investigation (all 9)

### 2.1 `CAM_private_dining` — FAIL (framing/targeting only)
- **Current position / evaluated rotation:** `(14.5, 6.0, 2.4)` / `(77.49°, 0.00°, 33.69°)`; view direction `(-0.5415, 0.8123, -0.2166)`.
- **Target & projection:** `TRACK_TO CAM_target_center` `(12.5, 9.0, 1.6)`; PERSP, 28 mm, clip 200 m.
- **Intended objects:** Private dining tables `table_T11` `(20.6, 7.6, 0.75)`, `table_T12` `(20.6, 10.8, 0.75)`; D-INT-04 central-bay screen objects `D-INT-04_post_7.5` `(17.0, 7.5, 1.15)`, `D-INT-04_post_8.5` `(17.0, 8.5, 1.15)`, `D-INT-04_post_9.5` `(17.0, 9.5, 1.15)`, `D-INT-04_post_10.5` `(17.0, 10.5, 1.15)`, `D-INT-04_screen_panel_1` `(17.0, 8.0, 1.1)`, `D-INT-04_screen_panel_3` `(17.0, 10.0, 1.1)`.
- **Viewing region that should be shown:** Private dining zone east of `X = 17` between `Y = 5` and `Y = 13`, plus the clear D-INT-04 central bay at `X = 17, Y = 8.5–9.5` (between posts 8.5 and 9.5).
- **Blockers / evidence:** Not occlusion — **camera points the wrong way**. Camera is west of `X = 17` (inside main dining) and aimed northwest at `(12.5, 9.0, 1.6)`. Projected centers: `T11` UV `(-2.327, 2.253)`, `T12` UV `(6.779, -1.668)`; **0/2 private tables and 0/6 D-INT-04 objects in frame**. `T06/T07/T08` (main dining) fill the frame instead; center ray unobstructed to `floor_slab`.
- **Cause:** **Camera targeting + framing** (shared `TRACK_TO CAM_target_center`), not a geometry defect.
- **Proposed correction (camera-only, exact):** Remove `TRACK_TO` from `CAM_private_dining`; set `location = (23.8, 9.0, 2.4)`, aim at `(17.0, 9.0, 1.2)`, `lens = 24 mm`. In-memory simulation: **8/8 intended objects in frame**, 5 clear, 2 self-tabletop hits (`T11`, `T12` centers), 1 blocked (`post_7.5` by `int_x17_dining_south`); **center sightline through the clear central bay is unobstructed** (`center = None`). Alternative west-looking-east: `(15.8, 9.0, 2.0)` → `(20.6, 9.2, 0.9)`, 18 mm (6/8 in frame; `T12` center partially blocked by `post_9.5`; `post_7.5`/`post_10.5` out of frame) — inferior.
- **Without changing approved geometry?** **YES** (camera transform/constraint only).

### 2.2 `CAM_window_dining` — FAIL (occlusion + targeting + framing)
- **Current position / evaluated rotation:** `(20.0, -1.5, 2.2)` / `(87.34°, 0.00°, 35.54°)`; view direction `(-0.5806, 0.8129, -0.0464)`.
- **Target & projection:** `TRACK_TO CAM_target_center` `(12.5, 9.0, 1.6)`; PERSP, 28 mm.
- **Intended objects:** Window dining tables `table_T09` `(17.8, 2.6, 0.75)`, `table_T10` `(21.4, 2.6, 0.75)`; south windows `W-01_frame` `(16.7, 0.10, 1.85)`, `W-02_frame` `(19.3, 0.10, 1.85)` (dimensions 1.8 × 0.24 × 1.9 m each).
- **Viewing region that should be shown:** Window dining zone south of `Y = 5`, `X = 15–25`, with `T09`/`T10` and the W-01/W-02 window wall.
- **Blockers / evidence:** Camera sits **0.7 m outside `wall_ext_south`** (`Y = -1.5`), looking into solid `W-02_frame` at **1.821 m**. Center ray hits `W-02_frame`; `W-02_frame` blocks `T09` and all screens, `W-01_frame` blocks 2 tables/6 chairs, `wall_ext_south` blocks 4 tables/15 chairs. `T10` is out of frame (UV `(1.558, -0.225)`). Render is pixel-equivalent to original (max channel diff 2/255), 81.05% bluish `[96,128,128]`.
- **Cause:** **Camera placement/occlusion + shared targeting**, compounded by **solid `_frame` placeholder geometry** when viewing from outside. Pre-existing defect, not a Stage 2 regression.
- **Proposed correction (camera-only, exact):** Remove `TRACK_TO`; place `CAM_window_dining` **inside** window dining at `(19.6, 5.0, 2.2)`, aim at `(19.6, 2.6, 0.9)` (`T09` center), `lens = 20 mm`. In-memory simulation: `T09`, `T10`, `W-01_frame`, `W-02_frame` **all in frame, 0 hard blockers**, center ray clear. Alternative three-quarter interior view `(23.5, 4.5, 2.2)` → `(19.0, 2.6, 0.9)`, 22–28 mm, also 4/4 in frame, 0 hard blockers. Placing the camera inside avoids `W-02_frame` entirely, so **hollow frames are not required** for this view.
- **Without changing approved geometry?** **YES** (camera-only). Hollowing `W-01/W-02_frame` would additionally be needed only if an outside-looking-in window view is wanted; that is a separate, non-camera geometry change.

### 2.3 `CAM_entrance` — PARTIAL (severe occlusion)
- **Current position / evaluated rotation:** `(8.0, -6.0, 2.2)` / `(87.81°, 0.00°, -16.70°)`; view direction `(0.2871, 0.9571, -0.0383)`.
- **Target & projection:** `TRACK_TO CAM_target_center` `(12.5, 9.0, 1.6)`; PERSP, 28 mm.
- **Intended objects:** `D-ENT-01_frame` `(8.0, 0.10, 1.2)` (2.0 × 0.24 × 2.4 m) and main-dining circulation/tables `T04` `(7.2, 7.2)`, `T05` `(9.8, 7.2)`, `T07` `(7.2, 10.8)`, `T08` `(9.8, 10.8)`.
- **Blockers / evidence:** Center ray hits solid `W-08_frame` at **6.248 m** (`(9.794, -0.02, 1.961)`); `wall_ext_south` and solid `D-ENT-01_frame` block every in-frame table (0/9 tables, 0/37 chairs, 0/6 screens unoccluded). Even with all `_frame` placeholders ignored in simulation, an axial outside view at `(8.0, -5.0, 2.2)` → `(8.0, 8.0, 1.2)` hits `reception_back_wall_panel` at 5.316 m — **the reception panel behind the door blocks a straight-through sightline** under approved geometry.
- **Cause:** **Camera targeting + occlusion** by approved `wall_ext_south` and reception blockout, plus **solid `D-ENT-01_frame`/`W-08_frame` placeholder geometry**.
- **Proposed correction (camera-only, exact):** Choose one of two explicit purposes, both removing `TRACK_TO`:
  - **Entrance hall interior view:** `(8.0, 1.0, 2.2)` → `(8.0, 8.0, 1.2)`, 24 mm — shows `T04`, `T05`, `T07`, `T08` with 0 hard blockers (only nearby chairs/tabletops at their centers); `D-ENT-01` is behind the camera, so this view does **not** show the door itself.
  - **Exterior + interior axial overview from above:** `(8.0, -6.0, 8.0)` → `(8.0, 8.0, 0.8)`, 26 mm — `center = None` (clear over reception panel); `D-ENT-01_frame`, `T04`, `T05`, `T07`, `T08` all in frame, though the door marker itself is hit by `reception_counter` along its center ray and `T05` by `int_z5_mid`.
- **Without changing approved geometry?** **YES** for either camera-only option. Achieving a level, straight-through eye-level entrance sightline would require changing/hollowing `D-ENT-01_frame` **and** altering/repositioning `reception_back_wall_panel`/`reception_counter` — **not** permitted under geometry preservation.

### 2.4 `CAM_main_dining` — PARTIAL (severe occlusion)
- **Current position / evaluated rotation:** `(8.5, 2.5, 2.4)` / `(84.02°, 0.00°, -31.61°)`; view direction `(0.5212, 0.8470, -0.1042)`.
- **Target & projection:** `TRACK_TO CAM_target_center` `(12.5, 9.0, 1.6)`; PERSP, 28 mm.
- **Intended objects:** Main dining tables `T01`–`T08` (rows at `Y = 7.2` and `Y = 10.8`, `X = 2.0, 4.6, 7.2, 9.8`).
- **Blockers / evidence:** Camera is south of the 3.6 m high `Z = 5` partition; center ray hits `int_z5_mid` at **2.881 m**. Only `T05` and `T08` in frame (1/3 clear, 2/14 chairs clear); `int_x11_front` blocks 7 chairs and all 6 D-INT-04 screen objects; `T01`–`T04`, `T06`, `T07` are out of frame.
- **Cause:** **Camera targeting + framing + occlusion** by approved `int_z5_mid` and `int_x11_front` partitions (3.6 m high).
- **Proposed correction (camera-only, exact):** Remove `TRACK_TO`; relocate inside main dining **north of `Z = 5`** at `(2.5, 6.2, 2.8)`, aim at `(7.2, 9.0, 0.9)`, `lens = 20 mm`. In-memory simulation: **6/8 main tables in frame (`T03`–`T08`), 0 hard blockers** (`T01`/`T02` remain out of frame behind the restroom/Z5 partition; use `CAM_top_down` for full 12-table coverage). Simpler axial alternative: `(7.0, 6.0, 2.6)` → `(7.0, 9.5, 0.9)`, 20 mm (3/8 tables in frame, 0 hard blockers).
- **Without changing approved geometry?** **YES** (camera-only).

### 2.5 `CAM_perspective` — PARTIAL (overall exterior perspective)
- **Current position / evaluated rotation:** `(-10.0, -12.0, 16.0)` / `(64.93°, 0.00°, -46.97°)`; view direction `(0.6622, 0.6180, -0.4238)`.
- **Target & projection:** `TRACK_TO CAM_target_center` `(12.5, 9.0, 1.6)`; PERSP, 35 mm. (Also `scene.camera` active render camera.)
- **Intended objects:** Overall building — all 12 tables, 48 chairs, 6 D-INT-04 screen objects, exterior walls/openings.
- **Blockers / evidence:** 12/12 tables and 48/48 chairs project in frame, but only 5 tables, 14 chairs, 5/6 screen objects unoccluded. First blockers: `wall_ext_west` (`T01`, `T02`), `rest_partition_z39_mid/right` (`T03`, `T04`), `wall_ext_south` (`T09`, `T10`), `int_x15_north` (`T11`), `int_x17_dining_south` (`post_7.5`). Building bbox UV `u [-0.038, 0.932], v [-0.158, 0.805]` → bottom footprint corners cropped.
- **Cause:** **Framing + occlusion** by 3.6 m exterior walls and full-height interior partitions; low elevation angle (16 m height at ~27 m horizontal distance).
- **Proposed correction (camera-only, exact):** Raise to `(-10.0, -12.0, 26.0)`, keep `TRACK_TO CAM_target_center` (or explicit aim `(12.5, 9.0, 1.6)`) and `lens = 35 mm`. In-memory simulation: **18/18 intended targets in frame**, 5 clear + 9 self-tabletop/chair (visible), residual **4 hard blocks from interior partitions only** (`T01` by `int_z5_west`, `T04` by `int_z5_rec_left`, `T09` by `int_x15_south`, `post_7.5` by `int_x17_dining_south`); no exterior-wall occlusion of tables. For full 12/12 + 48/48 unoccluded evidence, `CAM_top_down` (P0) remains authoritative; a render-time hide of `wall_ext_*` only (no geometry change) could produce a true cutaway overview if separately approved.
- **Without changing approved geometry?** **YES** (camera elevation only).

### 2.6 `CAM_iso_overview` — PARTIAL (isometric-style overview)
- **Current position / evaluated rotation:** `(-8.0, -8.0, 18.0)` / `(58.37°, 0.00°, -50.33°)`; view direction `(0.6554, 0.5435, -0.5244)`.
- **Target & projection:** `TRACK_TO CAM_target_center` `(12.5, 9.0, 1.6)`; PERSP, 35 mm.
- **Intended objects:** Overall building — all 12 tables, 48 chairs, 6 D-INT-04 screen objects.
- **Blockers / evidence:** 12/12 tables and 48/48 chairs in frame; 8 tables, 30 chairs, 5/6 screens unoccluded. First blockers: `int_z5_west`, `int_z5_rest_mid`, `int_x5_front` (`T01`, `T03`, `T04`), `int_z5_right` (`T11`), `int_x17_dining_south`/`int_x17_dining_north` (`post_7.5`, `post_10.5`). Building bbox UV `u [-0.038, 0.932], v [-0.356, 0.890]` → south footprint corners cropped.
- **Cause:** **Framing + occlusion** by full-height interior partitions and viewing elevation.
- **Proposed correction (camera-only, exact):** Raise to `(-8.0, -8.0, 26.0)`, keep `TRACK_TO CAM_target_center` and `lens = 35 mm`. In-memory simulation: **18/18 in frame**, 4 clear + 12 self-tabletop (visible), only **2 hard blocks** (`post_10.5` by `int_x17_dining_north`, `post_7.5` by `int_x17_dining_south`); all 12 table centers visible.
- **Without changing approved geometry?** **YES** (camera elevation only).

### 2.7 `CAM_top_down` — PASS with framing caveat
- **Current position / evaluated rotation:** `(12.5, 9.0, 35.0)` / `(0.00°, 0.00°, 0.00°)`; view direction `(0.0, 0.0, -1.0)`.
- **Target & projection:** No constraint; ORTHO, `ortho_scale = 28.0 m`, clip 200 m.
- **Intended objects:** Entire 25 × 18 m footprint, both corrected 0.20 m exterior walls, 12 tables, 48 chairs, 6 D-INT-04 screen objects, D-INT-04 central passage.
- **Framing math (1920×1080 = 16:9):** Blender `ortho_scale` is horizontal coverage: `width = S`, `height = S × 1080/1920 = 0.5625·S`. At `S = 28`: X coverage `-1.5..26.5` (25 m + 1.5 m margins each side), **Y coverage `1.125..16.875` (15.75 m)** → north/south exterior walls (`Y = 0..0.2` and `Y = 17.8..18.0`) are **cropped**; simulated building bbox UV `v [-0.0714, 1.0714]`, `all_8_corners_in_frame = False`. All 12 tables, 48 chairs, and 6 screen objects are in frame and unoccluded.
- **Required scale:** For margin `m` on every side: `S ≥ max(25 + 2m, (18 + 2m) × 16/9)`. The vertical term governs.
  - `m = 0.5 m`: `S ≥ 19 × 16/9 = 33.778` → **recommend `S = 34.0`** (coverage 34 × 19.125 m; Y `-0.5625..18.5625`, 0.5625 m N/S margin; X `-4.5..29.5`; simulated corners UV `u [0.1324, 0.8676], v [0.0294, 0.9706]`, `all_8_corners_in_frame = True`).
  - `m = 1.0 m`: `S ≥ 20 × 16/9 = 35.556` → **preferred `S = 36.0`** (coverage 36 × 20.25 m; Y `-1.125..19.125`, 1.125 m N/S margin; simulated corners UV `u [0.1528, 0.8472], v [0.0556, 0.9444]`, `all_8_corners_in_frame = True`).
  - At `S = 34–36`, the 0.20 m wall depth spans ≈ **10.7–11.3 px** vertically — visually resolvable as a wall band, giving direct C1 evidence.
- **Cause:** **Framing only** (parameter `ortho_scale`), no occlusion or geometry defect.
- **Proposed correction (camera-only, exact):** `stage2_blockout.py:633` and `.blend` `CAM_top_down.data.ortho_scale`: `28 → 36` (minimum acceptable `34`); keep location `(12.5, 9.0, 35.0)`, rotation `(0, 0, 0)`.
- **Without changing approved geometry?** **YES** (camera data only).

### 2.8 `CAM_front_south` — PARTIAL (appropriate as required south elevation)
- **Current position / evaluated rotation:** `(12.5, -20.0, 3.0)` / `(90.00°, 0.00°, 0.00°)`; view direction `(0.0, 1.0, 0.0)`.
- **Target & projection:** No constraint; ORTHO, `ortho_scale = 30.0 m` → 30 × 16.875 m coverage (X `-2.5..27.5`, Z `-5.4375..11.4375`); building bbox UV `u [0.083, 0.917], v [0.322, 0.536]` — full 25 m width and 3.6 m height in frame with generous margin.
- **Intended objects:** South façade: `wall_ext_south`, entrance `D-ENT-01_frame` `(8.0, 0.10, 1.2)`, windows `W-01`, `W-02`, `W-03`, `W-04`, `W-08`.
- **Blockers / evaluation:** Center ray hits `wall_ext_south` at **20.0 m** — **expected** for a true orthographic elevation. All 12 tables/48 chairs project behind the wall (0 unoccluded) — also expected.
- **Is the intended presentation appropriate?** **YES for a required front/south elevation** checking overall height, width, and opening placement. **LIMITATIONS:** (a) solid `D-ENT-01_frame` and `W-*_frame` placeholders fill their openings as boxes, so openings read as filled panels rather than voids; (b) a perpendicular elevation cannot show the 0.20 m wall thickness (depth is along the view axis) — C1 thickness evidence must come from P0 `CAM_top_down` (S = 34–36) or a corner/cutaway view.
- **Cause:** No defect in camera geometry; **presentation limitation** (opaque placeholder frames + elevation projection).
- **Proposed correction:** Keep camera as-is. Optional, only if separately approved: hollow `_frame` markers (`stage2_blockout.py:438–471`) so openings read as voids; add a corner/cutaway detail camera for wall thickness.
- **Without changing approved geometry?** **YES** (no change needed for elevation purpose).

### 2.9 `CAM_side_east` — PARTIAL (appropriate as required east elevation)
- **Current position / evaluated rotation:** `(45.0, 9.0, 3.0)` / `(90.00°, 0.00°, 90.00°)`; view direction `(-1.0, 0.0, 0.0)`.
- **Target & projection:** No constraint; ORTHO, `ortho_scale = 22.0 m` → 22 × 12.375 m coverage (Y `-2.0..20.0`, Z `-3.1875..9.1875`); building bbox UV `u [0.091, 0.909], v [0.258, 0.548]` — full 18 m length and 3.6 m height in frame with balanced margins.
- **Intended objects:** East façade: `wall_ext_east`, `D-EXT-02_frame` `(24.9, 15.5, 1.05)`, windows `W-05_frame` `(24.9, 2.0, 1.85)`, `W-06_frame` `(24.9, 7.5, 1.85)`, `W-07_frame` `(24.9, 10.5, 1.85)`.
- **Blockers / evaluation:** Center ray hits `wall_ext_east` at **20.0 m** — **expected** for an orthographic side elevation; 0 furniture visible behind the wall — expected.
- **Is the intended presentation appropriate?** **YES for a required side/east elevation** checking length, height, and east openings, with the same two limitations as `CAM_front_south` (solid `_frame` placeholders; no depth/thickness evidence).
- **Cause:** No defect in camera geometry; **presentation limitation** only.
- **Proposed correction:** Keep camera as-is. Optional: hollow `_frame` markers; add corner/cutaway view for C1 wall thickness.
- **Without changing approved geometry?** **YES** (no change needed for elevation purpose).

---

## 3) Prioritized correction plan (proposed, NOT executed)

| Priority | ID | Action (exact references) | Solves | Geometry change? |
|---|---|---|---|---|
| **P0** | C-P0-1 | `CAM_top_down.data.ortho_scale`: `28 → 36` (min 34) in `stage2_blockout.py:633` + `.blend` | Full 25×18 m footprint, both 0.20 m exterior walls, direct C1 wall-band visual evidence | **No** |
| **P0** | C-P0-2 | `CAM_private_dining`: remove `TRACK_TO`, set `(23.8, 9.0, 2.4)` → `(17.0, 9.0, 1.2)`, `lens = 24` (`stage2_blockout.py:648`) | Private dining `T11`/`T12` + all 6 D-INT-04 screen objects + clear central bay (8/8 in frame, clear central sightline) | **No** |
| **P0** | C-P0-3 | `CAM_window_dining`: remove `TRACK_TO`, set `(19.6, 5.0, 2.2)` → `(19.6, 2.6, 0.9)`, `lens = 20` (`stage2_blockout.py:649`) | Window dining `T09`/`T10` + `W-01`/`W-02` (4/4 in frame, 0 hard blockers); eliminates pixel-identical bluish frame render | **No** |
| **P1** | C-P1-1 | `CAM_entrance`: remove `TRACK_TO`; choose interior hall `(8.0, 1.0, 2.2)` → `(8.0, 8.0, 1.2)`, 24 mm **or** elevated axial `(8.0, -6.0, 8.0)` → `(8.0, 8.0, 0.8)`, 26 mm (`stage2_blockout.py:646`) | Shows entrance circulation/tables without `W-08_frame` or `D-ENT-01_frame` occlusion; documents reception-panel limit | **No** |
| **P1** | C-P1-2 | `CAM_main_dining`: remove `TRACK_TO`, set `(2.5, 6.2, 2.8)` → `(7.2, 9.0, 0.9)`, `lens = 20` (`stage2_blockout.py:647`) | 6/8 main dining tables, 0 hard partition blockers | **No** |
| **P1** | C-P1-3 | `CAM_perspective` Z `16 → 26`; `CAM_iso_overview` Z `18 → 26` (`stage2_blockout.py:642, 645`); keep `TRACK_TO CAM_target_center`, 35 mm | 18/18 intended objects in frame; removes exterior-wall occlusion of tables; residual 2–4 interior-partition blocks only | **No** |
| **P2** | C-P2-1 | Add optional cutaway/corner-detail camera (or render-time `hide_render` of `wall_ext_*` only) to expose 0.20 m wall thickness and full interior | Direct visual evidence of C1 wall thickness and unoccluded interior | **No** (camera/render-visibility only; no geometry change) |
| **P2** | C-P2-2 | *Requires explicit separate geometry approval:* convert solid `_frame` placeholders (`stage2_blockout.py:438–474`; minimum `D-ENT-01_frame`, `W-01_frame`, `W-02_frame`, `W-08_frame`) into hollow 4-member perimeter frames (two jambs + head + sill) | Openings become see-through in elevations and any exterior-to-interior view | **YES** — changes placeholder `_frame` objects (does **not** change approved walls, openings, furniture, or D-INT-04) |

**Verification gate if P0/P1 are ever approved:** re-run read-only `world_to_camera_view` + first-occluder raycasts on the regenerated `.blend`, confirm 12 tables/48 chairs/0.20 m walls/D-INT-04 central bay unchanged, and require **human visual inspection** of the resulting PNGs.

---

## 4) Files that would need modification if separately approved

**Camera-only scope (P0/P1/C-P2-1):**
1. `blender/scripts/stage2_blockout.py` — `add_cameras()` lines 605–652.
2. `blender/restaurant_stage2_blockout.blend` — regenerated camera data (same generator).
3. `docs/stage-2/renders_corrected/*.png` — regenerated supplementary evidence renders (9 PNGs, 1920×1080).
4. New/updated review documentation (e.g. a Stage 2B camera-correction implementation report); **original** `docs/stage-2/renders/` and prior audit/review reports left untouched.

**If hollow `_frame` placeholders are separately approved (P2-2) additionally:**
5. `blender/scripts/stage2_blockout.py` — `build_opening_markers()` lines 438–474 (and any new hollow-frame helper).
6. `blender/restaurant_stage2_blockout.blend` — regenerated `doors_windows` collection.

**Explicitly NOT to be modified:** `wall_ext_*`, `int_*`, `rest_*`, `reception_*`, `table_T01`–`table_T12`, `chair_*`, `D-INT-04_*`, approved openings, `docs/stage-2/restaurant-tables.blockout.json`, backups, any booking application/database/backend/deployment files, and Git history (workspace is not a Git repo).

---

## 5) Final status & confirmations

- **Investigation status:** **COMPLETE (read-only, programmatic).** All 9 cameras inspected; root causes separated into camera targeting/framing, camera placement, occlusion by approved geometry, and solid placeholder `_frame` geometry. Corrected top-down orthographic scale calculated and verified (`34 m` minimum, `36 m` preferred). Direct visual observation of PNGs remains **NOT TESTED**.
- **Proposed changes:** Section 3 P0/P1/P2 plan only; **none implemented**.
- **Geometry preservation confirmation:** All P0/P1/C-P2-1 corrections are achievable **without changing any approved geometry** (walls, 0.20 m thickness, 3.6 m height, 25 × 18 m footprint, openings, Zone A–J, 12 tables/48 chairs, D-INT-04 Option A central passage). Only optional P2-2 (hollow `_frame` marker boxes) would alter non-approved placeholder frame geometry and requires its own explicit approval. Scene `.blend` SHA-256 `F609938718C82E8408C496B1D5939AC987599EEA030823723A47EAC7154F69E8` and script SHA-256 `956B5F23D93CEE4D4DACB11516412BAEAA1ED8CFFA3D9A8103FC3F28B75FCA17` are unchanged from the audited Stage 2 corrected state.
- **Explicit statement of non-implementation:** **No implementation occurred** — no Blender scene changes or saves, no script edits, no render regeneration, no camera position/rotation changes in the project, no furniture/wall/door/partition edits, no backup or temp file deletions, no application changes, no commits or pushes, no Stage 3 work. Only this plan document was created.
- **Stage 2 approval:** **PENDING HUMAN APPROVAL** (including human visual inspection of all 9 corrected PNGs).
- **Stage 3:** **NOT AUTHORIZED**.
