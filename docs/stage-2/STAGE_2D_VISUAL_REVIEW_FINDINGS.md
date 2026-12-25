# Stage 2D — Visual Review Findings and Camera Investigation (READ-ONLY)

**Project:** `E:\cafe 3d booking application`  
**Date:** 2026-12-24  
**Type:** Preliminary human visual findings (contact-sheet screenshot) + read-only camera/lighting investigation + proposed correction plan  
**Status:** **PRELIMINARY FINDINGS RECORDED — AWAITING EXPLICIT APPROVAL OF ANY CORRECTION PLAN**  
**Gates:** Stage 2 final approval: **PENDING HUMAN APPROVAL** (not granted) · Stage 3: **NOT AUTHORIZED** (not started)  
**Compliance disclaimer:** No accessibility, fire, structural, egress, or building-code compliance is claimed or verified.

> **Critical transparency note:** The nine status labels in §1 are **preliminary human assessments based on a contact-sheet screenshot of the nine Stage 2C renders**, **not full-resolution render inspection**. They are recorded verbatim from the human reviewer. All numerical camera, visibility, obstruction, lighting, and candidate-transform data in §3–§5 are **independent programmatic measurements** from local files (headless Blender 4.5.10 LTS read-only extraction, in-memory candidate evaluation, and PNG pixel statistics). **No candidate camera was rendered**, so predicted improvements are geometric/projection-based, not visually verified.  
> **Coordinate convention:** All coordinates are **Blender world space** (`x` = Spec X 0–25 m W–E, `y` = Spec Z 0–18 m S–N, `z` = vertical height, ground = 0). Euler rotations are **evaluated XYZ in degrees** (constraint-driven where `TRACK_TO` applies).  
> **Tools:** Local file reads, headless Blender read-only extraction, Python/PIL/numpy pixel statistics, SHA-256 checks. **Browse MCP was not used.**

---

## 1) Preliminary human visual findings — contact-sheet screenshot only

These are the human reviewer's preliminary assessments of `docs/stage-2/renders_stage2c/`. **Not full-resolution inspection.** Programmatic columns summarize corroborating local evidence, not a substitute for the human verdict.

| # | Render | Human preliminary status | Human note | Corroborating programmatic evidence (read-only) |
|---:|---|---|---|---|
| 1 | `CAM_top_down.png` | **PASS provisionally** | — | ORTHO `36.0` covers 36 × 20.25 m; all 8 building bbox corners in frame (`u [0.1528, 0.8472]`, `v [0.0556, 0.9444]`); 12/12 tables, 48/48 chairs, 6/6 D-INT-04 objects unoccluded; 0.20 m wall band ≈ 10.7 px |
| 2 | `CAM_iso_overview.png` | **PASS provisionally** | — | 12/12 table centers `SELF`/visible, 0 hard table blocks; center ray `floor_slab` @ 38.488 m; known south footprint corner crop `v -0.2724` and 8 hard-blocked chairs remain disclosed |
| 3 | `CAM_perspective.png` | **PASS provisionally** | — | 12/12 tables in frame, 9 `SELF` + 3 hard blocked by approved interior partitions; center ray `floor_slab` @ 41.852 m; known south corner crop `v -0.1564` |
| 4 | `CAM_front_south.png` | **PARTIAL** | — | Unchanged orthographic south elevation; center ray `wall_ext_south` @ 20.0 m (expected); 7/7 façade targets in frame; 20 solid `_frame` boxes fill openings; 0.20 m depth not visible perpendicular |
| 5 | `CAM_side_east.png` | **PARTIAL** | — | Unchanged orthographic east elevation; center ray `wall_ext_east` @ 20.0 m (expected); 5/5 façade targets in frame; same solid `_frame` / depth limitations |
| 6 | `CAM_entrance.png` | **PARTIAL** | **Foreground wall dominates** | Grid occupancy: `int_z5_rec_left` 22.92% + `int_z5_mid` 22.92% = **45.84%** of the frame from two 3.6 m high Z=5 partition slabs flanking D-INT-01; plus `int_z13_mid` 7.12%; floor only 11.98% |
| 7 | `CAM_main_dining.png` | **FAIL** | **Significant foreground/right-side obstruction** | Center ray hits `int_z5_mid` at **2.881 m**; grid occupancy `int_z5_mid` 32.64% + `int_x11_front` 31.25% = **63.89%** of frame from two near walls (<4 m); only 2/8 main tables in frame; all 6 D-INT-04 objects hard blocked |
| 8 | `CAM_private_dining.png` | **PARTIAL** | **Composition feels cramped** | `T11`/`T12` at 3.816/3.975 m, UV v = **0.1236** (very low in frame); `int_x17_dining_south` 15.1% + `int_x17_dining_north` 15.1% + `int_x17_boh_south` 7.12% = 37.32% dark wall slabs; camera only 1.2 m from `wall_ext_east` |
| 9 | `CAM_window_dining.png` | **FAIL** | **Insufficient brightness and contrast** | Lowest luminance of all nine renders: mean **55.06**, std **17.24**, 77.97% of pixels in `[32,64)` grey bin, 95th percentile 74.1, **0.0% >160**; 0.0% sky/bright exterior in view; no dedicated fill light in window-dining zone |

**Preliminary tally:** PASS provisionally **3** · PARTIAL **4** · FAIL **2** · NOT TESTED **0** (full-resolution human inspection still outstanding for all nine).

---

## 2) Sources read and investigation method

### 2.1 Documents and definitions read

- `blender/scripts/stage2_blockout.py`: `add_cameras()` lines **605–654**, `add_lights_blockout()` lines **657–678**, `setup_render_settings()` lines **681–689**, `render_cameras()` lines **692–704**, materials lines **739–757**.
- `docs/stage-2/STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` (C-CAM-01..08 exact transforms, per-render programmatic results, §5 deviations).
- `docs/stage-2/STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` (independent camera/projection/LOS verification, hashes, §5 unresolved issues).
- `docs/stage-2/STAGE_2B_CAMERA_CORRECTION_PLAN.md` (root causes, `C-P1-2`, `C-P2-1`, `C-P2-2` prior proposals).
- `docs/stage-2/STAGE_2_FINAL_ACCEPTANCE_REVIEW.md` (consolidated Stage 2 acceptance preparation, VQ-01..10).
- `docs/stage-2/STAGE_2_COMPLETE_VISUAL_REVIEW.md`, `docs/stage-2/STAGE_2_FINAL_INDEPENDENT_AUDIT.md`, `docs/stage-2/stage-2-blockout-report.md` (supporting context).

### 2.2 Fresh read-only checks performed

- Opened `blender/restaurant_stage2_blockout.blend` (SHA-256 `5285ecfd…`, unchanged) in headless Blender 4.5.10 LTS with `--background --factory-startup`; **no save, no render**.
- Extracted all 9 camera transforms (raw + evaluated `matrix_world` Euler for `TRACK_TO` cameras), lens, sensor, FOV, ortho scale, clip, shifts, constraints, aim/target, center-ray first occluder, `world_to_camera_view` projection of intended objects, and first-occluder classification at each intended-object center.
- Measured view occupancy using a **32 × 18 ray grid** (576 rays per camera) tallying first-hit object share and near-field (<4 m) obstruction share.
- Evaluated **18 candidate camera transforms in memory** (temporary camera objects linked and removed; scene never saved), checking intended-object framing, LOS blockers, center ray, and wall/furniture occupancy shares.
- Extracted scene lighting, world background, color-management settings, EEVEE settings, ceiling visibility, and all 17 material base colors.
- Recomputed PNG luminance statistics (mean, std, percentiles, `<40` and `>160` shares, RGB means) for all nine Stage 2C renders.
- Verified current `.blend` and `stage2_blockout.py` SHA-256 prefixes unchanged (`5285ECFD…`, `EABF0787…`) and `git status --short` still `?? blender/`, `?? docs/` (no commits/pushes).

---

## 3) Global camera, lighting, and exposure baseline (freshly verified)

### 3.1 All nine camera definitions (`stage2_blockout.py:635–651`)

`make_cam()` (`stage2_blockout.py:614–632`) creates a `PERSP` camera (default `lens=35`, `clip_end=200`, `sensor_width=36`) or `ORTHO` camera; `aim=` sets a static Euler via `to_track_quat('-Z','Y')`, otherwise `track=True` adds `TRACK_TO CAM_target_center` at `(12.5, 9.0, 1.6)`. Render resolution `1920×1080 @ 100%` (16:9).

| Camera | Location | Target / aim | Lens / projection | Evaluated rotation (XYZ°) | HFOV / VFOV° | Constraints | Center-ray first hit |
|---|---|---|---|---|---|---|---|
| `CAM_top_down` | `(12.5, 9.0, 35.0)` | straight down `(0,0,-1)` | ORTHO `ortho_scale 36.0` | `(0, 0, 0)` | n/a (36 × 20.25 m) | none | `floor_slab` @ 35.0 m |
| `CAM_front_south` | `(12.5, -20.0, 3.0)` | `(12.5, 0, 3)` | ORTHO `ortho_scale 30.0` | `(90, 0, 0)` | n/a (30 × 16.875 m) | none | `wall_ext_south` @ 20.0 m |
| `CAM_side_east` | `(45.0, 9.0, 3.0)` | `(25, 9, 3)` | ORTHO `ortho_scale 22.0` | `(90, 0, 90)` | n/a (22 × 12.375 m) | none | `wall_ext_east` @ 20.0 m |
| `CAM_perspective` | `(-10.0, -12.0, 26.0)` | `CAM_target_center (12.5, 9.0, 1.6)` | `35 mm` PERSP | `(51.593, 0, -46.9749)` | `54.43 / 32.27` | `TRACK_TO` | `floor_slab` @ 41.852 m |
| `CAM_iso_overview` | `(-8.0, -8.0, 26.0)` | `CAM_target_center (12.5, 9.0, 1.6)` | `35 mm` PERSP | `(47.5041, 0, -50.3322)` | `54.43 / 32.27` | `TRACK_TO` | `floor_slab` @ 38.488 m |
| `CAM_entrance` | `(8.0, 1.0, 2.2)` | static aim `(8.0, 8.0, 1.2)` | `24 mm` PERSP | `(81.8699, 0, 0)` | `73.74 / 45.75` | none | `int_z13_mid` @ 12.061 m |
| `CAM_main_dining` | `(8.5, 2.5, 2.4)` | `CAM_target_center (12.5, 9.0, 1.6)` | `28 mm` PERSP | `(84.0161, 0, -31.6075)` | `65.47 / 39.76` | `TRACK_TO` | `int_z5_mid` @ **2.881 m** |
| `CAM_private_dining` | `(23.8, 9.0, 2.4)` | static aim `(17.0, 9.0, 1.2)` | `24 mm` PERSP | `(79.992, 0, 90)` | `73.74 / 45.75` | none | `floor_slab` @ 13.810 m |
| `CAM_window_dining` | `(19.6, 5.0, 2.2)` | static aim `(19.6, 2.6, 0.9)` | `20 mm` PERSP | `(61.5571, 0, 180)` | `83.97 / 53.70` | none | `floor_slab` @ 4.619 m |

### 3.2 Lighting, exposure, and materials (`stage2_blockout.py:657–678, 739–757`)

| Item | Freshly verified setting |
|---|---|
| Render engine | `BLENDER_EEVEE_NEXT`, `1920×1080 @ 100%`, PNG, `film_transparent = False` |
| Color management | Display `sRGB`, view transform **AgX**, look `None`, **exposure `0.0`**, **gamma `1.0`**, `use_curve_mapping = False` — **identical for all nine renders** |
| World | `Background` color `(0.0509, 0.0509, 0.0509)`, strength `1.0` — dark ambient |
| `LIGHT_sun_blockout` | `SUN`, energy `2.5`, direction `(-0.55143, 0.61388, -0.56486)` (light travelling toward −X, +Y, −Z, i.e. from SE above), angle `0.526°` |
| `LIGHT_fill_main` | `AREA`, `250 W`, square size `6.0 m`, at `(8.5, 9.0, 5.5)`, direction `(0, 0, -1)` |
| `LIGHT_fill_private` | `AREA`, `180 W`, square size `4.0 m`, at `(21.0, 9.0, 5.5)`, direction `(0, 0, -1)` |
| `ceiling_slab_blockout` | `hide_render = True`, `hide_viewport = True` (not blocking light in renders) |
| Key blockout materials | floor `(0.45,0.45,0.46)`, ext wall `(0.62,0.58,0.55)`, int wall `(0.78,0.75,0.72)`, frame `(0.12,0.12,0.13)`, **window `frame_glass` `(0.35,0.50,0.58)` opaque**, table top `(0.42,0.28,0.18)`, chair `(0.25,0.22,0.20)`, screen `(0.50,0.60,0.65, α=0.5)`; all roughness `0.6`, metallic `0` |

**Key structural fact:** there are **only three lights** in the entire scene. No area/fill light is placed over the **window-dining zone** (`X = 15–25, Y = 0–5`). `LIGHT_fill_private` is centred at `Y = 9.0`, `6.4 m` north of `T09/T10` (`Y = 2.6`), with a 4 m square footprint reaching roughly `Y = 7–11`; `LIGHT_fill_main` is centred at `(8.5, 9.0, 5.5)`, over `10 m` away.

### 3.3 Render luminance comparison (fresh pixel statistics)

| Render | Mean | Std | Median | P95 | P99 | `<40` | `>160` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `CAM_top_down` | 82.56 | 40.02 | 59.0 | 156.1 | 166.1 | 6.5% | 3.0% |
| `CAM_front_south` | 74.26 | 33.29 | 59.0 | 148.4 | 148.5 | 0.0% | 0.0% |
| `CAM_side_east` | 78.67 | 35.22 | 59.0 | 143.4 | 143.7 | 0.0% | 0.0% |
| `CAM_perspective` | 76.82 | 36.45 | 59.0 | 154.1 | 173.3 | 1.5% | 3.2% |
| `CAM_iso_overview` | 79.70 | 38.13 | 59.0 | 158.1 | 174.1 | 2.0% | 4.0% |
| `CAM_entrance` | 112.41 | 50.92 | 127.1 | 176.4 | 185.1 | 2.2% | 15.5% |
| `CAM_main_dining` | 79.11 | 42.65 | 59.0 | 163.4 | 183.1 | 1.6% | 10.9% |
| `CAM_private_dining` | 132.37 | 43.49 | 151.4 | 173.4 | 176.4 | 1.4% | **41.9%** |
| **`CAM_window_dining`** | **55.06** | **17.24** | **53.2** | **74.1** | **142.4** | **11.1%** | **0.0%** |

`CAM_window_dining.png` is the **only view with no highlights above 160** and a P95 of just 74.1, whereas the two views with dedicated/nearby area fills (`CAM_private_dining`, `CAM_entrance`) have 41.9% and 15.5% of pixels above 160 under the **same global AgX / exposure 0.0**.

---

## 4) Per-camera investigation

### 4.1 `CAM_top_down` — provisional PASS

- **Position / target:** `(12.5, 9.0, 35.0)`, straight down `(0,0,-1)`, no constraint.
- **Lens / projection:** ORTHO `ortho_scale = 36.0` → 36.0 × 20.25 m coverage (X `-5.5..30.5`, Y `-1.125..19.125`).
- **Camera-to-target visibility:** center ray `floor_slab` @ 35.0 m; all 5 envelope targets (`floor_slab`, 4 exterior walls) in frame, `SELF`/clear.
- **Foreground obstruction:** none (35 m above roof plane; `ceiling_slab_blockout` hidden in render).
- **Intended vs visible:** all 8 bbox corners, 12/12 tables, 48/48 chairs, 6/6 D-INT-04 objects in frame and unoccluded; 0.20 m wall band ≈ 10.7 px.
- **Camera-only corrections:** none needed. Remains the authoritative complete-footprint/furniture evidence view.

### 4.2 `CAM_iso_overview` — provisional PASS

- **Position / target:** `(-8.0, -8.0, 26.0)`, `TRACK_TO CAM_target_center (12.5, 9.0, 1.6)`, evaluated rot `(47.5041, 0, -50.3322)`.
- **Lens / projection:** `35 mm` PERSP, HFOV `54.43°`, VFOV `32.27°`.
- **Camera-to-target visibility:** center ray `floor_slab` @ 38.488 m; 13/13 checked targets (floor + 12 tables) in frame, all `SELF`/visible.
- **Foreground obstruction:** none within 4 m; occupancy floor 11.63%, exterior walls ~13.7%, empty 50.87%.
- **Intended vs visible:** all 12 table centers visible; disclosed residuals are south footprint corner crop (`v -0.2724`) and 8 hard-blocked chairs + 1 D-INT-04 object behind approved 3.6 m interior partitions.
- **Camera-only corrections:** none required for provisional PASS. Widening lens/pulling back to remove the south corner crop would require a separate framing approval.

### 4.3 `CAM_perspective` — provisional PASS

- **Position / target:** `(-10.0, -12.0, 26.0)`, `TRACK_TO (12.5, 9.0, 1.6)`, evaluated rot `(51.593, 0, -46.9749)`.
- **Lens / projection:** `35 mm` PERSP, HFOV `54.43°`, VFOV `32.27°` (also `scene.camera`, active render camera).
- **Camera-to-target visibility:** center ray `floor_slab` @ 41.852 m; 13/13 floor + tables in frame.
- **Foreground obstruction:** none within 4 m; occupancy floor 7.99%, exterior walls ~15.45%, empty 57.81%.
- **Intended vs visible:** 9/12 table centers `SELF`; 3 hard blocked by approved interior partitions (`T01` by `int_z5_west`, `T04` by `int_z5_rec_left`, `T09` by `int_x15_south`); south corner crop `v -0.1564`.
- **Camera-only corrections:** none required for provisional PASS; same optional framing decision as `CAM_iso_overview`.

### 4.4 `CAM_front_south` — PARTIAL

- **Position / target:** `(12.5, -20.0, 3.0)` looking due north `(0,1,0)`, no constraint.
- **Lens / projection:** ORTHO `ortho_scale = 30.0` → 30 × 16.875 m; building bbox `u [0.0833, 0.9167]`, `v [0.3222, 0.5356]`.
- **Camera-to-target visibility:** center ray hits `wall_ext_south` @ 20.0 m — **expected** for a true orthographic elevation; 7/7 façade targets (`wall_ext_south`, `D-ENT-01_frame`, `W-01..04`, `W-08`) in frame, all `SELF`.
- **Foreground obstruction:** none (20 m from façade); grid wall 14.24%, frame boxes 4.16%, empty 81.94%.
- **Intended vs visible:** south façade with opening placement and 3.6 m height; **no** interior content (expected), openings read as **solid filled panels** because all `_frame` objects are solid boxes (`stage2_blockout.py:438–474`), and 0.20 m wall thickness is along the view axis and cannot be seen.
- **Possible camera-only corrections:** **none needed for elevation purpose.** Optional camera-only companion view (corner/cutaway detail, `C-P2-1`) or non-camera hollowing of `_frame` boxes (`C-P2-2`) require separate explicit approval.

### 4.5 `CAM_side_east` — PARTIAL

- **Position / target:** `(45.0, 9.0, 3.0)` looking due west `(-1,0,0)`, no constraint.
- **Lens / projection:** ORTHO `ortho_scale = 22.0` → 22 × 12.375 m; building bbox `u [0.0909, 0.9091]`, `v [0.2576, 0.5485]`.
- **Camera-to-target visibility:** center ray hits `wall_ext_east` @ 20.0 m (expected elevation); 5/5 façade targets (`wall_ext_east`, `D-EXT-02_frame`, `W-05..07_frame`) in frame, all `SELF`.
- **Foreground obstruction:** none; grid wall 17.36%, floor 4.51%, frame boxes 4.68%, empty 72.92%.
- **Intended vs visible:** east elevation with correct 18 m length and openings, limited identically to `CAM_front_south` by solid `_frame` boxes and perpendicular projection.
- **Possible camera-only corrections:** none needed for elevation purpose; same optional `C-P2-1`/`C-P2-2` decisions.

### 4.6 `CAM_entrance` — PARTIAL ("foreground wall dominates")

- **Position / target:** `(8.0, 1.0, 2.2)` → static aim `(8.0, 8.0, 1.2)`; no constraint; view direction `(0, 0.98995, -0.141421)`, rot `(81.8699, 0, 0)` (Stage 2C C-CAM-05 interior hall option).
- **Lens / projection:** `24 mm` PERSP, HFOV `73.74°`, VFOV `45.75°`.
- **Camera-to-target visibility:** center ray hits `int_z13_mid` at **12.061 m** (`(8.0, 12.94, 0.494)`); `D-ENT-01_frame` is **behind the camera** (UV `(0.5, 2.2666)`, out of frame; looking back would hit `reception_back_wall_panel` at 0.897 m).
- **Foreground obstruction (root cause of human PARTIAL):** the camera sits inside the reception zone at `Y = 1.0` looking through the 3 m `D-INT-01` opening at `Y = 5.0`, `X = 6.5..9.5`. The two 3.6 m high flanking partition slabs — `int_z5_rec_left` (`X 3.8..6.5`) and `int_z5_mid` (`X 9.5..11.8`) — occupy **22.92% + 22.92% = 45.84%** of the entire frame; with `int_z13_mid` (7.12%) and `wall_ext_north` (3.82%), **~56.8%** of the frame is vertical wall vs only 11.98% floor. This is the "foreground wall dominates" effect: a narrow dark tunnel with a small window into the main dining room, not a defect of `CAM_top_down`.
- **Intended vs visible:** `T04 [0.416, 0.391]`, `T05 [0.689, 0.391]`, `T07 [0.446, 0.491]`, `T08 [0.621, 0.491]` are all in frame with **no hard partition blockers** on their centers (first hits are their own nearby chairs: `chair_T04_02` @ 5.661 m, `chair_T05_01` @ 5.837 m, `chair_T07_02` @ 8.953 m, `chair_T08_01` @ 9.070 m). 7/12 tables in frame overall; 2 hard blocked by `int_z5_rec_left`; 8/48 chairs hard blocked.
- **Possible camera-only corrections:** move the camera forward into/just past the `D-INT-01` opening so the flanking Z=5 slabs fall outside the FOV (option `2D-C2` in §5: grid wall share drops to ≤9.72% for `int_z13_mid`, **0% near-field wall**), or widen/lift from the current position (less effective: 33.68% Z=5 walls + 18.06% X=5/X=11 walls). If the entrance door itself must be visible, only an elevated axial exterior option (`2D-C2-ALT`) works camera-only, at the cost of `wall_ext_south` occupying 28.82% and `T05` being hard blocked by `int_z5_mid`. A level eye-level straight-through door view cannot be achieved camera-only because `reception_back_wall_panel` and `reception_counter` stand behind `D-ENT-01` (approved geometry).

### 4.7 `CAM_main_dining` — FAIL ("significant foreground/right-side obstruction")

- **Position / target:** `(8.5, 2.5, 2.4)`, `TRACK_TO CAM_target_center (12.5, 9.0, 1.6)`, evaluated rot `(84.0161, 0, -31.6075)`, view direction `(0.521242, 0.847018, -0.104248)`.
- **Lens / projection:** `28 mm` PERSP, HFOV `65.47°`, VFOV `39.76°`.
- **Camera-to-target visibility:** center ray hits `int_z5_mid` at **2.881 m** (`(10.002, 4.94, 2.1)`) — the camera is south of the 3.6 m high `Z = 5` partition and aims diagonally NE into the corner with the `X = 11` front partition. It never reaches `CAM_target_center`.
- **Foreground obstruction (root cause of human FAIL):** `int_z5_mid` **32.64%** + `int_x11_front` **31.25%** = **63.89% of the frame** from two full-height walls **<4 m from the lens**; `wall_ext_north` another 8.16%; floor only 3.99%. This exactly matches "significant foreground/right-side obstruction". Both are **approved 3.6 m interior partitions**, so the only camera-only remedy is to relocate the camera **inside main dining north of `Z = 5`**.
- **Intended vs visible:** only 2/8 main-dining tables in frame (`T05 [0.2818, 0.1631]` `SELF` @ 5.079 m; `T08 [0.1800, 0.3495]` first-hit chair `chair_T08_01` @ 7.672 m). `T01/T02/T03/T06/T07` are out of frame and/or hard blocked by `int_z5_rec_left`; all 6 D-INT-04 screen objects are hard blocked by `int_x11_front`.
- **Possible camera-only corrections:** **YES** — remove `TRACK_TO` and relocate inside main dining north of `Z = 5` (the previously proposed but unapproved `C-P1-2`, plus a wider alternative, §5 `2D-C1` / `2D-C1-ALT`). In-memory evaluation: 6/8 main tables (`T03`–`T08`) in frame with **0 hard partition blockers** on table centers and **0% near-field wall (<4 m)**. `T01`/`T02` (west side, near restroom/Z5) cannot be captured together with `T03`–`T08` from a single eye-level interior position without partition occlusion; `CAM_top_down` remains authoritative for full 12-table coverage.

### 4.8 `CAM_private_dining` — PARTIAL ("composition feels cramped")

- **Position / target:** `(23.8, 9.0, 2.4)` → static aim `(17.0, 9.0, 1.2)`, no constraint; view direction `(-0.984784, 0, -0.173786)`, rot `(79.992, 0, 90)`.
- **Lens / projection:** `24 mm` PERSP, HFOV `73.74°`, VFOV `45.75°`.
- **Camera-to-target visibility:** center ray `floor_slab` @ 13.810 m **through the clear central pass-through bay**; 8/8 intended objects in frame, all `SELF`/clear (0 hard blockers): `T11 [0.2289, 0.1236]` @ 3.816 m, `T12 [0.8486, 0.1236]` @ 3.975 m, 4 posts at `u 0.3554..0.6446, v 0.4916` @ ~6.9–7.0 m, 2 panels at `u 0.4037/0.5963, v 0.4831` @ 6.974 m.
- **Foreground obstruction (root cause of human PARTIAL):** not a hard blocker, but **composition**: `T11`/`T12` and their chairs sit at v ≈ 0.124 (pressed against the bottom edge) and only 3.8–4.0 m from the lens, filling ~9% of the grid as near-field furniture; `int_x17_dining_south` 15.1% + `int_x17_dining_north` 15.1% + `int_x17_boh_south` 7.12% = **37.32% dark wall slabs**, leaving only 9.38% floor and 11.81% empty. The camera is also just **1.2 m from `wall_ext_east`** (interior face `X = 24.8`), so rear pullback is limited (but 0.4 m is still available at `X = 24.4`).
- **Intended vs visible:** intended private dining `T11`/`T12` + D-INT-04 Option A 4 posts + 2 fixed panels all visible; the 8 blocked main-dining tables behind the approved screen panels are expected from this side.
- **Possible camera-only corrections:** **YES** — widen lens and/or pull back toward the east wall to give more breathing room around the tables and screen (§5 `2D-C3` / `2D-C3-ALT`). `2D-C3` `(24.4, 9.0, 2.6)` → `(17.0, 9.0, 1.2)`, `18 mm`: still **8/8 intended, 0 hard blockers, center ray clear**, near-field wall drops to **0%**, wall slabs to ~18.75%, empty space rises to 23.96%. Three-quarter alternatives were also tested but each loses 1 outer post (`post_7.5` or `post_10.5`) to an `X = 17` partition, so they are inferior for D-INT-04 evidence.

### 4.9 `CAM_window_dining` — FAIL ("insufficient brightness and contrast")

- **Position / target:** `(19.6, 5.0, 2.2)` → static aim `(19.6, 2.6, 0.9)` (`T09` center), no constraint; view direction `(0, -0.879292, -0.476283)`, rot `(61.5571, 0, 180)`.
- **Lens / projection:** `20 mm` PERSP, HFOV `83.97°`, VFOV `53.70°` (widest of the nine).
- **Camera-to-target visibility:** center ray `floor_slab` @ 4.619 m; **4/4 intended objects in frame with 0 hard partition blockers**: `T09 [0.8555, 0.446]` @ 3.286 m, `T10 [0.1445, 0.446]` @ 3.286 m, `W-01_frame [0.8600, 0.9471]` @ 5.565 m, `W-02_frame [0.5372, 0.9471]` @ 4.801 m.
- **Foreground obstruction:** no hard wall obstruction; grid shows `wall_ext_south` 21.7%, floor 10.42%, `T09/T10_clearance` 9.03% each, chairs ~14.2%, `W-03_frame`/`W-01_frame` 6.25% each, and **0.0% empty/sky** — the entire 83.97° frame is filled with dim interior surfaces and solid opaque window boxes.
- **Intended vs visible:** correct objects are framed and unoccluded, but the image fails on **luminance and dynamic range** (mean 55.06, std 17.24, median 53.2, P95 74.1, 11.1% below 40, 0.0% above 160, 77.97% of pixels in one grey bin).
- **Is lighting or exposure responsible? — LIGHTING DISTRIBUTION (primary) + OPAQUE WINDOW PLACEHOLDERS; NOT global exposure or camera transform.**
  1. **Exposure / color management is global and neutral:** AgX, look `None`, `exposure = 0.0`, `gamma = 1.0`, no curve mapping — identical for all nine renders. Under the exact same settings, `CAM_private_dining` averages 132.37 (41.9% >160) and `CAM_entrance` 112.41 (15.5% >160). Raising global exposure would over-brighten those and other views; it is **not** a camera-specific or recommended fix.
  2. **No area fill light exists over window dining:** `LIGHT_fill_main` (250 W, 6 m) is at `(8.5, 9.0, 5.5)` and `LIGHT_fill_private` (180 W, 4 m) is at `(21.0, 9.0, 5.5)`, `6.4 m` north of `T09/T10`; their downward cones do not cover `Y = 2.6`. The zone relies on dark world ambient (`0.0509`, strength 1.0) and grazing sunlight.
  3. **Direct daylight is blocked:** `LIGHT_sun_blockout` travels toward `(-0.551, +0.614, -0.565)` (from SE above), so the 3.6 m high `wall_ext_south` (`Y = 0..0.2`) and the **solid opaque** `W-01/W-02/W-03_frame` boxes (`MAT_frame_glass_blockout` base `(0.35,0.50,0.58)`, `α = 1.0`) block sun from entering; `ceiling_slab_blockout` is hidden in render and is not the cause.
  4. **No bright surfaces in the 20 mm FOV:** 0.0% sky/exterior; all visible surfaces are mid/dark blockout materials (floor 0.45, chairs 0.25, table tops 0.42/0.28/0.18, dark frames 0.12). Hence a flat `[32,64)` histogram and no highlights.
- **Possible camera-only corrections:** camera reframing **cannot create light**. Tested composition alternatives (`higher_inner_corner`, `three_quarter_plan`, §5) preserve 4/4 intended targets with 0 hard blockers but still show ~17.5–21.5% `wall_ext_south` and predominantly dark floor/chairs; **none is claimed to fix brightness/contrast** (no renders were generated to test them). A real fix requires **separate explicit approval** for localized lighting (e.g. a fill `AREA` over `(19.6, 2.6, 5.5)`) and/or hollowing `W-01/W-02_frame` to admit daylight — both **non-camera changes**.

---

## 5) Proposed correction plan — **NOT IMPLEMENTED, AWAITING EXPLICIT APPROVAL**

All transforms below are **proposed only**. They were evaluated **in memory only** in read-only Blender; no `.blend`, script, render, light, material, or geometry was modified. "Explicit rotation" means remove `TRACK_TO` and set a static Euler via `make_cam(..., aim=...)` in `blender/scripts/stage2_blockout.py:605–652`; cameras retaining `TRACK_TO` keep the constraint.

### 5.1 Camera-only options (geometry, lighting, materials, and exposure unchanged)

| ID | Camera / priority | Proposed location (m) | Proposed aim / target (m) | Lens / projection | Rotation XYZ° (static) or constraint | Predicted programmatic effect (in-memory) | Addresses |
|---|---|---|---|---|---|---|---|
| **2D-C1** (primary) | `CAM_main_dining` · **P0** (FAIL) | `(2.5, 6.2, 2.8)` | `(7.2, 9.0, 0.9)` | `20 mm` PERSP | static `(70.8481, 0, -59.2158)`; remove `TRACK_TO` | 6/8 main tables (`T03`–`T08`) in frame, **0 hard blockers**, 0% near-field wall; `int_z13_mid` 13.72% background wall. (= previously proposed `C-P1-2`) | Foreground/right-side wall obstruction |
| **2D-C1-ALT** | `CAM_main_dining` · alt | `(2.4, 6.0, 2.7)` | `(8.0, 9.5, 0.9)` | `18 mm` PERSP | static `(74.7532, 0, -57.9946)`; remove `TRACK_TO` | Same 6/8 tables, 0 hard blockers, 0% near-field wall, 16.67% empty (marginally less tight), slightly wider distortion | Alternative if 2D-C1 feels tight |
| **2D-C2** (primary) | `CAM_entrance` · **P0** (PARTIAL) | `(8.0, 4.5, 2.4)` | `(8.0, 10.5, 1.0)` | `20 mm` PERSP | static `(76.8660, 0, 0)`; already no constraint | 4/4 intended tables in frame, 0 hard partition blockers; **0% near-field wall (<4 m)**; flanking Z=5 slabs (45.84%) disappear entirely; remaining wall shares `int_z13_mid` 9.72%, `int_z13_west` 6.77%, `wall_ext_north` 5.03%; `D-ENT-01` remains behind camera | Foreground wall dominates |
| **2D-C2-ALT** | `CAM_entrance` · alt (door visible) | `(8.0, -6.0, 8.0)` | `(8.0, 8.0, 0.8)` | `26 mm` PERSP | static `(62.7839, 0, 0)`; no constraint | 5/5 intended (`D-ENT-01_frame` + 4 tables) in frame; `wall_ext_south` 28.82%; `T05` hard blocked by `int_z5_mid`; `center = None` | Only if the entrance opening must appear |
| **2D-C3** (primary) | `CAM_private_dining` · **P1** (PARTIAL) | `(24.4, 9.0, 2.6)` | `(17.0, 9.0, 1.2)` | `18 mm` PERSP | static `(79.2869, 0, 90)`; already no constraint | Still **8/8 intended, 0 hard blockers, center ray clear**; near-field wall 0%; wall slabs 37.32% → ~18.75%; empty 11.81% → 23.96%; camera 0.4 m from `wall_ext_east` interior face | Cramped composition |
| **2D-C3-ALT** | `CAM_private_dining` · conservative alt | `(23.8, 9.0, 2.6)` | `(17.0, 9.0, 1.5)` | `22 mm` PERSP | static `(80.8112, 0, 90)`; no constraint | 8/8, 0 hard, center clear; near-field furniture ~3.5%; empty 20.14%; only lens 24→22 mm and +0.2 m height | Less aggressive composition change |
| **2D-C4-COMP** ⚠️ | `CAM_window_dining` · **composition only — NOT a brightness fix** | `(23.8, 4.8, 2.8)` *(or `(23.5, 4.5, 2.2)`)* | `(19.3, 2.0, 0.9)` *(or `(19.0, 2.6, 0.9)`)* | `20 mm` *(or `22 mm`)* PERSP | static `(70.2777, 0, 121.8908)` *(or `(75.0968, 0, 112.8906)`)* | 4/4 intended, 0 hard blockers; elevated view reduces near-field chair dominance, but wall_ext_south still 21.53% *(17.53%)*; **no render-tested brightness gain claimed** | Framing diversity only; **does not solve FAIL** |
| **2D-C5** | `CAM_front_south`, `CAM_side_east` | *(unchanged)* | *(unchanged)* | ORTHO `30.0` / `22.0` | unchanged | Correct required elevations; PARTIAL is from solid `_frame` boxes and no depth evidence | No camera change justified |
| **2D-C6** | `CAM_top_down`, `CAM_iso_overview`, `CAM_perspective` | *(unchanged)* | *(unchanged)* | unchanged | unchanged | Human provisional PASS; keep as-is | No change justified |

### 5.2 Non-camera actions needed for the two genuine FAIL/PARTIAL root causes (separate approval required)

| ID | Affected | Proposed action (NOT executed) | Category | Why camera-only cannot solve it |
|---|---|---|---|---|
| **2D-N1** | `CAM_window_dining` **FAIL** | Add a localized fill `AREA` light over the window-dining zone, e.g. at `(19.6, 2.6, 5.5)`, ~150–250 W, size `4–6 m`, pointing down (`rotation (0,0,0)`), leaving all other lights and global `exposure = 0.0` unchanged; **or** adjust `LIGHT_fill_private` position/extent to cover `Y ≈ 2.6` | **Lighting change** (`stage2_blockout.py:657–678`) | Global exposure is already neutral (AgX, 0.0); no light reaches window dining and 0% of the FOV sees sky or bright surfaces. Requires render + pixel re-verification after approval |
| **2D-N2** | `CAM_window_dining`, `CAM_front_south`, `CAM_side_east`, `CAM_entrance` | Convert solid `_frame` boxes (minimum `W-01_frame`, `W-02_frame`, `D-ENT-01_frame`) into hollow 4-member perimeter frames (= prior `C-P2-2`) | **Geometry change** (`stage2_blockout.py:438–474`) | Solid opaque `MAT_frame_glass_blockout` boxes block daylight and make openings read as filled panels; camera-only cannot see through them |
| **2D-N3** | `CAM_front_south`, `CAM_side_east` (0.20 m wall evidence), `CAM_entrance` | Optional corner/cutaway detail camera or render-time `hide_render` of `wall_ext_*` only (= prior `C-P2-1`) | Camera/render-visibility + separate approval | Elevation projection cannot show 0.20 m wall depth; `CAM_top_down` currently provides the only direct visual wall-band signal |
| **2D-N4** | All nine | **Full-resolution human visual inspection** of `docs/stage-2/renders_stage2c/` (and of any newly approved renders) | Human review | §1 verdicts are preliminary contact-sheet assessments only |

**Important scope notes:**
- `2D-C1` corresponds to `C-P1-2` from `STAGE_2B_CAMERA_CORRECTION_PLAN.md`, which was **not** in the approved Stage 2C `C-CAM-01..08` set. It now has an explicit human FAIL on `CAM_main_dining.png`, so it is presented for a fresh approval decision.
- `2D-C2` and `2D-C3` are **new** proposals derived from the contact-sheet findings ("foreground wall dominates", "composition feels cramped") and verified in memory against the current scene.
- `2D-N1` and `2D-N2` are **not camera-only**; they must not be bundled into a camera-only authorization. Lighting/exposure changes affect all nine renders and would require re-rendering and human visual re-review.
- If any plan is approved, preserve all prior evidence/backups (`docs/stage-2/renders/`, `renders_corrected/`, `renders_stage2c/`, `corrected_evidence/`, `stage2c_evidence/`, all `.blend` backups) and write any new renders to a new directory (e.g. `docs/stage-2/renders_stage2d/`).

---

## 6) Restrictions honored and approval gate

- **READ ONLY:** no `.blend` modified or saved; no camera transforms, lighting, exposure, materials, geometry, walls, doors, furniture, or `_frame` markers changed; no renders regenerated; no application code, database, backend, or deployment changed; no commits or pushes; no Stage 3 work started.
- **Unchanged hashes confirmed:** `blender/restaurant_stage2_blockout.blend` `5285ECFD…`; `blender/scripts/stage2_blockout.py` `EABF0787…`; `git status --short` = `?? blender/`, `?? docs/`.
- **Only this report was created inside the project.** Temporary investigation scripts and JSON outputs were written solely to `C:\Users\Karmjit.S.G\AppData\Local\Temp\opencode\stage2_final_acceptance\` (outside the project).
- **Gates:** Stage 2 final approval: **PENDING HUMAN APPROVAL — NOT GRANTED** · Stage 3: **NOT AUTHORIZED — NOT STARTED**. Building-code, accessibility, fire, egress, and structural compliance remain **NOT TESTED** and must not be assumed.

**Stopped after producing this report. Awaiting explicit human approval of any proposed correction plan (and of full-resolution visual review) before any implementation.**
