# Stage 2 Independent Evidence Audit (Read-Only)

**Project:** `E:\cafe 3d booking application`  
**Audit target:** Stage 2 Blender restaurant blockout  
**Audit date:** 2026-12-23  
**Audit type:** Independent, evidence-based, read-only  
**Scope boundary:** No files edited/regenerated; no Blender scene modified; no Stage 3 started; no booking app/db/deployment touched; no Git push. Stage 2 remains **AWAITING HUMAN APPROVAL**.

---

## 1) Evidence reviewed

| Evidence | Path | Reviewed | Notes |
|---|---|---:|---|
| Blender project | `blender/restaurant_stage2_blockout.blend` | YES | Loaded read-only in Blender 4.5.10 LTS (background, factory-startup) for object/geometry inspection. |
| Blender backup | `blender/restaurant_stage2_blockout.blend1` | PARTIAL | Presence/size observed only; not opened. |
| Build script | `blender/scripts/stage2_blockout.py` | YES | Reviewed for intended dimensions/openings/placements; compared against actual scene. |
| Stage 2 report | `docs/stage-2/stage-2-blockout-report.md` | YES | Claims compared against observed evidence. |
| Blender verification JSON | `docs/stage-2/blender-verification.json` | YES | Cross-checked against live Blender scene query. |
| Blockout summary JSON | `docs/stage-2/blockout-summary.json` | YES | Cross-checked. |
| Table metadata JSON | `docs/stage-2/restaurant-tables.blockout.json` | YES | Cross-checked against scene and seat/position requirements. |
| Renders directory | `docs/stage-2/renders/` | YES | 9 PNGs present; dimensions/sizes inspected. |
| Required renders | `CAM_top_down.png`, `CAM_front_south.png`, `CAM_side_east.png`, `CAM_perspective.png` | YES | Visually inspected. |
| Supplementary renders | `CAM_iso_overview.png`, `CAM_entrance.png`, `CAM_main_dining.png`, `CAM_private_dining.png`, `CAM_window_dining.png` | YES | Visually inspected. |
| Helper scripts (`_verify.py`, `_patch*.py`, etc.) | `blender/scripts/_*.py` | PARTIAL | Presence noted; not treated as deliverables. They indicate iterative fixes occurred. |

**Not inspected / not testable in this audit:** live Blender GUI interaction, physical door swing simulation, human-circulation simulation, accessibility/fire/structural/building-code compliance, mesh manifold repair (no edits allowed).

---

## 2) Verification methodology (read-only)

1. **File inventory:** listed Stage 2 deliverables and sizes.
2. **Blender scene inspection (headless, no save):** opened `.blend` in Blender 4.5.10 and extracted object counts, collections, transforms, dimensions, parentage, camera/light settings, modifier state, and mesh non-manifold diagnostics via Python query (read-only).
3. **Cross-check:** compared live Blender values vs `blender-verification.json`, `restaurant-tables.blockout.json`, `blockout-summary.json`, and `stage-2-blockout-report.md`.
4. **Script review:** reviewed `stage2_blockout.py` for intended geometry/opening logic and known script issues.
5. **Render inspection:** confirmed PNG resolution/size and visually inspected required + supplementary renders for missing walls/openings/furniture/obvious overlaps.
6. **Clearance analysis:** computed table/chair edge distances from scene coordinates (planning-level). Distinguished **visual clearance markers** (wire, non-render) from **actual usable circulation space**.
7. **Risk review:** assessed unresolved conflicts (door swing, D-INT-04 screen/egress, restroom layout, circulation, mesh/Boolean artifacts).

---

## 3) Geometry verification (actual Blender scene)

### 3.1 Global envelope / structure

| Check | Expected | Actual (Blender) | Evidence | Result |
|---|---:|---:|---|---|
| Footprint (X × Y/Z spec) | 25.0 × 18.0 m | Floor slab bbox min (0,0,-0.2) max (25,18,0); dim 25.0×18.0×0.2 | `floor_slab` | **PASS** |
| Slab thickness | 0.20 m | 0.20 m | `floor_slab` | **PASS** |
| Wall height | 3.6 m | 3.6 m (wall Z dim 3.6, min Z 0 max Z 3.6) | ext/int wall objects | **PASS** |
| Exterior wall thickness (spec) | 0.20 m | **Mixed:** West/East = 0.20 m; **South/North = 0.40 m** (bbox Y span 0.4) | `wall_ext_south` dim 25×0.4×3.6 bbox Y -0.1..0.3; `wall_ext_north` bbox Y 17.7..18.1; west/east 0.2 | **FAIL** |
| Interior wall thickness | 0.12 m | 0.12 m (sampled) | `int_z5_mid` 2.3×0.12×3.6; other int walls 0.12 | **PASS** |
| Units/scale | meters, scale 1.0 | METRIC/METERS, scale_length 1.0 | scene settings | **PASS** |
| Ceiling blockout present/hideable | present, hidden | present, hidden viewport+render | `ceiling_slab_blockout` | **PASS** |
| Unapplied transforms (non camera/light/empty) | none | none | transform audit | **PASS** |
| Remaining boolean modifiers | none (applied) | none | modifier audit | **PASS** |

**Critical discrepancy:** South and north exterior walls are **0.40 m thick** in actual geometry (double the 0.20 m spec/script setting). The script sets `ext_wall_t = 0.20` and uses it for both walls, but the resulting objects are 0.4 m thick. West/east are 0.2 m. This also contradicts the Stage 2 report claim "Exterior wall thickness 0.20 m PASS". `blender-verification.json` records the same 0.4 m reality (it is internally consistent with the .blend, but inconsistent with spec/report).

### 3.2 Openings / approved elements

| Check | Expected | Actual (Blender evidence) | Result |
|---|---:|---|---|
| D-INT-01 width | 3.0 m (approved) | 3.0 m gap confirmed by wall segments: `int_z5_rec_left` max X=6.5, `int_z5_mid` min X=9.5 | **PASS** |
| D-INT-04 width | 3.0 m (approved) | 3.0 m opening between `int_x17_dining_south` max Y=7.5 and `int_x17_dining_north` min Y=10.5; screen placeholder objects present | **PASS (opening width) / PARTIAL (screen blocks opening)** |
| D-INT-04 screen (steel+glass placeholder) | Present, steel+glass blockout; must not block egress (planning) | 3 panels + 4 posts present (`D-INT-04_screen_panel_1..3`, posts at Y=7.5/8.5/9.5/10.5). Panels span approx Y 7.52–10.48 at X ~16.98–17.02 (0.04 m thick), i.e. **physically block the 3.0 m opening** with no operable gap modeled. | **PARTIAL** |
| D-INT-06 food pass | 2.0 m approved | `D-INT-06_frame` dim 2.0×0.16×1.2 at (4.0,13.0,1.65); `int_z13_pass_segment` has pass cutout (mesh issue indicates boolean cut). Gap/segment from X 3.0–5.0. | **PASS** |
| D-EXT-02 rear exit | present | `D-EXT-02_frame` 0.24×1.0×2.1 at (24.9,15.5,1.05); east wall cutout present | **PASS** |
| D-EXT-03 delivery door | present (approved) | `D-EXT-03_frame` 1.0×0.24×2.1 at (1.5,17.9,1.05); north wall cutout present | **PASS** |
| D-INT-05 service door gap | 1.0 m | `int_z13_mid` max X=8.5, `int_z13_east` min X=9.5 => 1.0 m gap | **PASS** |
| D-INT-07/08/09 staff door gaps | 0.9 m each | X=10/14/17 segment gaps Y 15.0–15.9 => 0.9 m each | **PASS** |
| D-INT-10/11 restroom entry gaps | 0.9 m each | Z5 segments: 1.2–2.1 and 2.9–3.8 => 0.9 m gaps | **PASS** |
| D-INT-12/13 WC door gaps | 0.9 m each | Z3.9 segments: 1.2–2.1 and 2.9–3.8 => 0.9 m gaps | **PASS** |
| Zone J BOH corridor | approved | Zone exists spatially: X 17–25, Y/Zspec 13–18 bounded by walls/partitions; connects to storage/office opening D-INT-09 and rear exit D-EXT-02 | **PASS** |
| Main entrance D-ENT-01 | 2.0 m | Frame 2.0×0.24×2.4 at (8.0,0.1,1.2) | **PASS** |

---

## 4) Furniture / table verification

| Check | Expected | Actual | Evidence | Result |
|---|---:|---:|---|---|
| Identifiable tables | 12 (`table_T01`–`table_T12`) | 12 present | Blender object query | **PASS** |
| Chair objects | 48 separate | 48 present (`chair_Txx_nn`) | Blender object query | **PASS** |
| Table bases | 12 (blockout) | 12 present, parented to tables | Blender object query | **PASS** |
| Clearance markers | 12 | 12 present, wire, hidden from render, parented | Blender object query | **PASS** |
| Seat distribution | T01-2,T02-2,T03-4,T04-4,T05-4,T06-4,T07-4,T08-4,T09-4,T10-4,T11-6,T12-6 | Matches exactly | table/chair counts | **PASS** |
| Total seats | 48 | 48 | sum | **PASS** |
| Positions match approved planning positions | per table metadata | All 12 positions match `restaurant-tables.blockout.json` and report exactly | position comparison | **PASS** |
| Rotations | 0,0,0 | 0,0,0 for all tables | Blender object query | **PASS** |
| Clearance marker size rule | 0.9 m around table footprint | Matches: 0.8+1.8=2.6, 1.2+1.8=3.0, 0.8+1.8=2.6, 1.8+1.8=3.6 etc. | dimensions | **PASS** |
| Clearance markers = visual only (not usable space proof) | Must be distinguished | Markers are wire/non-render thin boxes at Z=0.01; they do **not** prove real circulation clearance. | object properties | **PASS (distinction noted)** |

### 4.1 Actual usable circulation space (planning-level, computed)

This is a geometric estimate from coordinates (not a human simulation).

| Area | Computed clearance | Assessment |
|---|---:|---|
| T01 west chair to west inner wall face (X=0.2) | 1.575 m | Usable (generous) |
| T02 west chair to west inner wall face | 1.575 m | Usable |
| Main dining row gaps (T03-T04, T04-T05) chair-to-chair | ~1.55 m | Usable aisle gap (planning) |
| Main dining north-south row gap (row 1 chairs to row 2 chairs) | ~1.65 m | Usable |
| T05 east chair to private partition west face (X~16.94) | ~6.62 m | Large circulation lane (PASS visually) |
| T08/T06 north chairs to Z=13 partition south face (Y~12.94) | ~1.17 m (chair back to partition) | Tight but possible for blockout; chair pullback toward partition side constrained. **PARTIAL** |
| T09 south chair to south inner wall face (Y=0.3 actual, due thick south wall) | ~1.325 m | Usable; reduced by south-wall thickness discrepancy |
| T09 west chair to X=15 partition east face (X~15.06) | ~2.215 m | Usable |
| T10 east chair to east inner wall face (X=24.8) | ~2.875 m | Usable |
| T11/T12 west chairs to X=17 partition east face (X~17.06) | ~2.065 m | Usable |
| T11-T12 vertical chair gap | ~1.15 m | Tight service/circulation gap; chair backs close. **PARTIAL** |
| T12 north chairs to Z=13 partition south face (Y~12.94) | ~1.115 m | Tight. **PARTIAL** |

**Important:** Clearance markers overlap each other in main dining rows (e.g., T03 marker max X=6.1 overlaps T04 marker min X=5.7). This is a **marker visualization overlap only**; actual chair-to-chair gap is ~1.55 m. Markers must not be interpreted as proof of conflict-free usable space.

---

## 5) Render verification

| Render | Resolution | Size | Visual inspection findings | Result |
|---|---:|---:|---|---|
| `CAM_top_down.png` | 1920×1080 | 1,972,721 B | Shows full footprint, room partitions, table/chair layouts, openings, screen at D-INT-04. Layout readable. Clearance markers not visible (hidden in render). No obvious missing major wall segments. | **PASS (visual)** |
| `CAM_front_south.png` | 1920×1080 | 1,316,341 B | Front/elevation-style ortho from south shows wall height/profile and south openings. Limited interior depth information (expected for front ortho). | **PASS (visual)** |
| `CAM_side_east.png` | 1920×1080 | 1,398,022 B | Side/elevation-style ortho from east shows east-side openings/height profile. Limited interior detail (expected). | **PASS (visual)** |
| `CAM_perspective.png` | 1920×1080 | 1,799,229 B | 3D overview shows exterior/interior blockout, tables, screen, counters. Ceiling hidden (as intended). No obvious catastrophic geometry collapse. | **PASS (visual)** |
| `CAM_iso_overview.png` | 1920×1080 | 1,926,086 B | Supplementary overview; consistent with perspective. | **PASS (visual)** |
| `CAM_entrance.png` | 1920×1080 | 1,772,262 B | Shows entrance/reception area from south approach. | **PASS (visual)** |
| `CAM_main_dining.png` | 1920×1080 | 2,243,843 B | Shows main dining table rows and circulation lane. | **PASS (visual)** |
| `CAM_private_dining.png` | 1920×1080 | 1,976,158 B | Shows private dining tables and D-INT-04 screen panels/posts. Screen visibly spans opening. | **PASS (visual, issue visible)** |
| `CAM_window_dining.png` | 1920×1080 | 1,990,216 B | Shows window dining tables near south windows. | **PASS (visual)** |

**Render limitations:** Renders are blockout evidence only (no final materials/lighting). Orthographic front/side views provide limited proof of interior opening correctness; top-down + perspective + Blender geometry data are the stronger evidence.

---

## 6) Script/report consistency checks

| Check | Result | Evidence |
|---|---|---|
| `stage2_blockout.py` exists and matches declared Stage 2 scope | **PASS** | Script header states blockout-only/no materials/lighting/GLB/app-db changes. |
| Script constants match approved decisions | **PASS** | `D-INT-01=3.0`, `D-INT-04=3.0`, `D-INT-06=2.0`, tables=12, seats=48. |
| Script-reported exterior wall thickness | **PARTIAL/FAIL** | Script sets `ext_wall_t = 0.20`; actual south/north walls are 0.4 m thick in .blend. Cause not fully determined by read-only audit (possible geometry/boolean side effect or script/build artifact). |
| `blender-verification.json` matches live Blender scene | **PASS** | Key values match (footprint, wall dims, table loc/dims/counts, chair counts, gaps, object count 168, camera names). |
| `restaurant-tables.blockout.json` matches live Blender scene | **PASS** | All 12 IDs/names/positions/seat counts/dimensions match. |
| `blockout-summary.json` matches scene | **PARTIAL** | Reports `exterior: 0.2` but actual south/north walls are 0.4 m. |
| Stage 2 report claims match evidence | **PARTIAL** | Most claims match; exterior wall thickness claim and "no overlaps/issues" confidence are overstated (see discrepancies). |
| Build artifacts present (`_patch*.py`, `_verify*.py`) | **NOTE** | Indicates iterative script fixes; not a failure by itself, but audit relied on final .blend + JSON. |

---

## 7) Unresolved conflicts / risks (explicit)

| # | Risk / conflict | Status | Evidence / note |
|---:|---|---|---|
| R1 | **Exterior south/north wall thickness is 0.40 m, not 0.20 m** | **FAIL (discrepancy)** | Bbox/dim show 0.4 m. Impacts front-band clear depths and report/spec consistency. |
| R2 | Door swing clearance not modeled | **PARTIAL / NOT TESTED** | No door leaves modeled; only frames/opening gaps. Swing conflicts cannot be confirmed resolved. |
| R3 | D-INT-04 screen physically blocks 3.0 m opening | **FAIL/PARTIAL** | 3 solid panels span nearly full opening (Y ~7.52–10.48). No operable/pass-through gap modeled; egress/operation not demonstrated. Report calls it placeholder but also marks D-INT-04 PASS. |
| R4 | Restroom fixture layout is blockout-only | **PARTIAL** | 2 toilets + 2 basins present; no grab bars, no door leaves, no turning-circle object, no accessibility fixtures/manoeuvre proof. Accessible-candidate only; **no compliance claim**. |
| R5 | Circulation around north-row main-dining tables (T06/T07/T08) | **PARTIAL** | Chair backs near Z=13 partition leave ~1.17 m to partition face; usable but tight and depends on chair style/pullback. |
| R6 | Private dining T11-T12 vertical gap | **PARTIAL** | ~1.15 m chair-back-to-chair-back; tight for service circulation. |
| R7 | Clearance markers overlap visually | **NOTE / PASS (visual-only)** | Markers overlap in plan but are non-render wire aids; actual chair gaps are larger (~1.55 m). Must not be used as clearance proof. |
| R8 | Mesh quality / Boolean artifacts | **PARTIAL** | 4 meshes have non-manifold edges (`wall_ext_south` 6, `wall_ext_north` 6, `wall_ext_east` 6, `int_z13_pass_segment` 9). No remaining modifiers. Cleanup needed before export. |
| R9 | Accessibility/fire/structural/building-code compliance | **NOT TESTED** | No evidence and no claim permitted. |
| R10 | Door/frame objects are symbolic markers | **PARTIAL** | Frames overlap/cut wall volumes visually; functional door geometry not modeled. |
| R11 | Ceiling hidden; no web visibility toggle | **NOT TESTED / DEFERRED** | Ceiling exists but hidden; Stage 4/web presentation concern. |

---

## 8) PASS / FAIL / PARTIAL / NOT TESTED matrix

| ID | Audit item | Result | Evidence |
|---:|---|---|---|
| A-01 | Required files present | **PASS** | All requested files/renders present. |
| A-02 | `.blend` opens/readable (Blender 4.5.10) | **PASS** | Opened headlessly, scene queried. |
| A-03 | Footprint 25 × 18 m | **PASS** | Floor slab bbox/dim 25×18. |
| A-04 | Wall height 3.6 m | **PASS** | Wall Z dims/bbox = 3.6. |
| A-05 | Exterior wall thickness = 0.20 m | **FAIL** | South/North 0.40 m; West/East 0.20 m. |
| A-06 | Interior wall thickness = 0.12 m | **PASS** | Sampled interior partitions = 0.12 m. |
| A-07 | D-INT-01 = 3.0 m | **PASS** | Segment gap 6.5–9.5. |
| A-08 | D-INT-04 opening = 3.0 m | **PASS** | Segment gap 7.5–10.5. |
| A-09 | D-INT-04 steel+glass screen placeholder present | **PASS** | 3 panels + 4 posts present. |
| A-10 | D-INT-04 screen does not block egress/circulation | **FAIL** | Panels physically block opening (no operable gap). |
| A-11 | D-INT-06 = 2.0 m | **PASS** | Frame/opening 2.0 m (3.0–5.0). |
| A-12 | D-EXT-02 rear exit present | **PASS** | Frame/opening on east wall at Y~15.5. |
| A-13 | D-EXT-03 delivery door present | **PASS** | Frame/opening on north wall at X~1.5. |
| A-14 | Zone J BOH corridor present/connected | **PASS** | Spatial zone and BOH openings/gaps present. |
| A-15 | 12 identifiable tables T01–T12 | **PASS** | 12 table objects found. |
| A-16 | 48 separate chair objects | **PASS** | 48 chair objects found. |
| A-17 | Seat distribution matches approved metadata | **PASS** | 2,2,4,4,4,4,4,4,4,4,6,6. |
| A-18 | Table positions match approved planning positions | **PASS** | Exact match to JSON/report. |
| A-19 | 0.9 m clearance markers correctly positioned/sized | **PASS (markers)** | 12 markers, correct size/center/parenting; wire/non-render. |
| A-20 | Clearance markers represent actual usable circulation | **PARTIAL** | Visual aids only; overlaps exist between markers; real chair gaps mostly acceptable but some tight areas. |
| A-21 | Required renders present (top/front/side/perspective) | **PASS** | All present, 1920×1080. |
| A-22 | Supplementary renders present | **PASS** | 5 supplementary renders present. |
| A-23 | Renders show no missing walls/openings/furniture (obvious) | **PARTIAL** | No obvious missing major elements; but front/side orthos are limited; D-INT-04 screen blockage visible in private dining render. |
| A-24 | Door swing clearance validated | **NOT TESTED** | No door leaves modeled. |
| A-25 | D-INT-04 screen operation/egress validated | **FAIL / NOT TESTED** | No operable mechanism; panels block path. |
| A-26 | Restroom fixture layout validated | **PARTIAL** | Blockout fixtures present; no compliance/turning/door proof. |
| A-27 | Circulation around tables validated (actual) | **PARTIAL** | Main aisles generally OK by coordinates; north-row and T11-T12 tight spots. |
| A-28 | Mesh quality / Boolean artifacts clean | **PARTIAL** | 4 non-manifold meshes after booleans. |
| A-29 | Accessibility/fire/structural/building-code compliance | **NOT TESTED** | No compliance claim allowed. |
| A-30 | Verification JSON consistent with .blend | **PASS** | Key fields match. |
| A-31 | Report claims fully consistent with .blend | **PARTIAL** | Exterior wall thickness and D-INT-04 "PASS" are inconsistent with observed evidence. |

---

## 9) Exact discrepancies (evidence-based)

1. **Exterior wall thickness mismatch (South/North):** spec/script/report = 0.20 m; actual `wall_ext_south` and `wall_ext_north` dimensions = 25.0 × **0.4** × 3.6 m (bbox Y spans 0.4 m). West/East are 0.2 m. (`blender-verification.json` also records 0.4 m.)
2. **D-INT-04 screen blocks the approved circulation opening:** panels at Y=8.0/9.0/10.0 (each 0.96 m wide, 0.04 m thick) plus posts create a near-continuous barrier across Y~7.5–10.5; no passable gap/leaf is modeled. This conflicts with "must not block egress" planning note.
3. **Report status overstates D-INT-04:** report marks D-INT-04 as PASS ("3.0m opening + steel/glass screen blockout") but does not flag that the blockout panels obstruct the opening.
4. **Report/status overstates exterior wall thickness:** report marks exterior thickness PASS (0.20 m) while actual south/north walls are 0.40 m.
5. **Non-manifold boolean artifacts:** `wall_ext_south` (6 non-manifold edges), `wall_ext_north` (6), `wall_ext_east` (6), `int_z13_pass_segment` (9).
6. **Tight clearances (planning-level):** T06/T07/T08 chair backs to north kitchen/service partition ~1.17 m; T12 north chair backs to Z=13 partition ~1.115 m; T11-T12 chair-back gap ~1.15 m. Not proven failures, but tight for blockout.
7. **Clearance marker overlap:** adjacent main-dining markers overlap (visual-only), which can mislead reviewers if interpreted as physical clearance.

---

## 10) Screenshot references

- `docs/stage-2/renders/CAM_top_down.png` — overall layout, partitions, table distribution, D-INT-04 screen/barrier visible.
- `docs/stage-2/renders/CAM_front_south.png` — south elevation/height profile.
- `docs/stage-2/renders/CAM_side_east.png` — east elevation/height profile.
- `docs/stage-2/renders/CAM_perspective.png` — 3D massing/blockout overview.
- `docs/stage-2/renders/CAM_private_dining.png` — D-INT-04 screen panels/posts blocking opening (visual).
- `docs/stage-2/renders/CAM_main_dining.png` — main dining row spacing/circulation.
- `docs/stage-2/renders/CAM_window_dining.png` — window dining placement/window side.
- `docs/stage-2/renders/CAM_entrance.png` — entrance/reception relationship.
- `docs/stage-2/renders/CAM_iso_overview.png` — supplementary overall view.

---

## 11) Remaining risks (summary)

- **High:** South/north exterior wall thickness is wrong (0.4 m vs 0.2 m) — affects dimensions and downstream modeling.
- **High:** D-INT-04 screen placeholder blocks the only private-dining opening; egress/circulation through opening is not demonstrated.
- **Medium:** Boolean-cut meshes are non-manifold (cleanup needed before export).
- **Medium:** Door swing/operability unmodeled; restroom accessibility/egress unverified.
- **Low/Medium:** Tight chair clearances near north partitions and between T11-T12.
- **Process:** Build script/report contain inconsistencies with actual .blend on wall thickness.

---

## 12) Recommended corrections (NOT applied)

1. **Fix south/north exterior wall thickness to 0.20 m** (or document why 0.40 m is intentional) and regenerate the .blend + verification JSON/report consistently.
2. **Rework D-INT-04 screen blockout** to preserve a clear passable route (e.g., split panels with an operable/clear gap, offset screen, or mark explicit opening) while keeping the approved 3.0 m opening and steel+glass design intent.
3. **Add door-leaf/swing placeholders** (or documented swing arcs) for D-INT-05/07/08/09/10/11/12/13 and exterior doors to validate conflicts.
4. **Run mesh cleanup pass** on boolean-cut walls (`wall_ext_south/north/east`, `int_z13_pass_segment`) to resolve non-manifold edges before Stage 4 export.
5. **Recheck/adjust T06-T08 and T12 north-side clearances** (small nudge south or alternate chair layout) if chair pullback conflicts with partition/service counter.
6. **Update Stage 2 report/JSON** to reflect actual measured wall thickness and D-INT-04 obstruction status; keep compliance items NOT TESTED.
7. **Do not proceed to Stage 3** until the wall-thickness discrepancy and D-INT-04 blocking issue are reviewed/accepted.

---

## 13) Audit conclusion

**Stage 2 blockout is NOT fully audit-clean.** Core footprint, table count/IDs/positions/seat distribution, most openings, and required renders are present. However, there are **material discrepancies**: exterior south/north wall thickness is 0.40 m instead of 0.20 m, and the D-INT-04 screen placeholder physically blocks the private-dining opening. Several validation items remain PARTIAL/NOT TESTED (door swings, egress, accessibility, mesh cleanup).

**Final status:** Stage 2 remains **AWAITING HUMAN APPROVAL**. Stage 3 is **NOT authorized** by this audit.
