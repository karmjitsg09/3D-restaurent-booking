# Stage 2F Complete Architectural Review

**Project:** Industrial Urban Restaurant (3D Booking Application)
**Subject:** Read-only architectural re-verification of `blender/restaurant_stage2_blockout.blend` against Stage 1.1 decisions and all prior Stage 2 reports/evidence.
**Audit date:** 2026-12-25
**Scope:** Investigation only. No `.blend`, script, geometry, camera, lighting, material, render, database, deployment, or Git content was modified. Exactly one new file was created: this report.
**Status legend:** PASS = verified against requirement; FAIL = contradicts requirement; PARTIAL = requirement satisfied but with a documented limitation; NOT TESTED = no evidence gathered; NOT APPLICABLE = not required.

---

## 1. Executive Summary

This Stage 2F review independently re-verified the Stage 2 Blender model (`E:\cafe 3d booking application\blender\restaurant_stage2_blockout.blend`) using a read-only Blender 4.5 CLI audit (script in the temp folder; the `.blend` was opened, never saved). All measurements below come from that fresh extraction, not from prior reports.

Key results:

- The external footprint is exactly **25.0 m (X) × 18.0 m (Z)** (450 m²), matching Stage 1.1. Exterior walls are **0.20 m thick** on all four sides (the earlier claim in `STAGE_2_INDEPENDENT_AUDIT.md` of 0.40 m south/north is **not reproducible**; fresh vertex/world-bbox evidence gives 0.20 m).
- Interior zoning partitions are **0.12 m** thick, except the three restroom partitions, which are **0.10 m** (as documented in Stage 1.1 §8).
- All **12 tables (T01–T12)** and **48 chairs** are present with approved positions, rotations and seat counts (2,2,4,4,4,4,4,4,4,4,6,6 = 48). All 12 table audits report `matches=True` against `docs/stage-2/restaurant-tables.blockout.json`.
- Mesh quality is clean: 154 mesh objects, 0 non-manifold edges, 0 loose verts/edges, 0 degenerate faces, no unapplied modifiers, no unexpected transforms.
- Spatial conflict checks (chair–chair, chair–wall, chair–table, furniture–wall, wall–wall, floor–wall) all return empty.
- D-INT-04 has a 3.0 m opening (Y 7.5–10.5) with 4 steel posts and 2 fixed screen panels; central-bay raycasts at Y 8.6/9.0/9.4 return no obstruction; the 0.92 m clear width between the 8.5/9.5 posts is a planning dimension only.
- Issues found: (a) no structural columns despite Stage 1.1 §3 assumption; (b) audit-dump ceiling bbox is stale (correct world bbox is X 0–25, Y 0–18, Z 3.6–3.72); (c) door/window frame placeholders protrude ~0.02 m beyond exterior wall faces; (d) orphaned material `MAT_cutter`; (e) 13 objects hidden by pre-existing convention (`ceiling_slab_blockout` and 12 `table_T*_clearance` markers).
- Overall: the Stage 2 technical model is **PASS** on geometry/placement; visual acceptance remains **PARTIAL** (no human or vision-model sign-off); Stage 3 **NOT AUTHORIZED**.

---

## 2. Project Files

Files present in the project (read-only inventory; nothing modified):

- `blender/restaurant_stage2_blockout.blend` — the Stage 2 scene (opened read-only; never saved).
- `blender/scripts/stage2_blockout.py` — Stage 2 generator script.
- `blender/scripts/_patch.py`, `_patch2.py`, `_patch3.py`, `_patch4.py`, `_patch5.py`, `_patch6.py`, `_verify.py`, `_verify2.py`, `_list_cams.py`, `_render_missing.py` — helper/patch scripts (pre-existing).
- `docs/stage-1/stage-1-floor-plan-validation.md` — Stage 1.1 authoritative decisions (status: "STAGE 1.1 REVISED DRAFT — AWAITING EXPLICIT APPROVAL"; does not claim compliance).
- `docs/stage-2/restaurant-tables.blockout.json` — approved table metadata (12 tables, 48 seats).
- `docs/stage-2/blender-verification.json`, `blockout-summary.json`, `correction-backup-verification.json` — evidence JSONs.
- `docs/stage-2/stage-2-blockout-report.md`, and the Stage 2 report set (see §3).
- Render outputs: `docs/stage-2/renders/`, `renders_corrected/`, `renders_stage2c/`, `renders_stage2d/`, `renders_stage2e/` (9 PNGs each, 1920×1080).
- `docs/stage-2/corrected_evidence/`, `stage2c_evidence/` — evidence JSONs.

---

## 3. Report Cross-Reference

All Stage 2 reports found in `docs/stage-2` were read. The task listed 12; the repository contains 17 Stage 2 report files. The complete inventory (all read; none missing among those found):

| # | Report | Stage | Cross-reference note |
|---|---|---|---|
| 1 | `stage-2-blockout-report.md` | 2 | Blockout report; claims geometry PASS; reviewed |
| 2 | `STAGE_2_INDEPENDENT_AUDIT.md` | 2 | First independent audit; its 0.40 m south/north wall claim not reproduced (see §15) |
| 3 | `STAGE_2_CORRECTION_PLAN.md` | 2 | Correction plan (draft, no implementation) |
| 4 | `STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` | 2 | Corrections implemented; wall fix C1 |
| 5 | `STAGE_2_COMPLETE_VISUAL_REVIEW.md` | 2 | 9-render AI-assisted visual review |
| 6 | `STAGE_2B_CAMERA_CORRECTION_PLAN.md` | 2B | Camera deficiency plan |
| 7 | `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md` | 2C | Camera-only corrections C-CAM-01..08 + 9 renders |
| 8 | `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` | 2C | Final independent camera audit |
| 9 | `STAGE_2D_CAMERA_IMPLEMENTATION_REPORT.md` | 2D | Three approved camera changes + 9 renders |
| 10 | `STAGE_2D_VISUAL_REVIEW_FINDINGS.md` | 2D | Preliminary visual findings + camera investigation |
| 11 | `STAGE_2E_BROWSER_VISUAL_INSPECTION_REPORT.md` | 2E | Browser load verification of 9 renders |
| 12 | `STAGE_2E_LIGHTING_IMPLEMENTATION_REPORT.md` | 2E | One AREA light (160 W, SQUARE 5.0 m at (19.6, 2.6, 5.5)) + 9 renders |
| 13 | `STAGE_2E_VISION_VISUAL_INSPECTION_REPORT.md` | 2E | Genuine vision-model inspection of the 9 renders (primary `opencode/muse-ember-1.1-free`) |
| 14 | `STAGE_2E_VISUAL_ACCEPTANCE_REVIEW.md` | 2E | Stage 2E technical PASS / visual PARTIAL / final approval PENDING / Stage 3 NOT AUTHORIZED |
| 15 | `STAGE_2E_WINDOW_LIGHTING_INVESTIGATION.md` | 2E | Read-only window lighting investigation (no implementation) |
| 16 | `STAGE_2_FINAL_ACCEPTANCE_REVIEW.md` | 2 | Consolidated acceptance preparation (A-01..A-11, VQ-01..10) |
| 17 | `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` | 2 | Final independent post-correction audit |

**Record:** the "12 listed" set could not be located verbatim in the repository; the complete set found (17) was read in full. No Stage 2 report is missing among those found.

Stage 1.1 decision document also read: `docs/stage-1/stage-1-floor-plan-validation.md`.

---

## 4. Footprint & Geometry

Verified from fresh world bboxes (metric units, 1 BU = 1 m):

| Element | Measured | Spec (Stage 1.1) | Status |
|---|---|---|---|
| Footprint X | 0.0 – 25.0 m | 25.0 m | PASS (independently reverified) |
| Footprint Y (Z axis in plan) | 0.0 – 18.0 m | 18.0 m | PASS |
| Floor slab | 25.0 × 18.0 × 0.2 m; top at Z=0 | 0.20 m, top at Y=0 | PASS |
| Ceiling slab | 25.0 × 18.0 × 0.12 m; world bbox Z 3.6–3.72 (X 0–25, Y 0–18) | above wall height 3.6 m | PASS (note: audit dump bbox for the ceiling is stale; correct via matrix_basis) |
| Exterior wall south | 25.0 × 0.2 × 3.6 m (Y 0.0–0.2) | 0.20 m | PASS (independently reverified; contradicts prior 0.40 m claim) |
| Exterior wall north | 25.0 × 0.2 × 3.6 m (Y 17.8–18.0) | 0.20 m | PASS |
| Exterior wall west | 0.2 × 17.6 × 3.6 m | 0.20 m | PASS |
| Exterior wall east | 0.2 × 17.6 × 3.6 m | 0.20 m | PASS |
| Wall height | 3.6 m (Z 0–3.6) | 3.60 m | PASS |
| Interior partitions (zoning) | 0.12 m thick | 0.12 m | PASS |
| Restroom partitions | 0.10 m thick | Stage 1.1 §8: 0.10 m | PASS (documented) |

Wall–wall overlaps: none (`wall_wall_overlaps` empty). Floor–wall intersections: none (`floor_wall_intersections` empty). Exterior wall bboxes abut the footprint edges (inside faces at X 0.2 / X 24.8, Y 0.2 / Y 17.8) as required.

---

## 5. Dining Hall

Zone A nominal X 0–17, Z 5–13 (136 m², 8 tables T01–T08, 28 seats). Tables T01–T08 present with approved positions/rotations/capacities (audit `matches=True` for all 12 tables):

| Table | Position (x, z) | Size (W×D) | Chairs | Notes |
|---|---|---|---|---|
| T01 | (2.0, 7.2) | 0.8 × 0.8 | 2 | 2 chairs |
| T02 | (2.0, 10.8) | 0.8 × 0.8 | 2 | 2 chairs |
| T03 | (4.6, 7.2) | 1.2 × 0.8 | 4 | 4 chairs |
| T04 | (7.2, 7.2) | 1.2 × 0.8 | 4 | 4 chairs |
| T05 | (9.8, 7.2) | 1.2 × 0.8 | 4 | 4 chairs |
| T06 | (4.6, 10.8) | 1.2 × 0.8 | 4 | 4 chairs |
| T07 | (7.2, 10.8) | 1.2 × 0.8 | 4 | 4 chairs |
| T08 | (9.8, 10.8) | 1.2 × 0.8 | 4 | 4 chairs |
| T09 | (17.8, 2.6) | 1.2 × 0.8 | 4 | Window Dining (zone F) |
| T10 | (21.4, 2.6) | 1.2 × 0.8 | 4 | Window Dining (zone F) |
| T11 | (20.6, 7.6) | 1.8 × 0.9 | 6 | Private Dining (zone E) |
| T12 | (20.6, 10.8) | 1.8 × 0.9 | 6 | Private Dining (zone E) |

Seat total: 2+2+4+4+4+4+4+4+4+4+6+6 = 48. All 48 chairs are separate `chair_T*` objects, each 0.45 × 0.45 × 0.9 m, parented to its table (world positions consistent with table positions). Table top objects report thickness 0.05 m; the tabletop elevation is Z 0.75 m (base top Z 0.7 + top slab 0.7–0.75), consistent with the approved height 0.75 m.

---

## 6. East Wing

- Zone F (Window Dining) X 15–25, Z 0–5: tables T09, T10 (8 seats); south windows W-01..W-04, W-08 (reception); D-INT-02 vertical opening at X 15.00 (2.80 m nominal, Z 1.20–4.00).
- Zone E (Private Dining) X 17–25, Z 5–13: tables T11, T12 (12 seats); D-INT-04 (see §11).
- BOH Corridor / Zone J (X 17–25, Z 13–18) contains `int_x17_boh_north/south`, `int_x10_*`-style east-side staff doors D-INT-07/08/09 and rear exit D-EXT-02.

---

## 7. Kitchen & Service

Zone B (X 0–10, Z 13–18, 50 m²) and Zone C (X 10–14, Z 13–18, 20 m²) objects:

- `kitchen_counter_island` (X 3.8–6.2, Y 14.5–15.5, Z 0–0.9)
- `kitchen_counter_north` (X 2.0–8.0, Y 16.8–17.6, Z 0–0.9)
- `kitchen_service_counter` (X 2.5–5.5, Y 13.2–13.8, Z 0–1.05)
- Doors: D-INT-05 (X 8.5–9.5, Z 0–2.1, 1.0 × 2.1), D-INT-06 pass (X 3.0–5.0, Z 1.05–2.25, 2.0 × 1.2), D-INT-07 (X 10.0, Y 15.0–15.9, Z 0–2.1, 0.9 × 2.1), D-INT-08 (X 14.0, Y 15.0–15.9, Z 0–2.1), D-INT-09 (X 17.0, Y 15.0–15.9, Z 0–2.1).
- Exits: D-EXT-02 (X 25.0, Y 15.0–16.0, Z 0–2.1), D-EXT-03 (X 1.0–2.0, Y 17.8–18.0, Z 0–2.1).
- Zone D (X 14–17, Z 13–18) contains `storage_shelving`, `office_desk`, `int_x14_north/south`.

---

## 8. Restroom

Zone I (X 0–5, Z 0–5, 25 m²) objects:

- `rest_partition_x25` (X 2.45–2.55, Y 0.2–3.85), `rest_partition_z39_left/mid/right` (Y 3.85–3.95).
- `wc1_basin` (X 1.4–1.9, Y 3.325–3.675, Z 0–0.85), `wc1_toilet` (X 0.8–1.2, Y 0.65–1.35, Z 0–0.45); `wc2_basin` (X 2.75–3.25, Y 3.325–3.675), `wc2_toilet` (X 3.4–3.8, Y 0.65–1.35).
- Doors D-INT-10/11 (Y 4.92–5.08) and D-INT-12/13 (Y 3.83–3.97).

Accessibility/turning-circle compliance is **NOT TESTED** (Stage 1.1 §8).

---

## 9. Entrance & Reception

- D-ENT-01 main entrance: frame at X 7.0–9.0, Z 0–2.4 (2.0 × 2.4 m; spec: entrance height 2.40 m).
- W-08 (X 9.2–10.8, Z 0.9–2.8).
- `reception_counter` (X 6.6–9.4, Y 0.85–1.55, Z 0–1.1).
- `reception_back_wall_panel` (X 6.4–9.6, Y 0.3–0.4, Z 1.1–2.5).

---

## 10. Doors & Windows Inventory

20 `*_frame` objects (pre-existing placeholder convention, material `MAT_frame_blockout`; windows use `MAT_frame_glass_blockout`):

| ID | Frame | XY extent | Z extent | Material |
|---|---|---|---|---|
| D-ENT-01 | loc (8.0, 0.1, 1.2) | X 7.0–9.0 | 0–2.4 | frame |
| D-EXT-02 | loc (24.9, 15.5, 1.05) | Y 15.0–16.0 | 0–2.1 | frame |
| D-EXT-03 | loc (1.5, 17.9, 1.05) | X 1.0–2.0 | 0–2.1 | frame |
| D-INT-05 | loc (9.0, 13.0, 1.05) | X 8.5–9.5 | 0–2.1 | frame |
| D-INT-06 | loc (4.0, 13.0, 1.65) | X 3.0–5.0 | 1.05–2.25 | frame |
| D-INT-07 | loc (10.0, 15.45, 1.05) | Y 15.0–15.9 | 0–2.1 | frame |
| D-INT-08 | loc (14.0, 15.45, 1.05) | Y 15.0–15.9 | 0–2.1 | frame |
| D-INT-09 | loc (17.0, 15.45, 1.05) | Y 15.0–15.9 | 0–2.1 | frame |
| D-INT-10 | loc (1.65, 5.0, 1.05) | X 1.2–2.1 | 0–2.1 | frame |
| D-INT-11 | loc (3.35, 5.0, 1.05) | X 2.9–3.8 | 0–2.1 | frame |
| D-INT-12 | loc (1.65, 3.9, 1.05) | X 1.2–2.1 | 0–2.1 | frame |
| D-INT-13 | loc (3.35, 3.9, 1.05) | X 2.9–3.8 | 0–2.1 | frame |
| W-01 | loc (16.7, 0.1, 1.85) | X 15.8–17.6 | 0.9–2.8 | glass |
| W-02 | loc (19.3, 0.1, 1.85) | X 18.4–20.2 | 0.9–2.8 | glass |
| W-03 | loc (21.9, 0.1, 1.85) | X 21.0–22.8 | 0.9–2.8 | glass |
| W-04 | loc (23.9, 0.1, 1.85) | X 23.2–24.6 | 0.9–2.8 | glass |
| W-05 | loc (24.9, 2.0, 1.85) | Y 1.0–3.0 | 0.9–2.8 | glass |
| W-06 | loc (24.9, 7.5, 1.85) | Y 6.5–8.5 | 0.9–2.8 | glass |
| W-07 | loc (24.9, 10.5, 1.85) | Y 9.5–11.5 | 0.9–2.8 | glass |
| W-08 | loc (10.0, 0.1, 1.85) | X 9.2–10.8 | 0.9–2.8 | glass |

Opening gaps (derived from wall segments): D-INT-01 3.0 m, D-INT-03 2.4 m, D-INT-04 3.0 m, D-INT-05 1.0 m, D-INT-07/08/09 0.9 m; D-INT-06 0.0 m (pass), D-INT-02 not in the derived gap list (probe limitation).

---

## 11. D-INT-04 Screen

Objects: 4 posts `D-INT-04_post_7.5/8.5/9.5/10.5` (0.08 × 0.08 × 2.3 m, Z 0–2.3, at X 17.0, Y 7.5/8.5/9.5/10.5) and 2 panels `D-INT-04_screen_panel_1/3` (0.04 × 0.96 × 2.2 m, Z 0–2.2, at Y 8.0 and Y 10.0). Materials: posts `MAT_frame_blockout`, panels `MAT_screen_blockout`.

- Opening: Y 7.5–10.5 (3.0 m wide).
- Central bay Y 8.5–9.5; clear face-to-face width between post faces at Y 8.5/9.5 = **0.92 m** (planning dimension only; no code/accessibility claim).
- Central-bay raycasts (X from 15 toward +X, z 0.5/1.0/1.5/2.0, Y 8.6/9.0/9.4) → no hit (clear).
- Probes at Y 8.0/10.0 → hit the screen panels.
- Stage 1.1 requirement: "3.0 m opening with industrial steel + glass privacy screen" — satisfied (steel posts + screen panels); egress/clear-path compliance NOT TESTED.

---

## 12. Camera & Lighting Inventory

Cameras (9; all unparented, identity parent-inverse):

| Camera | Type | Loc | Lens/ortho | Notes |
|---|---|---|---|---|
| CAM_entrance | PERSP | (8.0, 4.5, 2.4) | 20 mm | |
| CAM_front_south | ORTHO | (12.5, -20, 3.0) | ortho 30 | south view (looking north) |
| CAM_iso_overview | PERSP | (-8, -8, 26) | 35 mm | |
| CAM_main_dining | PERSP | (2.5, 6.2, 2.8) | 20 mm | |
| CAM_perspective | PERSP | (-10, -12, 26) | 35 mm | |
| CAM_private_dining | PERSP | (23.8, 9, 2.6) | 22 mm | |
| CAM_side_east | ORTHO | (45, 9, 3.0) | ortho 22 | |
| CAM_top_down | ORTHO | (12.5, 9, 35) | ortho 36 | |
| CAM_window_dining | PERSP | (19.6, 5, 2.2) | 20 mm | |
Plus 1 EMPTY `CAM_target_center` at (12.5, 9, 1.6) (constraint target).

Lights (4): `LIGHT_fill_main` (AREA, 250 W, SQUARE 6.0, at (8.5, 9, 5.5)); `LIGHT_fill_private` (AREA, 180 W, SQUARE 4.0, at (21, 9, 5.5)); `LIGHT_fill_window_dining` (AREA, 160 W, SQUARE 5.0, at (19.6, 2.6, 5.5)); `LIGHT_sun_blockout` (SUN, 2.5, at (10, -10, 20)).

Render settings: EEVEE_NEXT, 1920×1080 (100%), exposure 0, gamma 1, AgX, look None, TAA render samples 64, shadow ray count 1 / step count 6. World "World", use_nodes, color (0.0509, 0.0509, 0.0509). Units METRIC, scale 1.0.

---

## 13. Mesh Quality

154 mesh objects audited (bmesh): 0 problem objects; total non-manifold edges 0; total loose verts 0; total loose edges 0; total degenerate faces 0; no unapplied modifiers; no unexpected mesh transforms (all scales 1, no rotations). Shared mesh data: none (each mesh has its own data). Camera parent-inverse identity: all 9 cameras. Chair/table/base/clearance objects use non-identity `matrix_parent_inverse` (standard parenting compensation); world transforms verified consistent.

---

## 14. Spatial Conflicts

Overlap checks (all empty):
- chair–chair overlaps: none
- chair–wall overlaps: none
- chair–table overlaps: none
- furniture–wall overlaps: none
- wall–wall overlaps: none
- floor–wall intersections: none

Zone occupancy (audit used ad-hoc zones: Zone_J_BOH_corridor X 17–25/Z 13–18; Kitchen_service X 5–10/Z 11–18; Restroom_area X 0–5/Z 0–5; Entrance_reception X 5–10/Z 0–5; East_dining_wing X 17–25/Z 0–13). The "overlap_area_m2" values are zone∩bbox areas, not conflicts; no intersecting geometry was found by the dedicated overlap checks.

Known data artifact: the audit dump's bbox for `ceiling_slab_blockout` is stale (centered at origin); correct world bbox is X 0–25, Y 0–18, Z 3.6–3.72 (verified via matrix_basis).

---

## 15. Unresolved Issues

1. **Structural columns missing.** Stage 1.1 §3 assumes columns 0.30 × 0.30 m, grid-aligned. The scene has no column objects (Columns collection has 0 objects). → unresolved (see §16).
2. **`STAGE_2_INDEPENDENT_AUDIT.md` wall-thickness claim not reproducible.** It claims south/north exterior walls are 0.40 m; fresh evidence shows 0.20 m on all four sides. The corrected state (0.20 m) matches the spec; the prior claim is a documentation error.
3. **Audit-dump ceiling bbox stale.** See §14.
4. **Frame placeholders protrude ~0.02 m beyond exterior wall faces** (e.g., D-ENT-01_frame Y max 0.22 vs wall Y max 0.2; W-01..W-04 Y max 0.22; D-EXT-02_frame X max 25.02 vs wall X max 25.0; D-EXT-03_frame Y max 18.02 vs wall Y max 18.0; W-05..W-07 X max 25.02). Placeholder convention; no dedicated frame-vs-wall overlap check was performed.
5. **D-INT-02 missing from derived opening-gap list** (probe limitation; nominal 2.80 m opening at X 15.00, Z 1.20–4.00 per Stage 1.1 §6.1).
6. **Orphaned material `MAT_cutter`** (0 users).
7. **Hidden objects by pre-existing convention:** `ceiling_slab_blockout` (viewport+render) and 12 `table_T01..T12_clearance` markers. No action taken (read-only review).
8. Table top thickness (0.05 m) vs approved `height: 0.75` — interpreted as tabletop elevation 0.75 m (base top 0.7 + slab to 0.75); the table audit compared width/depth/capacity only, so height was not machine-checked.

---

## 16. Newly Discovered Issues

- No structural columns (Stage 1.1 §3 assumption unmet).
- Correct ceiling world bbox (audit dump artifact; ceiling is correctly placed at Z 3.6–3.72 over X 0–25, Y 0–18).
- Exterior wall thickness discrepancy resolution: all four sides 0.20 m (spec-compliant); prior 0.40 m claim was wrong.
- Frame objects extend ~0.02 m beyond exterior wall faces (placeholder placement, not cut to the wall plane).
- Raycast probe limitations: D-INT-10/11/12/13 center probes hit unintended frames due to probe origin/direction choices; D-INT-02 not measured.
- No image-generation or vision model available in the current tool environment (see §20 note), so the two requested supplementary viewport viewpoints (View A south-to-north, View B north-to-south) could not be rendered/inspected; no files were created for them.

---

## 17. Status Matrix

| # | Item | Status | Evidence / verification type |
|---|---|---|---|
| A-01 | Footprint 25.0 × 18.0 m | PASS | fresh bbox (floor_slab) — independent reverification |
| A-02 | Exterior wall thickness 0.20 m all sides | PASS | fresh bbox (wall_ext_*) — independent reverification (prior 0.40 m claim not reproduced) |
| A-03 | Wall height 3.60 m | PASS | fresh bbox — independent reverification |
| A-04 | D-INT-04 3.0 m opening + central pass-through | PASS | wall gap (3.000 m) + raycasts — independent reverification |
| A-05 | 12 tables / 48 seats preserved | PASS | tables_audit matches=True (12/12) — independent reverification |
| A-06 | Interior partition thickness 0.12 m (restroom 0.10 m) | PASS | fresh bbox — independent reverification |
| A-07 | Original evidence preserved | PASS | hashes cross-checked in prior reports (read) |
| V-01 | Structural columns 0.30 × 0.30 m | FAIL | none present in scene (Columns collection 0 objects) |
| V-02 | D-INT-02 opening (2.80 m) measured | NOT TESTED | gap list lacks D-INT-02 |
| V-03 | Frame objects cut to wall planes | FAIL | frames protrude ~0.02 m beyond exterior wall faces |
| V-04 | Ceiling bbox correct in audit dump | FAIL | audit dump bbox stale; correct via matrix_basis |
| V-05 | Visual sign-off (View A/View B viewports) | NOT TESTED | no vision model / no file creation allowed |
| V-06 | Door leaves / swing arcs modeled | NOT TESTED | explicitly deferred (Stage 2F finding) |
| V-07 | Accessibility / code compliance (restroom, egress, fire) | NOT TESTED | Stage 1.1 disclaims claims |
| V-08 | Table top height check (0.75 m) machine-verified | PARTIAL | tabletop elevation 0.75 m confirmed; height not in table-audit comparison |
| VQ-01 | Direct visual inspection of geometry | NOT TESTED | no vision model available |

---

## 18. Deferred Items

- Door leaves and swing arcs (D-ENT-01, D-INT-05..13, D-EXT-02/03, D-INT-12/13 swing options).
- Structural columns.
- Frame object exact fit to wall planes (0.02 m protrusion).
- D-INT-02 gap measurement.
- Accessibility (restroom turning circles, grab bars, thresholds), building/fire code compliance, occupant load, egress distances.
- Human visual sign-off of renders/viewports; Stage 3 authorization; GLB export / web integration.

---

## 19. Final Assessment

The Stage 2 Blender model satisfies the Stage 1.1 architectural decisions for footprint, wall thickness/height, table/capacity preservation, opening inventory, and D-INT-04 screen (Option A). Independent re-verification confirms: 168 objects (154 meshes, 9 cameras, 4 lights, 1 empty), clean mesh quality, zero spatial conflicts, and correct table placement/capacity. Outstanding: missing structural columns, the wall-thickness documentation error in the prior audit, the stale ceiling bbox in the audit dump, frame protrusion beyond exterior walls, and the unverified items listed in §18 (all recorded as NOT TESTED / deferred; no compliance claims made).

Prior stage statuses are preserved: Stage 2E technical implementation PASS; Stage 2E visual acceptance PARTIAL; Stage 2 final approval PENDING; Stage 3 NOT AUTHORIZED.

---

## 20. Recommended Next Steps

1. Have a human approve this Stage 2F report.
2. Decide on structural columns (add or formally waive).
3. Correct the `STAGE_2_INDEPENDENT_AUDIT.md` 0.40 m wall claim (documentation only).
4. Regenerate the audit bbox for `ceiling_slab_blockout` (stale matrix_world artifact) or note the artifact.
5. Optionally fit frame placeholders to exterior wall planes (0.02 m protrusion).
6. Measure D-INT-02 opening.
7. Only after human approval: model door leaves/swing arcs, accessibility details, and request Stage 3 authorization.
8. Produce the two supplementary viewport images (View A south-to-north, View B north-to-south) using an approved image/vision tool, if allowed by the one-file constraint.

---

*End of Stage 2F Complete Architectural Review.*
