# Stage 2 Correction Plan (NO IMPLEMENTATION)

**Project:** `E:\cafe 3d booking application`  
**Plan date:** 2026-12-23  
**Status:** DRAFT — planning only. **No corrections applied.**  
**Gate:** Stage 2 is **NOT APPROVED**. Stage 3 is **NOT AUTHORIZED**. Explicit human authorization required before any implementation.

---

## 0) Scope and constraints

### This document is planning only
- No Blender project modified.
- No correction script executed.
- No renders regenerated.
- No booking application / database / backend files modified.
- No commits pushed.
- No Stage 3 work started.

### Inputs (evidence basis)
- `docs/stage-2/STAGE_2_INDEPENDENT_AUDIT.md` (independent audit)
- `docs/stage-2/blender-verification.json` (Blender-extracted verification)
- `docs/stage-2/restaurant-tables.blockout.json`
- `docs/stage-2/blockout-summary.json`
- `docs/stage-2/stage-2-blockout-report.md`
- `blender/scripts/stage2_blockout.py` (source of blockout; not to be executed now)
- `blender/restaurant_stage2_blockout.blend` (current blockout; not to be modified now)

### Mandatory corrections covered
1. Exterior south/north wall thickness 0.40 m -> 0.20 m (preserve 25×18 footprint, 3.6 m height; verify all 4 walls).
2. D-INT-04: preserve 3.0 m opening; revise steel+glass screen blockout to physically passable configuration; preserve design intent; no accessibility/fire-egress compliance claim.
3. Mesh quality: investigate reported non-manifold edges; propose cleanup for affected objects; preserve required geometry/dimensions.

### Additional review covered
4. Tight table-to-partition clearances and marker overlaps.
5. Door-swing clearance (unresolved).
6. Restroom accessibility remains unverified unless properly assessed.

---

## 1) Correction C1 — Exterior wall thickness (south/north)

### Problem (audit evidence)
- Spec/script/report target: exterior wall thickness **0.20 m**.
- Actual (Blender): **west/east = 0.20 m PASS**; **south/north = 0.40 m FAIL**.
- Evidence:
  - `wall_ext_south`: loc (12.5, 0.1, 1.8), dim (25.0, **0.4**, 3.6), bbox min (0.0, -0.1, 0.0) max (25.0, 0.3, 3.6)
  - `wall_ext_north`: loc (12.5, 17.9, 1.8), dim (25.0, **0.4**, 3.6), bbox min (0.0, 17.7, 0.0) max (25.0, 18.1, 3.6)
  - `wall_ext_west`: loc (0.1, 9.0, 1.8), dim (**0.2**, 17.6, 3.6), bbox min (0.0, 0.2, 0.0) max (0.2, 17.8, 3.6)
  - `wall_ext_east`: loc (24.9, 9.0, 1.8), dim (**0.2**, 17.6, 3.6), bbox min (24.8, 0.2, 0.0) max (25.0, 17.8, 3.6)
  - `floor_slab`: dim (25.0, 18.0, 0.2), bbox (0,0,-0.2)-(25,18,0) — footprint correct.
- Script already sets `ext_wall_t = 0.20` and creates south as `make_wall_segment("wall_ext_south", 0, W, 0, T, 0, H, ...)` which should yield 0.2 m thickness. The 0.4 m actual result indicates a build/script/boolean side effect or stale geometry; root cause must be confirmed during implementation.

### Affected Blender objects
- Primary: `wall_ext_south`, `wall_ext_north`
- Must verify unchanged/correct: `wall_ext_west`, `wall_ext_east`, `floor_slab`, `ceiling_slab_blockout`
- Adjacent/opening-bearing elements on south/north walls: `D-ENT-01_frame`, `D-EXT-03_frame`, `W-01_frame`..`W-04_frame`, `W-08_frame` (south), north wall has D-EXT-03 cutout/frame only.
- Potentially affected by wall-face shift: front-band furniture near south wall (`reception_counter`, `reception_back_wall_panel`, `waiting_bench`, `waiting_table`, window-dining tables T09/T10 clearances), north-band objects (`kitchen_counter_north`, `storage_shelving`, `D-EXT-03_frame` alignment).

### Existing verified dimensions
| Object | Current dim (m) | Current loc (m) | Current bbox (m) |
|---|---:|---:|---:|
| wall_ext_south | 25.0 × 0.4 × 3.6 | (12.5, 0.1, 1.8) | X 0..25, Y -0.1..0.3, Z 0..3.6 |
| wall_ext_north | 25.0 × 0.4 × 3.6 | (12.5, 17.9, 1.8) | X 0..25, Y 17.7..18.1, Z 0..3.6 |
| wall_ext_west | 0.2 × 17.6 × 3.6 | (0.1, 9.0, 1.8) | X 0..0.2, Y 0.2..17.8, Z 0..3.6 |
| wall_ext_east | 0.2 × 17.6 × 3.6 | (24.9, 9.0, 1.8) | X 24.8..25.0, Y 0.2..17.8, Z 0..3.6 |
| floor_slab | 25.0 × 18.0 × 0.2 | (12.5, 9.0, -0.1) | X 0..25, Y 0..18, Z -0.2..0 |

### Proposed change (after approval)
- Make south and north exterior walls **0.20 m thick** while preserving the **external footprint** (25×18, X 0..25, Y 0..18) and wall height 3.6 m.
- Target geometry:
  - `wall_ext_south`: dim (25.0, 0.2, 3.6), loc (12.5, 0.1, 1.8), bbox Y 0.0..0.2 (inner face at Y=0.2)
  - `wall_ext_north`: dim (25.0, 0.2, 3.6), loc (12.5, 17.9, 1.8), bbox Y 17.8..18.0 (inner face at Y=17.8)
  - West/east remain 0.2 m thick: bbox X 0..0.2 and 24.8..25.0.
- Preserve existing opening positions/sizes on these walls (D-ENT-01, D-EXT-03, W-01..W-04, W-08) and re-cut/recreate openings as needed.
- Implementation approach (to be chosen at approval): either fix script logic and regenerate Stage 2 blockout from script, or perform a controlled manual/scripted correction in Blender. **Preferred:** fix root cause in script + regenerate blockout + re-run verification, because script is the reproducible source and other objects may depend on wall dimensions.
- Confirm why current build produced 0.4 m (check for duplicate wall creation, scale application, or boolean/cut side effect) before regeneration.

### Potential impact on adjacent geometry
- **Positive:** restores 0.1 m clearance at south and north interior faces (south inner face moves from Y=0.3 to Y=0.2; north from Y=17.7 to Y=17.8).
- South-band objects: `reception_counter` is at Y=1.2 (min Y ~0.85) — safe. `waiting_bench` min Y ~0.85 — safe. T09/T10 south chair min Y ~1.625 — already safe; gains margin. No repositioning expected.
- North-band objects: `kitchen_counter_north` at Y=17.2 dim Y=0.8 => max Y 17.6; with corrected inner face at 17.8, clearance becomes 0.2 m (tight but no intersection). `storage_shelving` max Y 17.45 — safe. `D-EXT-03_frame` at Y=17.9 must align with corrected north wall thickness (frame depth may need adjustment from 0.24 to 0.24/0.2 as appropriate). 
- Exterior footprint must remain exactly 0..25 / 0..18 (no outward expansion).
- Window/door cutouts on south/north walls must be revalidated after wall thickness change.

### Validation procedure
1. Confirm script `ext_wall_t` remains 0.20 and wall creation produces 0.2 m for all 4 walls (dry review before run).
2. After approved implementation, query Blender objects for all 4 exterior walls: loc, dim, world bbox.
3. Verify footprint bbox remains X 0..25, Y 0..18, Z 0..3.6 (walls) and slab 0..25/0..18.
4. Verify wall height = 3.6 m for all 4.
5. Verify opening positions/sizes unchanged (D-ENT-01, D-EXT-03, W-01..W-08).
6. Verify no wall overlap/gap at corners (west/east meet south/north cleanly).
7. Re-run non-manifold check for exterior walls.
8. Re-run table/clearance/furniture position checks (regression).

### Required screenshots (post-correction)
- `CAM_top_down.png` (footprint/wall thickness visual)
- `CAM_front_south.png` (south wall height/openings)
- `CAM_side_east.png` (east wall profile)
- `CAM_perspective.png` (overall)
- One close-up/top-down crop or additional evidence view showing south/north wall thickness if available (optional but recommended)

### Regression checks
- Footprint remains exactly 25×18 m.
- All 4 exterior walls thickness = 0.20 m.
- Wall height remains 3.6 m.
- D-ENT-01, D-EXT-02, D-EXT-03, W-01..W-08 positions/sizes unchanged.
- No furniture intersects corrected walls.
- T09/T10 clearances unchanged/improved.
- Kitchen north counter/shelving do not intersect north wall.
- JSON verification/report updated to match actual geometry.

---

## 2) Correction C2 — D-INT-04 screen passable configuration

### Problem (audit evidence)
- Approved: 3.0 m opening at D-INT-04 with industrial steel+glass privacy screen; must preserve design intent; must not block egress (planning note).
- Actual: 3.0 m structural opening exists (X=17 partition gap Y 7.5–10.5) but screen panels physically block it.
- Evidence:
  - `D-INT-04_screen_panel_1`: loc (17.0, 8.0, 1.1), dim (0.04, 0.96, 2.2) => spans Y ~7.52..8.48
  - `D-INT-04_screen_panel_2`: loc (17.0, 9.0, 1.1), dim (0.04, 0.96, 2.2) => Y ~8.52..9.48
  - `D-INT-04_screen_panel_3`: loc (17.0, 10.0, 1.1), dim (0.04, 0.96, 2.2) => Y ~9.52..10.48
  - Posts at Y=7.5,8.5,9.5,10.5, dim (0.08,0.08,2.3)
  - Net effect: near-continuous barrier across opening; no passable gap.

### Affected Blender objects
- `D-INT-04_screen_panel_1`, `D-INT-04_screen_panel_2`, `D-INT-04_screen_panel_3`
- `D-INT-04_post_7.5`, `D-INT-04_post_8.5`, `D-INT-04_post_9.5`, `D-INT-04_post_10.5`
- Parent/collection context: `DoorsAndWindows` collection.
- Adjacent references: `int_x17_dining_south`, `int_x17_dining_north` (opening must remain 3.0 m).

### Existing verified dimensions
| Object | Current dim (m) | Current loc (m) | Notes |
|---|---:|---:|---|
| D-INT-04 opening (gap) | 3.0 wide (Y 7.5–10.5) | X=17 wall line | Structural opening PASS |
| screen_panel_1 | 0.04 × 0.96 × 2.2 | (17.0, 8.0, 1.1) | Blocks segment |
| screen_panel_2 | 0.04 × 0.96 × 2.2 | (17.0, 9.0, 1.1) | Blocks segment |
| screen_panel_3 | 0.04 × 0.96 × 2.2 | (17.0, 10.0, 1.1) | Blocks segment |
| posts (4) | 0.08 × 0.08 × 2.3 | Y=7.5/8.5/9.5/10.5, X=17 | Frame posts |

### Proposed change (after approval) — requires human decision
Preserve the 3.0 m opening and industrial steel+glass design intent, but make the screen **physically passable** in blockout.

**Option A (recommended for blockout clarity):** Convert to a 2-panel fixed screen + 1 clear pass-through bay.
- Keep opening 3.0 m (Y 7.5–10.5) unchanged.
- Keep posts at Y=7.5, 8.5, 9.5, 10.5 as steel frame.
- Keep 2 glass/steel panels as fixed (e.g., panels at Y=8.0 and Y=9.0, covering Y 7.52–9.48).
- Leave south bay Y 9.52–10.48 as an **open pass-through** (no panel), with a clear ~0.96 m passage. Optionally mark with a subtle floor/threshold marker only if needed (not required).
- Result: visible privacy screen intent remains; physical passage exists.

**Option B:** Three narrower panels with deliberate gaps (e.g., 0.70 m panels + 0.26 m gaps) — preserves rhythm but creates awkward narrow gaps and weaker privacy/readability.

**Option C:** Sliding/hinged panel symbol (one panel offset) — communicates operability but more ambiguous in static blockout.

**Recommendation:** Option A (simple, unambiguous passable route, preserves industrial screen look). Final choice requires human approval.

**Not claimed:** accessibility compliance, fire-egress compliance, door-hardware compliance, or code-compliant clear width. The change only removes the physical blockout obstruction.

### Potential impact on adjacent geometry
- No wall/partition geometry changes. Opening remains 3.0 m.
- May slightly change visual privacy between Main Dining and Private Dining (acceptable for blockout; design intent preserved).
- Camera `CAM_private_dining` and top-down will show the pass-through gap; report/screenshots must be updated after implementation.
- No table/chair impact.

### Validation procedure
1. Confirm `int_x17_dining_south` max Y = 7.5 and `int_x17_dining_north` min Y = 10.5 unchanged.
2. Confirm at least one clear pass-through bay exists with no panel obstruction (measure panel bboxes).
3. Confirm posts remain and screen intent is readable.
4. Confirm no panel intersects wall segments.
5. Visual check in top-down and private-dining camera views.
6. Document chosen option and resulting clear opening width (planning dimension only, no compliance claim).

### Required screenshots (post-correction)
- `CAM_top_down.png` (shows D-INT-04 opening/gap)
- `CAM_private_dining.png` (shows screen configuration and pass-through)
- `CAM_perspective.png` or `CAM_main_dining.png` (context)

### Regression checks
- D-INT-04 structural opening remains 3.0 m.
- No change to T11/T12 positions/clearances.
- No change to X=17 partition segments except unchanged verification.
- Screen objects remain in `DoorsAndWindows` collection.
- Report updated to describe passable configuration and NOT claim compliance.

---

## 3) Correction C3 — Mesh quality / non-manifold edges

### Problem (audit evidence)
Non-manifold edges detected on 4 meshes (boolean-cut exterior/pass walls):
| Object | Non-manifold edges | Loose verts | Verts | Faces |
|---|---:|---:|---:|---:|
| `wall_ext_south` | 6 | 0 | 77 | 44 |
| `wall_ext_north` | 6 | 0 | 28 | 16 |
| `wall_ext_east` | 6 | 0 | 41 | 24 |
| `int_z13_pass_segment` | 9 | 0 | 21 | 11 |

No remaining boolean modifiers (booleans were applied). Non-manifold edges likely result from cutter overlap/alignment on openings.

### Affected Blender objects
- `wall_ext_south`, `wall_ext_north`, `wall_ext_east`, `int_z13_pass_segment`
- Related opening sources (for reference): south window/door cuts (W-01..W-04,W-08,D-ENT-01), north cut (D-EXT-03), east cuts (D-EXT-02,W-05..W-07), D-INT-06 pass cut.
- Also recheck after C1 because south/north walls will be rebuilt.

### Existing verified dimensions (must preserve)
| Object | Current dim (m) | Current loc (m) |
|---|---:|---:|
| wall_ext_south | 25.0 × 0.4 × 3.6 (must become 0.2 thick in C1) | (12.5, 0.1, 1.8) |
| wall_ext_north | 25.0 × 0.4 × 3.6 (must become 0.2 thick in C1) | (12.5, 17.9, 1.8) |
| wall_ext_east | 0.2 × 17.6 × 3.6 | (24.9, 9.0, 1.8) |
| int_z13_pass_segment | 2.0 × 0.12 × 3.6 | (4.0, 13.0, 1.8) |

### Proposed change (after approval)
1. **Rebuild affected walls via script after C1 fix** where possible (preferred) so booleans are reapplied cleanly on corrected geometry.
2. For remaining non-manifold edges, perform minimal mesh cleanup in Blender:
   - Select affected objects only.
   - Use Mesh > Clean Up (merge by distance with very small tolerance, e.g. 0.0001 m), remove loose geometry, recalculate normals.
   - Manually inspect/fix non-manifold edges around opening cuts only if needed.
   - Avoid changing outer dimensions/opening sizes.
3. For `int_z13_pass_segment` (food-pass cutout), consider modeling the pass as explicit segments instead of boolean if boolean keeps producing non-manifold geometry (script change) — but only after approval.
4. Do not apply destructive remesh/decimation.

### Potential impact on adjacent geometry
- Minimal if cleanup is limited to affected meshes. Risk: accidental vertex merge could shift opening edges; must validate dimensions after cleanup.
- Rebuilding south/north walls (C1) will replace their meshes and may resolve their non-manifold issues naturally.
- East wall and pass segment may still need cleanup after rebuild.

### Validation procedure
1. Re-run non-manifold/loose-vert check for all mesh objects (or at minimum the 4 affected).
2. Confirm object count/critical object names unchanged.
3. Confirm dimensions/locations of affected walls unchanged (except south/north thickness fix per C1).
4. Confirm opening dimensions/positions unchanged (D-ENT-01, D-EXT-02/03, W-01..W-08, D-INT-06 pass).
5. Visual inspection in renders for holes/artifacts.

### Required screenshots (post-correction)
- `CAM_top_down.png`
- `CAM_front_south.png`
- `CAM_side_east.png`
- `CAM_perspective.png`

### Regression checks
- No new non-manifold edges introduced in previously clean walls.
- Footprint and wall heights unchanged.
- Opening sizes/positions unchanged.
- No visual shading holes in renders.

---

## 4) Review R1 — Tight table-to-partition clearances and marker overlaps

### Findings (audit evidence)
| Area | Measured (planning-level) | Assessment |
|---|---:|---|
| T01 west chair to west inner wall (X=0.2) | 1.575 m | OK |
| T03-T04 chair-to-chair gap | ~1.55 m | OK (aisle) |
| T04-T05 chair-to-chair gap | ~1.55 m | OK |
| Row1-row2 north-south chair gap (T03/T04/T05 north to T06/T07/T08 south) | ~1.65 m | OK |
| T06/T07/T08 north chair backs to Z=13 partition south face (Y=12.94) | ~1.17 m | Tight (chair pullback toward partition constrained) |
| T12 north chair backs to Z=13 partition south face (Y=12.94) | ~1.115 m | Tight |
| T11-T12 chair-back gap | ~1.15 m | Tight service/circulation gap |
| T09 south chair to south inner wall (Y=0.3 current; 0.2 after C1) | ~1.325 m now; improves to ~1.425 m after C1 | OK / improves |
| Clearance marker overlaps (e.g., T03/T04) | Markers overlap | Visual-only marker issue; actual chair gap ~1.55 m |

### Affected objects
- Tables/chairs: `table_T06/T07/T08/T11/T12` and their chairs/clearance markers.
- Partition reference: `int_z13_west/mid/pass_segment/east` (south face Y~12.94).
- Clearance markers: `table_T03_clearance`..`table_T08_clearance`, `table_T11_clearance`, `table_T12_clearance`.

### Proposed change (after approval, optional/minor)
- **No table moves proposed now** (would affect approved starting positions). Keep positions unless human review requests adjustment.
- If adjustment requested: move T06/T07/T08 south by 0.10–0.15 m (to ~Y=10.65) and/or move T12 south by 0.10 m, while preserving aisle and chair counts/capacities. This requires human approval because it changes indicative positions.
- For marker overlap: keep markers as visual aids but **document clearly** that markers are not collision/circulation proof. Optionally reduce marker size to chair-envelope-only in future stage (not required now).

### Potential impact
- Moving tables affects chair positions, clearance markers, circulation aisles, and table metadata JSON/report.
- Must preserve 12 tables / 48 seats / zone assignments.

### Validation procedure (if changes authorized)
1. Re-measure chair-to-wall/partition clearances.
2. Re-measure chair-to-chair aisles.
3. Confirm no chair intersects wall/partition/table.
4. Update `restaurant-tables.blockout.json` and verification/report.

### Required screenshots (if changed)
- `CAM_top_down.png`, `CAM_main_dining.png`, `CAM_private_dining.png`, `CAM_perspective.png`.

### Regression checks
- Table count/capacities/IDs unchanged.
- Main aisle remains >= 1.2 m where intended.
- No furniture intersects walls.

**Decision required:** accept current tight clearances as blockout-tolerable, or authorize minor table nudges.

---

## 5) Review R2 — Door-swing clearance (unresolved)

### Findings
- No door leaves/swing solids are modeled. Openings/frames exist only.
- Script/report notes door swings in planning, but no 3D swing validation was performed.
- Audit marked door swing as PARTIAL/NOT TESTED.

### Affected objects / openings
- `D-ENT-01_frame` (main entrance), `D-EXT-02_frame`, `D-EXT-03_frame`
- `D-INT-05_frame` (service door), `D-INT-06_frame` (pass), `D-INT-07_frame`, `D-INT-08_frame`, `D-INT-09_frame`
- `D-INT-10_frame`, `D-INT-11_frame`, `D-INT-12_frame`, `D-INT-13_frame` (restroom)
- D-INT-01/02/03/04 are openings (no door leaves) — screen at D-INT-04 is the relevant element.

### Proposed change (after approval)
- Do **not** model detailed doors in this correction pass unless explicitly authorized.
- Add simple swing-arc markers (non-rendered) or document swing envelopes in plan/report for validation.
- Minimum check set (if authorized):
  - D-ENT-01 inward swing into reception: confirm no conflict with reception counter queue zone.
  - D-INT-05 swings into kitchen (per plan): confirm no conflict with service counter.
  - D-INT-07/08/09 swing directions: confirm no blocking of BOH corridor minimum path.
  - D-INT-10/11 into vestibule; D-INT-12/13 outward/sliding per plan (accessible-candidate note) — verify vestibule space.
  - D-EXT-02/03 outward swings (exterior) — note exterior landing not modeled.

### Potential impact
- Adding swing markers changes scene objects/count only; no geometry impact.
- Real door leaves would affect circulation and require design decisions.

### Validation procedure
- Measure swing arc radius (door width) against nearby objects/walls.
- Confirm planned swing direction does not obstruct primary circulation.

### Required screenshots (if modeled)
- Top-down with swing markers visible (non-render working screenshot) + normal renders.

### Regression checks
- No opening dimensions changed.
- No furniture moved unless conflict found and approved.

**Decision required:** whether Stage 2 correction includes door-swing markers or defers to Stage 3.

---

## 6) Review R3 — Restroom accessibility (unverified)

### Findings
- Restroom blockout exists: 2 WC compartments, 2 basins, vestibule, door gaps/frames.
- Audit: accessible-candidate WC-1 only as planning label; no accessibility compliance proof.
- No grab bars, no turning-clearance solid test, no maneuvering simulation, no door-leaf swing validation.

### Affected objects
- `wc1_toilet`, `wc1_basin`, `wc2_toilet`, `wc2_basin`
- `rest_partition_x25`, `rest_partition_z39_left/mid/right`
- `D-INT-10_frame`, `D-INT-11_frame`, `D-INT-12_frame`, `D-INT-13_frame`

### Proposed change
- **No accessibility compliance claim.** Keep designation as "accessible-candidate (planning only, unverified)".
- If human requests further planning (not compliance): add non-rendered 1500 mm turning circle marker and door-swing markers inside restroom to visualize constraints.
- Any real accessibility assessment requires local code/jurisdiction criteria and professional review.

### Validation procedure (planning-only)
- Confirm compartment internal dims from partition bboxes.
- Confirm door gaps remain 0.9 m.
- Confirm basin/toilet do not intersect partitions.

### Required screenshots
- Top-down close crop (if added later) plus normal top-down.

### Regression checks
- Restroom partition positions unchanged.
- No plumbing/fixture compliance claims added.

**Decision required:** none unless user wants planning-level turning/swing markers.

---

## 7) Implementation order (after explicit authorization)

1. **C1 first (wall thickness):** fix root cause in script; regenerate blockout; verify all 4 exterior walls/foundation footprint/height/openings.
2. **C3 cleanup pass:** recheck non-manifold edges after rebuild; clean remaining artifacts minimally.
3. **C2 D-INT-04:** apply approved passable screen option; verify opening unchanged.
4. **R1/R2/R3 optional items:** only if authorized (table nudges, swing markers, restroom markers).
5. **Re-run verification script/query:** regenerate `blender-verification.json` and summary.
6. **Regenerate renders** (required evidence).
7. **Update report + audit response** with before/after evidence.
8. **Human review gate** before any Stage 3.

---

## 8) Validation matrix to execute after approval

| ID | Check | Method | Pass criteria |
|---:|---|---|---|
| V1 | South exterior wall thickness | Blender bbox/dim | 0.20 m, Y 0.0..0.2 |
| V2 | North exterior wall thickness | Blender bbox/dim | 0.20 m, Y 17.8..18.0 |
| V3 | West/East exterior wall thickness | Blender bbox/dim | 0.20 m unchanged |
| V4 | Footprint | floor/wall bbox | exact 25.0×18.0 |
| V5 | Wall height | bbox/dim | 3.6 m all exterior walls |
| V6 | D-INT-01 opening | segment gap | 3.0 m |
| V7 | D-INT-04 opening | segment gap | 3.0 m |
| V8 | D-INT-04 passable screen | panel bboxes + visual | >=1 clear pass-through bay; no full blockage |
| V9 | D-INT-06 pass | frame/segment/opening | 2.0 m |
| V10 | D-EXT-02/03 present | frame/object + cutout | present, dims unchanged |
| V11 | Table/chair counts | object query | 12 tables, 48 chairs |
| V12 | Table positions | object query vs JSON | unchanged unless authorized |
| V13 | Non-manifold edges | bmesh audit | 0 on affected objects (or documented residuals) |
| V14 | Renders regenerated | file presence/visual | 4 required + supplementary |
| V15 | No compliance claims added | report review | accessibility/fire/egress remain NOT TESTED |

---

## 9) Decisions requiring human approval

1. **C1 implementation method:** fix script + regenerate blockout (preferred, reproducible) vs manual .blend edit. Regeneration may reset minor scene details; must be controlled.
2. **C2 screen option:** Option A (recommended: 2 fixed panels + 1 clear pass-through bay), Option B, or Option C.
3. **C2 pass-through location:** which bay is left open (north/south/center) for best circulation/privacy balance.
4. **R1 table nudges:** keep current tight positions vs authorize minor southward nudges for T06-T08/T12.
5. **R2 door-swing markers:** include in correction pass or defer.
6. **R3 restroom markers:** include planning-only turning/swing markers or defer.
7. **Scope of regeneration:** regenerate only corrected objects vs full Stage 2 rebuild from script (full rebuild preferred for consistency but needs confirmation).
8. **Acceptance of residual non-manifold issues:** if any remain after cleanup, whether they block Stage 2 approval.

---

## 10) Stop / gate

This plan is complete. **No implementation performed.**  
Awaiting explicit human authorization to begin Stage 2 corrections. Stage 3 remains NOT AUTHORIZED.
