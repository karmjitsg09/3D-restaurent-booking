# Stage 2 — Structural Blockout & Placement Report
Project: Industrial Urban Restaurant (3D Booking Application)
Status: **STAGE 2 COMPLETE (BLOCKOUT) — AWAITING REVIEW/APPROVAL**
Date: 2026-12-23

## 0. Execution boundary (strict)
- Stage 2 only. **No Stage 3 started.**
- No final materials/textures, detailed lighting, decorations, or polished styling.
- No final GLB/GLTF export.
- No booking application, database, backend, or deployment modified.
- No fire/building/accessibility/egress compliance claimed.
- No footprint/room zoning/table count/approved design decisions changed silently.

## 1. Deliverables produced
1. **Blender project file:** `E:\cafe 3d booking application\blender\restaurant_stage2_blockout.blend`
2. **Blockout build script (reproducible):** `E:\cafe 3d booking application\blender\scripts\stage2_blockout.py`
3. **Screenshots/renders (top, front, side, perspective + supplementary):** `E:\cafe 3d booking application\docs\stage-2\renders\`
   - `CAM_top_down.png` (required)
   - `CAM_front_south.png` (required front view)
   - `CAM_side_east.png` (required side view)
   - `CAM_perspective.png` (required perspective)
   - Supplementary: `CAM_iso_overview.png`, `CAM_entrance.png`, `CAM_main_dining.png`, `CAM_private_dining.png`, `CAM_window_dining.png`
4. **Blender verification extract:** `E:\cafe 3d booking application\docs\stage-2\blender-verification.json`
5. **Table metadata (blockout draft):** `E:\cafe 3d booking application\docs\stage-2\restaurant-tables.blockout.json`
6. **This report:** `E:\cafe 3d booking application\docs\stage-2\stage-2-blockout-report.md`

## 2. What was built (Stage 2 scope)
- Architectural structural blockout for the full 25m × 18m footprint.
- Floor slab (concrete blockout) and ceiling reference slab (hidden for interior inspection).
- Exterior walls (0.20m) and interior partitions (0.12m) as simple blockout solids.
- Door/window openings and simple frame markers.
- Approved circulation openings including D-INT-01 at 3.0m and D-INT-04 at 3.0m with steel+glass privacy screen blockout.
- Approved D-INT-06 food pass and D-EXT-03 delivery door.
- Basic furniture/table placement (blockout): reception counter, waiting bench/table, kitchen counters, storage/office placeholders, restroom fixtures (blockout).
- 12 individually identifiable table objects (`table_T01`–`table_T12`) with separate chair objects and clearance markers.
- Basic cameras and minimal blockout lighting for screenshot evidence.

## 3. Coordinate / unit mapping (Blender)
- 1 Blender unit = 1 metre.
- Spec X (West→East) = Blender X.
- Spec Y (vertical) = Blender Z.
- Spec Z (South→North) = Blender Y.
- Ground = Blender Z 0.
- Footprint = X 0–25, Y 0–18.

## 4. Dimension and wall-opening verification

### 4.1 Global dimensions (from Blender verification)
| Item | Expected | Actual (Blender) | Status |
|---|---:|---:|---|
| Floor footprint (X/Y) | 25.0 × 18.0 m | 25.0 × 18.0 m (`floor_slab` dim 25×18×0.2) | PASS |
| Floor slab thickness | 0.20 m (blockout) | 0.20 m | PASS |
| Wall height | 3.60 m | 3.60 m (exterior wall dims Z=3.6) | PASS |
| Exterior wall thickness | 0.20 m | 0.20 m | PASS |
| Interior partition thickness | 0.12 m | 0.12 m (e.g., `int_z5_mid` dim Y=0.12) | PASS |
| Main entrance width (D-ENT-01) | 2.00 m | 2.00 m opening (frame marker 2.0) | PASS |
| D-INT-01 width | 3.00 m (approved) | 3.00 m gap (X 6.5–9.5) | PASS |
| D-INT-04 width | 3.00 m (approved) | 3.00 m gap (Y 7.5–10.5) with screen panels | PASS |
| D-INT-06 food pass | 2.00 m (approved) | 2.00 m frame/opening (X 3.0–5.0, pass height 1.2) | PASS |
| D-EXT-03 delivery door | 1.00 m (approved) | 1.00 m frame marker at north wall | PASS |
| D-EXT-02 rear exit | 1.00 m | 1.00 m frame marker at east wall | PASS |
| Ceiling blockout present | Yes (hideable) | `ceiling_slab_blockout` created and hidden | PASS |

### 4.2 Opening/gap evidence (blockout)
| Opening | Implementation | Status |
|---|---|---|
| D-INT-01 Reception/Main Dining | Physical 3.0m gap in Z=5 partition | PASS |
| D-INT-02 Waiting/Window Dining | Physical 2.8m gap in X=15 partition | PASS |
| D-INT-03 Waiting/Main Dining | Physical 2.4m gap in Z=5 partition | PASS |
| D-INT-04 Main/Private | 3.0m gap + steel/glass screen blockout panels/posts | PASS |
| D-INT-05 Kitchen/Main Dining | 1.0m physical gap in Z=13 partition | PASS |
| D-INT-06 Kitchen pass | 2.0m x 1.2m cutout in pass segment (sill ~1.05m) | PASS |
| D-INT-07/08/09 staff doors | 0.9m physical gaps between split BOH wall segments | PASS |
| D-INT-10/11 restroom entries | 0.9m gaps at restroom vestibule partition | PASS |
| D-INT-12/13 WC doors | 0.9m gaps in internal restroom partition | PASS |
| D-EXT-02/03 exterior service doors | Frame markers + wall cut openings | PASS |
| Windows W-01..W-08 | Cut openings + frame markers (blockout) | PASS |

## 5. Table placement and clearance report (Stage 2 blockout)

### 5.1 Table schedule (preserved)
All 12 tables present as individually identifiable objects. Total seats = 48.

| Table | Object | Zone | Seats | Table size (W×D×H, m) | Position (X,Y,Z spec) | Chairs | Clearance marker (W×D, m) | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| T01 | `table_T01` | Main Dining | 2 | 0.80×0.80×0.75 | (2.00, 0.00, 7.20) | 2 | 2.60×2.60 | PASS |
| T02 | `table_T02` | Main Dining | 2 | 0.80×0.80×0.75 | (2.00, 0.00, 10.80) | 2 | 2.60×2.60 | PASS |
| T03 | `table_T03` | Main Dining | 4 | 1.20×0.80×0.75 | (4.60, 0.00, 7.20) | 4 | 3.00×2.60 | PASS |
| T04 | `table_T04` | Main Dining | 4 | 1.20×0.80×0.75 | (7.20, 0.00, 7.20) | 4 | 3.00×2.60 | PASS |
| T05 | `table_T05` | Main Dining | 4 | 1.20×0.80×0.75 | (9.80, 0.00, 7.20) | 4 | 3.00×2.60 | PASS |
| T06 | `table_T06` | Main Dining | 4 | 1.20×0.80×0.75 | (4.60, 0.00, 10.80) | 4 | 3.00×2.60 | PASS |
| T07 | `table_T07` | Main Dining | 4 | 1.20×0.80×0.75 | (7.20, 0.00, 10.80) | 4 | 3.00×2.60 | PASS |
| T08 | `table_T08` | Main Dining | 4 | 1.20×0.80×0.75 | (9.80, 0.00, 10.80) | 4 | 3.00×2.60 | PASS |
| T09 | `table_T09` | Window Dining | 4 | 1.20×0.80×0.75 | (17.80, 0.00, 2.60) | 4 | 3.00×2.60 | PASS |
| T10 | `table_T10` | Window Dining | 4 | 1.20×0.80×0.75 | (21.40, 0.00, 2.60) | 4 | 3.00×2.60 | PASS |
| T11 | `table_T11` | Private Dining | 6 | 1.80×0.90×0.75 | (20.60, 0.00, 7.60) | 6 | 3.60×2.70 | PASS |
| T12 | `table_T12` | Private Dining | 6 | 1.80×0.90×0.75 | (20.60, 0.00, 10.80) | 6 | 3.60×2.70 | PASS |

### 5.2 Clearance notes
- Clearance markers are visual planning aids (0.90 m around table footprint) and are hidden from render.
- Main dining aisles remain readable in top-down render: central north-south service/circulation lane and east-side access lane to private dining are preserved.
- Chair objects are separate (`chair_Txx_nn`) and parented to tables for easy adjustment.
- No chairs were placed inside wall solids in the blockout layout.

### 5.3 Minor placement adjustment from indicative plan
- **No table moves required** during this blockout pass. Indicative positions were retained because they fit the blockout clearances.
- If Stage 2 review requests tighter/looser spacing, adjustments can be made without changing table count/capacities.

## 6. Validation matrix (Stage 2)

| # | Item | Status | Notes |
|---:|---|---|---|
| S2-01 | Stage 2 scope only (no Stage 3) | **PASS** | No final materials/lighting/decor/GLB/export/app/db changes. |
| S2-02 | Blender project file created | **PASS** | `blender/restaurant_stage2_blockout.blend`. |
| S2-03 | Footprint 25×18m preserved | **PASS** | Floor slab 25×18 verified. |
| S2-04 | Floor slab + wall geometry built | **PASS** | Exterior/interior walls built. |
| S2-05 | Doors/window openings built | **PASS** | Openings + frame markers present. |
| S2-06 | Room partitions + approved circulation openings | **PASS** | D-INT-01/02/03/04/05/06/07/08/09/10/11/12/13 represented. |
| S2-07 | D-INT-01 approved at 3.0m | **PASS** | 3.0m opening. |
| S2-08 | D-INT-04 approved at 3.0m + steel/glass screen | **PASS** | 3.0m opening + screen blockout. |
| S2-09 | D-INT-06 approved food pass | **PASS** | 2.0m pass opening. |
| S2-10 | D-EXT-03 approved delivery door retained | **PASS** | North wall opening/frame. |
| S2-11 | D-EXT-02 rear exit retained | **PASS** | East wall opening/frame. |
| S2-12 | 12 identifiable tables T01–T12 placed | **PASS** | All present and named. |
| S2-13 | 48-seat target preserved | **PASS** | 2+2+4+4+4+4+4+4+4+4+6+6 = 48. |
| S2-14 | Chairs placed as separate objects | **PASS** | 48 chair objects total. |
| S2-15 | Basic dimension/clearance verification | **PARTIAL** | Blockout dimensions verified in Blender; physical clearance is planning-level (markers + visual checks), not a swept human-movement simulation. |
| S2-16 | Top/front/side/perspective screenshots | **PASS** | All four required renders generated. |
| S2-17 | Camera views configured in Blender | **PASS** | 9 cameras included. |
| S2-18 | No booking app/db/backend/deployment changes | **PASS** | No app code/DB touched. |
| S2-19 | Accessibility/fire/building/egress compliance claims | **NOT TESTED** | Explicitly not claimed. |
| S2-20 | Detailed final furniture/finishes/lighting | **NOT TESTED** | Deferred to Stage 3 by design. |
| S2-21 | GLB/GLTF export | **NOT TESTED** | Deferred to Stage 4 by design. |

## 7. Unresolved geometry / circulation conflicts / caveats
1. **Door swing solids not modeled** (blockout uses openings/frame markers only). Swing conflicts are **PARTIAL** and must be validated when door leaves are modeled.
2. **D-INT-04 screen is a blockout placeholder** (3 panels/posts). It preserves the opening but panel operation/egress behavior is **PARTIAL / NOT TESTED**.
3. **Restroom fixtures are blockout placeholders** only; accessible-candidate status remains **NOT TESTED** for compliance.
4. **Wall boolean cuts are simple blockout operations**; a full mesh-intersection/ manifold cleanup pass should be done before final export (Stage 4).
5. **No structural/MEP/fire systems modeled**. These remain outside Stage 2 and require professional review where applicable.
6. **Ceiling is hidden** for interior inspection; roof/ceiling presentation toggle for web use is deferred to later stages.

## 8. Recommendation / next gate
Stage 2 blockout is ready for review. If approved, Stage 3 can proceed with: materials/textures, detailed furniture, lighting, decor, and visual polish **without changing approved footprint/zoning/table schedule**.
