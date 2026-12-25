# Stage 2 — Complete 9-Render AI-Assisted Visual Review (READ-ONLY)

**Project:** `E:\cafe 3d booking application`  
**Date:** 2026-12-23  
**Label:** **AI-assisted visual review** — **NOT human inspection**  
**Location reviewed:** `docs/stage-2/renders_corrected/` (all 9 PNG files)  
**Final status:** Stage 2 approval: **PENDING HUMAN APPROVAL** · Stage 3: **NOT AUTHORIZED**

> **Critical transparency note:** This AI session's model **does not support image input**. Nine local `read` attempts on the PNGs returned `this model does not support image input`. Therefore **direct visual observation of every render is NOT TESTED**, and no human or AI "visual appearance" judgment is claimed. Every status below is an **AI-assisted programmatic review** derived from local image pixels (numpy/PIL), read-only Blender camera projection (`world_to_camera_view`), line-of-sight raycasts against the corrected `.blend`, and differential comparison with the original `docs/stage-2/renders/`. Human visual sign-off remains required.

---

## 1) Rules honored

- All nine PNGs located and analyzed locally; **no file modified, regenerated, overwritten, or deleted** (only this report created).
- Corrected `.blend` opened read-only in headless Blender 4.5.10 LTS for camera projection/visibility; **no save**.
- No scripts, scene, booking application, database, backend, or deployment modified; no commits; Stage 3 not started; no approval granted.

---

## 2) Methodology — visual observations vs programmatic verification

| Dimension | Method | Status |
|---|---|---|
| Direct visual observation (appearance, artistic quality, lighting aesthetics, screen glass look, true occlusion by eye) | Local image read attempt on all 9 PNGs | **NOT TESTED** (model has no image input) |
| File identity / integrity | PNG signature, exact resolution, byte size, SHA-256, vs original `renders/` | Programmatic **PASS** (9/9 valid 1920×1080 PNGs, all hashes differ from originals) |
| Pixel content / exposure / framing signature | Luminance mean/stddev/percentiles/entropy, saturation, RGB quantized color shares, edge density, blue−red cast | Programmatic analysis |
| Regression / correction visibility | Per-pixel abs difference vs original (`>2`, `>10`, max channel diff, diff bounding box, quadrant means, region-of-interest diffs at projected coordinates) | Programmatic analysis |
| Camera framing & geometry visibility | For every camera: project all 12 table centers, 48 chair centers, 6 D-INT-04 post/panel centers, 2 clearance markers; raycast camera→target to name exact first occluder; center-ray check; cross-check camera `TRACK_TO` constraints and materials in `stage2_blockout.py` | Programmatic analysis |

Evidence generated in temp workspace (outside project): `stage2_render_pixel_analysis.json`, `stage2_camera_visibility.json`.

---

## 3) Summary matrix — all nine renders

Direct visual observation is **NOT TESTED** for every row (no image input). Status column = **AI-assisted programmatic review**.

| # | Exact filename | Resolution | Bytes / SHA-256 (prefix) | Direct visual observation | AI-assisted programmatic status | Key evidence |
|---:|---|---|---:|---|---|---|
| 1 | `CAM_top_down.png` | 1920×1080 | 2,050,593 / `165ba37c2144` | **NOT TESTED** | **PASS** (plus framing caveat) | 12/12 tables, 48/48 chairs, 6/6 screen objects in frame & unoccluded; diff 11.275% >10; central panel removal localized at X=17, Y≈8.5–9.5 |
| 2 | `CAM_front_south.png` | 1920×1080 | 1,317,813 / `fe038a5c5d22` | **NOT TESTED** | **PARTIAL** | Valid exterior elevation; diff 1.026% >10 localized at D-ENT-01 region `[602,578,735,737]`; 0/12 tables and 0/48 chairs visible (solid wall) |
| 3 | `CAM_side_east.png` | 1920×1080 | 1,395,400 / `7a5b99112b63` | **NOT TESTED** | **PARTIAL** | Valid exterior elevation; diff 0.958% >10 along lower east wall `[165,592,1753,801]`; 0/12 tables and 0/48 chairs visible (solid wall) |
| 4 | `CAM_perspective.png` | 1920×1080 | 1,801,216 / `df13041b2d4b` | **NOT TESTED** | **PARTIAL** | Center ray clear; 12/12 tables & 48/48 chairs in frame but only 5 tables, 14 chairs, 5/6 screen objects unoccluded; diff 3.846% >10 |
| 5 | `CAM_iso_overview.png` | 1920×1080 | 1,941,401 / `281fe096aee1` | **NOT TESTED** | **PARTIAL** | Center ray clear; 12/12 tables & 48/48 chairs in frame; 8 tables, 30 chairs, 5/6 screen objects unoccluded; diff 6.488% >10 |
| 6 | `CAM_entrance.png` | 1920×1080 | 1,787,204 / `96e34d77c956` | **NOT TESTED** | **PARTIAL** (severe occlusion) | Center ray hits `W-08_frame` at 6.25 m; **0/9** in-frame tables, **0/37** chairs, **0/6** screen objects unoccluded; diff 17.458% >10 |
| 7 | `CAM_main_dining.png` | 1920×1080 | 2,259,817 / `1f159bf8e432` | **NOT TESTED** | **PARTIAL** (severe occlusion) | Center ray hits `int_z5_mid` at 2.885 m; 3 tables in frame (1 clear), 14 chairs (2 clear), all 6 screen objects occluded by `int_x11_front`; diff 7.655% >10 |
| 8 | `CAM_private_dining.png` | 1920×1080 | 2,029,276 / `1530d61e2c87` | **NOT TESTED** | **FAIL** (framing/purpose only; file valid) | **0/6** D-INT-04 screen objects and **0/2** private-dining tables (`T11`/`T12`) in frame; shows main-dining `T06`/`T07`/`T08` instead; diff 14.646% >10 |
| 9 | `CAM_window_dining.png` | 1920×1080 | 1,990,339 / `3d8c480824eb` | **NOT TESTED** | **FAIL** (evidence value; pre-existing framing) | Pixel-near-identical to original (max channel diff **2/255**, **0.0%** pixels differ >10); center ray hits `W-02_frame` at 1.821 m; **0/9** tables, **0/32** chairs, **0/6** screen objects unoccluded |

Full SHA-256 strings and per-image statistics are in Section 11 and temp evidence JSONs.

---

## 4) Individual render reviews

### 4.1 `CAM_top_down.png` — PASS (programmatic; visual NOT TESTED)
- **Exact filename / resolution:** `CAM_top_down.png`, 1920×1080, 2,050,593 bytes, SHA-256 `165ba37c214471ce025e6b435d2674d67c35f6b61c5780a0db4b2e3f699a5d99`.
- **Camera:** orthographic at (12.5, 9.0, 35.0), `ortho_scale = 28`, looking straight down; `ceiling_slab_blockout` hidden in render.
- **Framing, lighting, geometry visibility:** Luminance mean 95.17 / std 43.68, entropy 4.79 bits, edge density 0.0082/0.0042, saturation 1.54–2.01 (monochrome blockout palette). Center ray unobstructed (floor at 33.5 m). **All 12 tables, all 48 chairs, and all 6 D-INT-04 posts/panels are in frame and unoccluded by any object** — the only render with complete furniture visibility.
- **Walls, doors, openings:** Internal zone partitions and D-INT-04 screen posts/panels project cleanly. **Framing caveat:** at 16:9 with `ortho_scale = 28`, vertical coverage is 28×1080/1920 = **15.75 m** (Y ≈ 1.125..16.875), so the south exterior wall (Y 0..0.2) and north exterior wall (Y 17.8..18.0) are **cropped out**; C1 wall thickness cannot be assessed in this view.
- **D-INT-04 central passage evidence (pixel-localized):** At projected screen line X=17 (px 1269), the difference vs original render peaks exactly in the central bay Y≈8.5–9.5 (py 506–574: mean ROI diff 5.0–35.3, max 78–94), while at the retained panel centers Y=8.0 and Y=10.0 and posts Y=7.5/10.5 the ROI mean diff is **0.0–0.1 (max ≤1)**. This quantitatively localizes removal of the middle panel `_2` and retention of `_1`, `_3`, and all four posts.
- **Furniture, circulation, overlaps:** All 12 table centers (T01–T12) and 48 chair centers visible; no unexpected occlusion; the 6 visual wire clearance-marker overlaps documented in `clearance-analysis.json` are non-rendered (`hide_render = True`) so they cannot appear as visual overlaps in this PNG. World-space chair–chair/chair–wall/chair–table overlaps = 0.
- **Status evidence:** **PASS** (programmatic); **NOT TESTED** for direct visual observation.

### 4.2 `CAM_front_south.png` — PARTIAL (programmatic; visual NOT TESTED)
- **Exact filename / resolution:** `CAM_front_south.png`, 1920×1080, 1,317,813 bytes, SHA-256 `fe038a5c5d22ea7c82010140d10b39de73f98a568ac64b73055fee3b1e55e2f3`.
- **Camera:** orthographic at (12.5, −20.0, 3.0), `ortho_scale = 30`, facing north (+Y).
- **Framing, lighting, geometry visibility:** Luminance mean 74.26 / std 33.29, entropy 1.08 bits (81.06% dark bin `[32,32,32]`, 14.56% light bin `[128,128,128]`); center ray hits `wall_ext_south` at 20.03 m. Expected exterior elevation; no clipping at frame edges.
- **Walls, doors, openings:** All 12 tables, 48 chairs, and 6 screen objects are in frame in projection but occluded by the solid exterior wall (expected for an exterior elevation). Only **1.026%** of pixels differ from the original by >10, localized to `[602,578,735,737]`, which maps to X≈7.4..9.6, Z≈2.4..−0.08 — the `D-ENT-01` entrance opening lower region (ROI diff 55.2 at X=8.0). Consistent with the corrected south wall/entrance geometry; wall *thickness* (0.20 m) is not directly measurable from an exterior face view.
- **Status evidence:** **PARTIAL** — valid changed exterior evidence, but does not expose interior or wall thickness; direct visual observation **NOT TESTED**.

### 4.3 `CAM_side_east.png` — PARTIAL (programmatic; visual NOT TESTED)
- **Exact filename / resolution:** `CAM_side_east.png`, 1920×1080, 1,395,400 bytes, SHA-256 `7a5b99112b638da46ce929f67d8ebe6409d9815a1eb7e5e2d1baa7f95e064c8e`.
- **Camera:** orthographic at (45.0, 9.0, 3.0), `ortho_scale = 22`, facing west (−X).
- **Framing, lighting, geometry visibility:** Luminance mean 78.67 / std 35.22, entropy 1.15 bits (74.73% dark bin, 20.08% light bin); center ray hits `wall_ext_east` at 20.02 m. Expected exterior elevation; no clipping.
- **Walls, doors, openings:** All interior furniture and screen objects in projection occluded by `wall_ext_east`. **0.958%** of pixels differ >10, in bbox `[165,592,1753,801]` (low elevation along the long east wall), consistent with lower-wall/opening boundary changes; wall thickness not directly visible from exterior face.
- **Status evidence:** **PARTIAL** — valid changed elevation evidence, no interior or thickness visibility; direct visual observation **NOT TESTED**.

### 4.4 `CAM_perspective.png` — PARTIAL (programmatic; visual NOT TESTED)
- **Exact filename / resolution:** `CAM_perspective.png`, 1920×1080, 1,801,216 bytes, SHA-256 `df13041b2d4b195bf1c8bf3c4f9f6306ec9c0d30b46a410ccf25ae14987609ff`.
- **Camera:** perspective at (−10.0, −12.0, 16.0), 35 mm, `TRACK_TO` `CAM_target_center` (12.5, 9.0, 1.6); center ray unobstructed (`floor_slab` at 37.76 m).
- **Framing, lighting, geometry visibility:** Luminance mean 79.31 / std 39.36, entropy 3.11 bits, edge density 0.0084/0.0086; diff 3.846% >10 in bbox `[142,145,1849,969]` — changes spread across the building footprint, consistent with furniture/wall corrections. No frame-edge clipping of the building.
- **Walls, doors, openings, furniture, screens:** All 12 tables and 48 chairs are inside the frame, but exterior walls and interior partitions occlude **7 of 12 table centers** (`T01`,`T02` by `wall_ext_west`; `T09`,`T10` by `wall_ext_south`; `T03`,`T04` by restroom Z3.9 partitions; `T11` by `int_x15_north`) and **34 of 48 chair centers**. 5/6 D-INT-04 objects unoccluded; `D-INT-04_post_7.5` occluded by `int_x17_dining_south`. Only 5 tables, 14 chairs, 5 screen objects are directly visible.
- **Circulation:** No visual circulation simulation; chair gaps are verified geometrically (see `clearance-analysis.json`), not by this render.
- **Status evidence:** **PARTIAL** — useful overview with substantial exterior/partition occlusion; direct visual observation **NOT TESTED**.

### 4.5 `CAM_iso_overview.png` — PARTIAL (programmatic; visual NOT TESTED)
- **Exact filename / resolution:** `CAM_iso_overview.png`, 1920×1080, 1,941,401 bytes, SHA-256 `281fe096aee17f3c739e1bcf09958a23a6db78fb9575849c214fc42aa3a7ddfa`.
- **Camera:** perspective at (−8.0, −8.0, 18.0), 35 mm, `TRACK_TO` center; center ray unobstructed (`floor_slab` at 34.33 m).
- **Framing, lighting, geometry visibility:** Luminance mean 83.86 / std 41.27, entropy 3.71 bits, highest edge density (0.0109/0.0100); diff 6.488% >10 across `[32,9,1851,1068]`, spread over the full building.
- **Walls, doors, openings, furniture, screens:** All 12 tables and 48 chairs in frame; **8 tables and 30 chairs unoccluded** (4 tables/18 chairs occluded by Z5 partitions, `int_x5_front`, `wall_ext_south`, `int_x17_dining_south`, restroom partitions, and two chair-on-chair occlusions). 5/6 D-INT-04 objects unoccluded (`D-INT-04_post_7.5` occluded by `int_x17_dining_south`).
- **Status evidence:** **PARTIAL** — best perspective view of the corrected scene, but not all furniture visible; direct visual observation **NOT TESTED**.

### 4.6 `CAM_entrance.png` — PARTIAL (severe occlusion; programmatic; visual NOT TESTED)
- **Exact filename / resolution:** `CAM_entrance.png`, 1920×1080, 1,787,204 bytes, SHA-256 `96e34d77c956b071ce8de464da4e61d2d7f6fbe520c8a1f9d7902f91d903296b`.
- **Camera:** perspective at (8.0, −6.0, 2.2), 28 mm, `TRACK_TO` center (12.5, 9.0, 1.6) — points obliquely across the building rather than through `D-ENT-01` (X=7..9). Center ray hits **solid `W-08_frame`** at 6.25 m.
- **Framing, lighting, geometry visibility:** Luminance mean 119.01 / std 39.09, entropy 2.56 bits, two flat dominant bands (57.89% `[128,128,128]`, 17.83% `[32,32,32]`, 16.32% `[64,64,64]`, 7.74% teal `[96,128,128]`) — consistent with large flat placeholder surfaces dominating the frame. Diff 17.458% >10 in `[198,427,841,1079]` (bottom-left); ROI diffs of 76.7–77.9 at projected T04/T05/T07/T08 centers (100% pixels >10) reflect solid-frame/wall darkness change rather than visible furniture.
- **Occlusion:** Of 9 tables and 37 chairs in frame, **0 tables and 0 chairs are unoccluded**: 5 tables/22 chairs blocked by `wall_ext_south`, 4 tables/15 chairs blocked by solid `D-ENT-01_frame`; all 6 D-INT-04 objects blocked by `wall_ext_south`. No view through the entrance or into dining zones.
- **Comparison to approved requirements:** Approved Stage 2 corrections are geometrically correct (audit F-01..F-26 PASS), but this supplementary camera fails to show entrance circulation, door opening, or furniture.
- **Status evidence:** **PARTIAL** (render valid and changed, but severe occlusion defeats its purpose); direct visual observation **NOT TESTED**.

### 4.7 `CAM_main_dining.png` — PARTIAL (severe occlusion; programmatic; visual NOT TESTED)
- **Exact filename / resolution:** `CAM_main_dining.png`, 2,259,817 bytes, 1920×1080, SHA-256 `1f159bf8e4323b8470f08472e2f4a63ab34717343676044220dfc73d09fabe47`.
- **Camera:** perspective at (8.5, 2.5, 2.4), 28 mm, `TRACK_TO` center (12.5, 9.0, 1.6). Camera sits **south of the Z=5 partition**; center ray hits solid `int_z5_mid` at **2.885 m**.
- **Framing, lighting, geometry visibility:** Luminance mean 79.11 / std 42.65, entropy 3.76 bits; diff 7.655% >10 concentrated in bbox `[42,1,1179,1079]` with bottom-left quadrant mean diff 20.72, consistent with repositioned main-dining furniture from the parenting fix.
- **Occlusion:** 3/12 tables in frame (`T05` clear; `T08` center occluded by `chair_T08_01`; `T12` by `int_x11_front`); 14/48 chairs in frame, only **2 unoccluded** (`int_x11_front` blocks 7, `table_T05` 2, others by partitions/chairs); **all 6 D-INT-04 screen objects in frame but 100% occluded by `int_x11_front`**. Main-dining zone (T01–T08, Y=7.2/10.8) is mostly hidden by Z5/Z3.9 partitions and the Z10–11 partition.
- **Status evidence:** **PARTIAL**; direct visual observation **NOT TESTED**.

### 4.8 `CAM_private_dining.png` — FAIL (framing/purpose only; programmatic; visual NOT TESTED)
- **Exact filename / resolution:** `CAM_private_dining.png`, 1920×1080, 2,029,276 bytes, SHA-256 `1530d61e2c873eaf588bffb4ceab5213ebce60f2cddcc69608fe17e64dec43ec`.
- **Camera:** perspective at (14.5, 6.0, 2.4), 28 mm, `TRACK_TO` center (12.5, 9.0, 1.6). Camera is located inside **main dining** (X=14.5 < 17) and aimed northwest toward building center, **away from both the private dining zone and D-INT-04**.
- **Framing & content:** Projected centers show **`T11` at UV (−2.327, 2.253)** and **`T12` at UV (6.779, −1.668)** — both far outside frame; **0/2 private dining tables visible**. **0/6 D-INT-04 post/panel centers in frame** (`screen_panel_3` at UV (2.036, −0.039), `post_10.5` at (1.884, 0.119), all others further off-frame). Instead, `T06`, `T07`, `T08` (main dining) are in frame and unoccluded, with 12 chair centers in frame (7 unoccluded, 5 occluded by other chairs/`table_T08`). Center ray unobstructed (`floor_slab`/floor at 3.716 m).
- **Pixel evidence:** Luminance mean 133.93 / std 39.82, entropy 4.57 bits; diff 14.646% >10 across `[0,117,1919,1079]`, bottom-left quadrant mean diff 26.0, consistent with main-dining chair/table positions shifting due to the parenting fix.
- **Comparison to approved requirements:** Approved geometry and screen Option A are correct in the `.blend`, but this named supplementary view provides **no evidence of private dining (T11/T12) or the D-INT-04 central passage**, and its previous description in `STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` as "Supplementary (D-INT-04)" is not supported by projection evidence.
- **Status evidence:** **FAIL** for intended supplementary framing/evidence purpose (file itself is valid, non-blank and changed; **not a geometry defect**); direct visual observation **NOT TESTED**.

### 4.9 `CAM_window_dining.png` — FAIL (evidence value; pre-existing framing; programmatic; visual NOT TESTED)
- **Exact filename / resolution:** `CAM_window_dining.png`, 1920×1080, 1,990,339 bytes, SHA-256 `3d8c480824eb8ef830a25e4dbc7f7cf6d3ed108d21ef482cd5b8d44d5c1925b9`.
- **Pixel identity to original:** SHA-256 differs (`9b2af82a366d` → `3d8c480824eb`) but **maximum per-channel difference is 2/255**, **0.000%** of pixels differ by >2 (0.0% >10), quadrant mean differences all 0.0, mean RGB (126.9, 140.6, 146.1) and stddev (10.7, 2.6, 1.6) identical to original `docs/stage-2/renders/CAM_window_dining.png`. It is **visually equivalent to the original render** and shows none of the Stage 2 corrections.
- **Camera & cause:** Perspective at (20.0, −1.5, 2.2), 28 mm, `TRACK_TO` center, located **0.7 m outside the south exterior wall** (Y=0). Center ray hits solid **`W-02_frame` at 1.821 m**; 81.05% of pixels fall in the bluish bin `[96,128,128]`, 18.95% in `[128,128,128]`; saturation mean 21.3 (all other renders ≤5.3), blue−red mean +19.18, luminance stddev 4.04, edge density 0.0001/0.0000 — consistent with a near-uniform close-up of `MAT_frame_glass_blockout` (0.35, 0.50, 0.58) assigned to solid placeholder window-frame boxes.
- **Occlusion:** 9 tables and 32 chairs in frame; **0 tables, 0 chairs, 0/6 screen objects unoccluded** (`W-02_frame` blocks 3 tables/11 chairs/all screens; `W-01_frame` 2 tables/6 chairs; `wall_ext_south` 4 tables/15 chairs). Window dining tables `T09`/`T10` are not visible (`T09` center blocked by `W-02_frame`, `T10` outside frame).
- **Status evidence:** **FAIL** as corrected-scene visual evidence (pre-existing camera placement defect, not a regression introduced by the corrections); direct visual observation **NOT TESTED**.

---

## 5) Special attention items

### 5.1 `CAM_window_dining.png` pixel-identical to original
Confirmed: max channel diff 2/255, 0.0% pixels differ >10, identical mean/stddev to original; attributable to camera placement 0.7 m outside south wall looking into solid `W-02_frame` (1.821 m). It cannot validate C1, C2, C3, or furniture corrections.

### 5.2 Entrance, main dining, and private dining camera occlusions
- `CAM_entrance`: 0/9 tables, 0/37 chairs, 0/6 screens unoccluded (`wall_ext_south`, solid `D-ENT-01_frame`, `W-08_frame`).
- `CAM_main_dining`: 1/3 in-frame tables clear, 2/14 chairs clear, 0/6 screens clear (`int_z5_mid`, `int_x11_front`).
- `CAM_private_dining`: aimed away from private dining and D-INT-04 (`TRACK_TO` building center); shows main dining T06/T07/T08 instead.
- Root cause in `blender/scripts/stage2_blockout.py` lines 605–649: **all four supplementary interior cameras share `TRACK_TO CAM_target_center` (12.5, 9.0, 1.6)** and are not aimed at their named zones; door/window `_frame` objects are **solid boxes filling their openings** (`MAT_frame_blockout` / `MAT_frame_glass_blockout`), causing occlusion in raycasts.

### 5.3 Visibility of the D-INT-04 central passage
- **Programmatic pixel evidence in `CAM_top_down.png`:** localized change at X=17, Y≈8.5–9.5 (max diff 78–94) with zero change (max ≤1) at retained panels `_1`/`_3` and posts 7.5/10.5 — consistent with removal of `D-INT-04_screen_panel_2` only.
- **Visibility by camera:** 6/6 D-INT-04 objects unoccluded only in `CAM_top_down`; 5/6 in `CAM_iso_overview` and `CAM_perspective`; 0/6 in `CAM_entrance`, `CAM_window_dining`, `CAM_main_dining`, and `CAM_private_dining` (last has 0/6 in frame).
- **Geometry confirmation (independent read-only audit):** 3.0 m opening, 4 posts, 2 panels, 0.92 m clear central bay. **No accessibility or fire-egress compliance claim.**

### 5.4 Are all 12 tables and 48 chairs visually represented?
- **Fully represented (in frame + unoccluded):** `CAM_top_down.png` only — 12/12 tables, 48/48 chairs.
- **In frame but partly occluded:** `CAM_iso_overview.png` (12 tables/48 chairs in frame; 8/30 clear), `CAM_perspective.png` (12/48 in frame; 5/14 clear), `CAM_front_south.png` and `CAM_side_east.png` (12/48 in projection, 0 clear behind solid exterior walls), `CAM_entrance.png` (9/37 in frame, 0 clear), `CAM_window_dining.png` (9/32 in frame, 0 clear).
- **Partially in frame:** `CAM_main_dining.png` (3 tables/14 chairs in frame; 1/2 clear), `CAM_private_dining.png` (3 tables/12 chairs in frame — T06/T07/T08, not T11/T12; 3/7 clear).
- Therefore **no single perspective/supplementary render depicts all 12 tables and 48 chairs**; only the required top-down render does.

---

## 6) Overall findings

- **File integrity:** 9/9 corrected PNGs exist, exactly 1920×1080, valid PNG signature, all SHA-256 differ from originals; 8/9 show substantive pixel changes (0.958%–17.458% pixels diff >10); `CAM_window_dining.png` is effectively unchanged (max diff 2/255).
- **Corrections visible where geometry allows:** D-INT-04 central panel removal is pixel-localized in `CAM_top_down.png`; furniture repositioning from the keep-transform parenting fix is reflected in `CAM_top_down`, `CAM_private_dining`, `CAM_main_dining`, `CAM_entrance`, and `CAM_iso_overview`.
- **C1 0.20 m wall thickness is not visually verifiable in any of the nine renders:** top-down crops both north and south exterior walls (Y coverage 1.125..16.875), and front/side orthographic elevations show only exterior faces. C1 relies on independent Blender geometry verification (`STAGE_2_FINAL_INDEPENDENT_AUDIT.md`).
- **No missing or duplicated geometry detected programmatically** (consistent with the independent read-only scene audit: 167 objects, 12 tables, 48 chairs, 0 non-manifold edges, 0 overlaps); visual confirmation of missing/duplicated objects remains **NOT TESTED**.

---

## 7) Unresolved visual problems & exact recommended corrections

No modifications were made; these are recommendations for a **future, separately approved** render pass only.

| # | Problem | Exact recommended correction |
|---|---|---|
| R-V1 | `CAM_window_dining.png` shows a nearly uniform bluish `W-02_frame` close-up, pixel-identical to original | Replace solid `W-01`/`W-02_frame` box placeholders with **hollow perimeter frames** (4 members: jambs + head + sill) so window openings transmit view; then place `CAM_window_dining` **inside** window dining (e.g. `(20.0, 4.0, 2.2)`) aimed at `T09`/`T10` (`(19.6, 2.6, 1.0)`) or outward through a hollow window. |
| R-V2 | `CAM_private_dining.png` shows main dining `T06/T07/T08`, not `T11/T12` or D-INT-04 | Remove `TRACK_TO CAM_target_center` from supplementary cameras and aim `CAM_private_dining` at private dining/screen, e.g. position `(14.0, 9.0, 2.0)`, target `(20.5, 9.0, 1.1)` (central bay Y=8.5–9.5 visible between posts). |
| R-V3 | `CAM_entrance.png` center ray blocked by `W-08_frame`; 0 tables/chairs visible; `D-ENT-01_frame` is a solid box | Replace `D-ENT-01_frame` and all door `_frame` objects with **hollow perimeter jamb/head boxes**; aim `CAM_entrance` at the entrance axial line, e.g. position `(8.0, −5.0, 2.2)`, target `(8.0, 8.0, 1.2)`. |
| R-V4 | `CAM_main_dining.png` center ray hits `int_z5_mid` at 2.885 m; `int_x11_front` blocks all screen objects | Move `CAM_main_dining` inside main dining north of Z5 (e.g. `(7.2, 6.0, 2.2)`) and aim at main dining cluster `(7.2, 9.0, 1.0)`. |
| R-V5 | `CAM_top_down.png` crops south/north exterior walls (Y 1.125..16.875) | Increase `ortho_scale` from **28 → ≥33** (vertical coverage ≥18.56 m at 16:9) so entire 25×18 m footprint and both C1-corrected exterior walls appear. |
| R-V6 | No render shows the 0.20 m exterior wall thickness directly | Add a cutaway/corner-detail camera or top-down with full Y coverage (R-V5) to expose wall depth visually. |
| R-V7 | Direct visual observation NOT TESTED in this session | **Human reviewer must inspect all 9 PNGs locally** before Stage 2 approval, starting with `CAM_top_down.png`, `CAM_private_dining.png`, `CAM_window_dining.png`, `CAM_entrance.png`, `CAM_main_dining.png`. |

---

## 8) Distinction: visual observations vs programmatic verification

- **Visual observations (human or AI image viewing): NOT TESTED for all 9 renders.** This model cannot ingest images; no aesthetic, lighting-quality, or by-eye appearance claim is made anywhere in this report.
- **Programmatic verification (executed and reproducible):** PNG signature/resolution/hash; pixel luminance/color/edge statistics; pixel-difference localization vs original renders; read-only Blender camera projection (`world_to_camera_view`) of 12 table centers, 48 chair centers, 6 screen objects, 2 markers; first-occluder raycasts; material and `TRACK_TO` constraint inspection in `stage2_blockout.py`.
- **Independent geometry verification** (from `STAGE_2_FINAL_INDEPENDENT_AUDIT.md`, read-only Blender scene extraction): 0.20 m exterior walls, 25×18 m footprint, 3.0 m D-INT-04 opening, 0.92 m clear central bay, 12 tables/48 chairs exact world coordinates, 0 non-manifold edges — **PASS**; that audit also marked direct visual inspection **NOT TESTED**, consistent here.

---

## 9) Exact evidence references

- Render directory reviewed: `docs/stage-2/renders_corrected/` — `CAM_top_down.png`, `CAM_front_south.png`, `CAM_side_east.png`, `CAM_perspective.png`, `CAM_iso_overview.png`, `CAM_entrance.png`, `CAM_main_dining.png`, `CAM_private_dining.png`, `CAM_window_dining.png`.
- Original comparison renders: `docs/stage-2/renders/` (unchanged).
- Scene and camera source: `blender/restaurant_stage2_blockout.blend` (SHA-256 `F609938718C82E8408C496B1D5939AC987599EEA030823723A47EAC7154F69E8`); `blender/scripts/stage2_blockout.py` (lines 605–649 cameras, 738–754 materials).
- Prior independent audit / implementation / clearance evidence: `docs/stage-2/STAGE_2_FINAL_INDEPENDENT_AUDIT.md`, `docs/stage-2/STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md`, `docs/stage-2/corrected_evidence/clearance-analysis.json`, `docs/stage-2/corrected_evidence/blender-verification.json`, `docs/stage-2/restaurant-tables.blockout.json`.
- Temp analysis outputs (outside project): `%TEMP%\opencode\stage2_render_pixel_analysis.json`, `%TEMP%\opencode\stage2_camera_visibility.json`.

---

## 10) Final status

| Gate | Status |
|---|---|
| Direct visual inspection of all 9 renders | **NOT TESTED** (AI model lacks image input; no human inspection claimed) |
| Programmatic PNG validation | **PASS** (9/9 valid 1920×1080 PNGs, changed hashes) |
| Individual render adequacy (AI-assisted programmatic) | 1 **PASS** (`CAM_top_down.png`), 6 **PARTIAL** (`CAM_front_south.png`, `CAM_side_east.png`, `CAM_perspective.png`, `CAM_iso_overview.png`, `CAM_entrance.png`, `CAM_main_dining.png`), 2 **FAIL** (`CAM_private_dining.png`, `CAM_window_dining.png`) — see Section 3 |
| **Stage 2 approval** | **PENDING HUMAN APPROVAL** |
| **Stage 3** | **NOT AUTHORIZED** |

**Stopped after producing this review. No files other than this report were created or changed.**
