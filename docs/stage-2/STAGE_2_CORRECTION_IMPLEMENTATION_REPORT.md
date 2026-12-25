# Stage 2 — Correction Implementation & Validation Report

**Project:** `E:\cafe 3d booking application`  
**Date:** 2026-12-23  
**Status:** STAGE 2 CORRECTIONS IMPLEMENTED AND VALIDATED — **AWAITING HUMAN APPROVAL**  
**Gate:** Stage 2 approval and Stage 3 authorization remain **separate human decisions**. Stage 3 was **NOT** started.  
**Compliance disclaimer:** No accessibility, fire, structural, egress, or building-code compliance is claimed or tested.

---

## 1) Execution boundary and approvals honored

Implemented only the decisions explicitly approved by the human reviewer:

| Decision | Approved requirement | Implementation |
|---|---|---|
| **C1** | Fix root cause in generation script; south/north exterior walls 0.20 m; west/east 0.20 m; exact 25×18 m footprint; 3.6 m height; preserve all approved openings | **Done** — `boolean_diff` solver changed `FAST` → `EXACT`; all 4 exterior walls measured 0.20 m; footprint and openings preserved |
| **C2** | Option A: two fixed steel+glass panels, one clear central pass-through bay between 8.5 m and 9.5 m posts, preserve 3.0 m opening, no compliance claim | **Done** — `D-INT-04_screen_panel_1` (Y≈8.0) and `_3` (Y≈10.0) retained; `_2` removed; central bay clear (0.92 m between 0.08 m posts) |
| **C3** | Investigate and minimally repair non-manifold geometry; preserve dimensions/openings; record remaining artifacts | **Done** — root cause resolved by EXACT solver; minimal cleanup routine added; 0 remaining non-manifold edges / loose verts across 154 mesh objects |
| **R1** | Preserve 12 table positions/rotations, 48 seats; no table moves; document tight clearances and marker overlaps | **Done** — all table specs match original approved JSON; tight clearances and 6 marker-overlap pairs documented with measured values |
| **R2** | Defer door-swing markers/leaves | **Honored** — no door leaves or swing markers added |
| **R3** | Defer restroom accessibility markers; keep unverified | **Honored** — no accessibility markers or claims added |

**Additional defect corrected during controlled regeneration (no approved decision changed):** table child objects (`_base`, `chair_Txx_nn`, `_clearance`) were parented without preserving world transforms, causing doubled world coordinates (e.g., `chair_T01_01` world (4.0, 13.65, 1.175) instead of intended (2.0, 6.45, 0.45)). Fixed with `matrix_parent_inverse = top.matrix_world.inverted()`. This restores the exact approved table/chair/marker layout without changing any table position, rotation, or seat count.

### Restrictions verified
- Original `.blend` and generation script backed up and hash-verified **before** changes.
- Original Stage 2 evidence (renders, verification JSON, table metadata, summary, report, audit, plan) **not overwritten**; corrected outputs written to new paths.
- No booking application, database, backend, or deployment files modified.
- No Git commits pushed. No Stage 3 work started.

---

## 2) Evidence reviewed and produced

### 2.1 Verified backups (created before edits)
Manifest: `docs/stage-2/correction-backup-verification.json`

| Asset | Original | Backup | SHA-256 (original = backup) |
|---|---|---|---|
| Blender project | `blender/restaurant_stage2_blockout.blend` | `blender/backups/restaurant_stage2_blockout.pre-correction.blend` | `3CA98E14D236081EA85A0FF117EDB31587B885A82CFED00BBBB33B357B7002D2` |
| Generation script | `blender/scripts/stage2_blockout.py` | `blender/scripts/backups/stage2_blockout.pre-correction.py` | `FF858C254E2B79865E1B42B600610C7BCA5A78850344CA078825B77598485925` |

Both backups re-hashed after implementation and confirmed unchanged.

### 2.2 Modified / newly produced files
| File | Purpose |
|---|---|
| `blender/scripts/stage2_blockout.py` | Root-cause script fix (EXACT solver), D-INT-04 Option A, mesh audit/minimal cleanup, `--evidence-dir` option, `matrix_parent_inverse` parenting fix. New SHA-256: `956B5F23D93CEE4D4DACB11516412BAEAA1ED8CFFA3D9A8103FC3F28B75FCA17` |
| `blender/restaurant_stage2_blockout.blend` | Controlled Stage 2 regeneration. New SHA-256: `F609938718C82E8408C496B1D5939AC987599EEA030823723A47EAC7154F69E8` |
| `docs/stage-2/renders_corrected/*.png` | 9 regenerated renders (4 required + 5 supplementary), original `renders/` preserved |
| `docs/stage-2/corrected_evidence/blender-verification.json` | Independent read-only Blender scene query of corrected `.blend` |
| `docs/stage-2/corrected_evidence/mesh-quality.json` | Full mesh audit before/after minimal cleanup |
| `docs/stage-2/corrected_evidence/clearance-analysis.json` | World-space chair/marker clearance measurements |
| `docs/stage-2/corrected_evidence/restaurant-tables.blockout.json` | Regenerated table metadata (12 tables, compared to original approved metadata) |
| `docs/stage-2/corrected_evidence/blockout-summary.json` | Regenerated summary |
| `docs/stage-2/correction-backup-verification.json` | Backup hash manifest |
| `docs/stage-2/STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md` | This report |

### 2.3 Original evidence preserved (unchanged hashes)
`docs/stage-2/renders/` (all 9 PNGs), `blender-verification.json`, `restaurant-tables.blockout.json`, `blockout-summary.json`, `stage-2-blockout-report.md`, `STAGE_2_INDEPENDENT_AUDIT.md`, `STAGE_2_CORRECTION_PLAN.md`.

---

## 3) Verification methodology

1. **Root-cause isolation (read-only):** imported generation functions into an in-memory Blender scene and reproduced 0.40 m wall inflation; compared `FAST` vs `EXACT` boolean solvers on an isolated wall/cutter test.
2. **Verified backups:** copied original `.blend` and script, confirmed SHA-256 and byte-length equality.
3. **Controlled regeneration:** ran `stage2_blockout.py` in Blender 4.5.10 LTS headless with `--out`, `--render-dir` (new dir), `--evidence-dir` (new dir).
4. **Independent post-correction query:** opened regenerated `.blend` read-only in Blender and extracted world bounding boxes, dimensions, rotations, opening gaps, screen bboxes, table/chair counts, and bmesh non-manifold diagnostics; compared against original approved table metadata.
5. **Render file validation:** PNG signature/resolution/size, SHA-256 difference vs original renders, and pixel statistics (mean/stddev) to confirm non-blank output.
6. **Clearance computation:** world-space chair/marker bbox distances (planning-level only, not a circulation or code simulation).

---

## 4) Root cause and corrections — evidence

### 4.1 C1 — Exterior wall thickness (root cause confirmed)

**Root cause:** `boolean_diff()` used Blender's `FAST` boolean solver. When opening cutters were coplanar with the wall bottom (`z=0`) and oversized through the wall thickness (`T+0.2`), the `FAST` solver produced broken geometry that expanded south/north wall Y-bounds to the cutter's extent (0.40 m) with 6 non-manifold edges each.

Isolated reproduction (0.20 m wall, one cutter, Y depth 0.40, z 0..2.4):
- `FAST`: dim `(25.0, 0.4, 3.6)`, non-manifold edges `6`
- `EXACT`: dim `(25.0, 0.2, 3.6)`, non-manifold edges `0`

**Fix:** `mod.solver = 'EXACT'` in `boolean_diff()`, with an explanatory comment. No wall coordinates or opening cutter positions/sizes were changed.

**Before → after (world bboxes, metres):**

| Object | Before (audit) | After (corrected) | Result |
|---|---|---|---|
| `wall_ext_south` | dim 25.0×**0.4**×3.6, Y −0.1..0.3 | dim 25.0×**0.2**×3.6, Y 0.0..0.2 | **PASS** |
| `wall_ext_north` | dim 25.0×**0.4**×3.6, Y 17.7..18.1 | dim 25.0×**0.2**×3.6, Y 17.8..18.0 | **PASS** |
| `wall_ext_west` | dim 0.2×17.6×3.6, X 0.0..0.2 | unchanged | **PASS** |
| `wall_ext_east` | dim 0.2×17.6×3.6, X 24.8..25.0 | unchanged | **PASS** |
| `floor_slab` | 25.0×18.0×0.2, X 0..25, Y 0..18 | unchanged | **PASS** |

All four exterior walls: 0.20 m thick, height 3.60 m, footprint exactly 25.0 × 18.0 m.

**Openings verified (wall segment gaps, metres):**
`D-INT-01 = 3.0`, `D-INT-04 = 3.0`, `D-INT-05 = 1.0`, `D-INT-07 = 0.9`, `D-INT-08 = 0.9`, `D-INT-09 = 0.9`. Frame objects for `D-ENT-01`, `D-EXT-02`, `D-EXT-03`, `D-INT-05`, `D-INT-07..13`, `D-INT-06` and `W-01..W-08` are all present at their original coordinates/dimensions. Note: symbolic frame boxes (0.24 m depth on 0.20 m walls) protrude ~0.02 m each side; this is a pre-existing placeholder convention, not an opening or wall-dimension change.

### 4.2 C2 — D-INT-04 Option A central pass-through

| Object | Current location (Blender) | Dimension (m) | World Y span |
|---|---|---|---|
| `D-INT-04_screen_panel_1` | (17.0, 8.0, 1.1) | 0.04×0.96×2.2 | 7.52..8.48 (south bay) |
| `D-INT-04_screen_panel_3` | (17.0, 10.0, 1.1) | 0.04×0.96×2.2 | 9.52..10.48 (north bay) |
| `D-INT-04_screen_panel_2` | — | **removed** | central bay unobstructed |
| `D-INT-04_post_7.5/8.5/9.5/10.5` | X=17.0 | 0.08×0.08×2.3 | retained |

- Structural opening remains 3.0 m (`int_x17_dining_south` max Y 7.5 → `int_x17_dining_north` min Y 10.5).
- Central bay between 8.5 m and 9.5 m posts has **0 panel obstruction**; clear width between 0.08 m posts = **0.92 m** (planning dimension only).
- Industrial steel+glass screen intent retained as two fixed panels + four posts.
- **No accessibility or fire-egress compliance claimed.**

### 4.3 C3 — Mesh quality / non-manifold edges

Audit of all 154 mesh objects in the regenerated `.blend`:
- Non-manifold edges: **0** (previously 6+6+6+9 on `wall_ext_south`, `wall_ext_north`, `wall_ext_east`, `int_z13_pass_segment`).
- Loose vertices: **0**.
- Remaining boolean modifiers: **none** (all applied).
- Minimal cleanup function (`minimal_mesh_cleanup`, remove_doubles at 1e-5 m + loose geometry removal + normal recalc) is present in the script; **no cleanup needed** because EXACT solver produced clean meshes directly (`cleanup_performed: []`). All before/after stats are recorded in `corrected_evidence/mesh-quality.json`; remaining artifacts list is empty.

### 4.4 R1 — Tables, chairs, clearance markers, tight clearances

- **12 table objects** `table_T01`–`table_T12`, **48 separate chair objects**, 12 bases, 12 clearance markers.
- Every table's position, rotation (0,0,0), dimensions (top + base assembly height 0.75 m), and seat count **exactly matches** the original approved `docs/stage-2/restaurant-tables.blockout.json` (comparison field `matches_original_* = True` for all 12 in `corrected_evidence/blender-verification.json`).
- Parenting fix confirmed: world coordinates now equal intended coordinates (e.g., `chair_T01_01` local/world (2.0, 6.45, 0.45); `table_T01_clearance` local/world (2.0, 7.2, 0.01)).
- **Documented tight clearances (unchanged; no tables moved)** from `corrected_evidence/clearance-analysis.json`:
  - T06/T07/T08 north chair backs to Z=13 partition south face (Y=12.94): **1.165 m**
  - T12 north chair backs to Y=12.94: **1.115 m**
  - T11–T12 chair-back gap: **1.150 m**
  - Main dining chair-to-chair aisles: T03–T04 **1.550 m**, T04–T05 **1.550 m**, row1–row2 **1.650 m**
- **Marker overlaps:** 6 overlapping pairs among the 0.9 m visual wire markers (non-rendered aids only; they do not prove usable circulation space). Actual chair-to-chair circulation gaps are larger than marker overlaps imply.

### 4.5 R2 / R3 — Deferred
- No door leaves or swing markers (`NOT TESTED` remains).
- No restroom accessibility markers or compliance claims (`NOT TESTED` remains).

---

## 5) Render verification

Corrected renders: `docs/stage-2/renders_corrected/` (9 PNGs, all 1920×1080, all SHA-256 changed vs original `renders/`).

| Render | Role | Bytes | Pixel mean / stddev (RGB) | Programmatic status |
|---|---|---:|---|---|
| `CAM_top_down.png` | Required top-down | 2,050,593 | mean 95.6/95.0/95.1, std 44.2/43.6/43.4 | **PASS** (valid, non-blank, changed) |
| `CAM_front_south.png` | Required front | 1,317,813 | mean 74.2/74.3/74.2, std 33.3/33.3/33.1 | **PASS** |
| `CAM_side_east.png` | Required side | 1,395,400 | mean 78.6/78.7/78.5, std 35.4/35.3/34.9 | **PASS** |
| `CAM_perspective.png` | Required perspective | 1,801,216 | mean 79.8/79.2/78.7, std 39.9/39.3/38.8 | **PASS** |
| `CAM_iso_overview.png` | Supplementary | 1,941,401 | mean 84.5/83.7/83.1, std 41.8/41.2/40.8 | **PASS** |
| `CAM_entrance.png` | Supplementary | 1,787,204 | mean 119.2/119.0/118.7, std 39.9/39.0/38.0 | **PASS** |
| `CAM_main_dining.png` | Supplementary | 2,259,817 | mean 80.4/78.9/77.6, std 43.1/42.6/42.4 | **PASS** |
| `CAM_private_dining.png` | Supplementary (D-INT-04) | 2,029,276 | mean 135.4/133.6/132.6, std 39.7/39.9/40.0 | **PASS** |
| `CAM_window_dining.png` | Supplementary | 1,990,339 | mean 126.9/140.6/146.1, std 10.7/2.6/1.6 | **PARTIAL** — low-variance bluish image; identical pixel stats to original (pre-existing supplementary camera framing concern) |

**Visual screenshot inspection by human reviewer:** **NOT TESTED** in this automated session (no image-input capability available). Screenshot references for human review: `docs/stage-2/renders_corrected/CAM_top_down.png`, `CAM_front_south.png`, `CAM_side_east.png`, `CAM_perspective.png`, `CAM_private_dining.png`, `CAM_main_dining.png`.

---

## 6) PASS / FAIL / PARTIAL / NOT TESTED matrix

| ID | Validation item | Result | Evidence |
|---:|---|---|---|
| V-01 | Verified backups before changes | **PASS** | `correction-backup-verification.json`, SHA-256 re-verified after implementation |
| V-02 | Original evidence preserved | **PASS** | Original renders/JSON/report/audit/plan hashes unchanged |
| V-03 | Root cause fixed in generation script | **PASS** | `boolean_diff` uses `EXACT`; isolated FAST/EXACT reproduction |
| V-04 | Exact 25 × 18 m footprint | **PASS** | `floor_slab` bbox (0,0,-0.2)–(25,18,0) |
| V-05 | All four exterior walls 0.20 m | **PASS** | South/north 0.2 (were 0.4); west/east 0.2 unchanged |
| V-06 | Wall height 3.6 m | **PASS** | All 4 exterior wall Z dims 3.6 |
| V-07 | Approved door openings preserved | **PASS** | D-INT-01 3.0, D-INT-04 3.0, D-INT-05 1.0, D-INT-07/08/09 0.9; frames present; D-EXT-02/03 present |
| V-08 | D-INT-04 Option A central pass-through | **PASS** | Panel_1 & panel_3 only; 8.5–9.5 bay unobstructed; 0.92 m clear between posts |
| V-09 | No accessibility/fire-egress compliance claimed | **PASS** | Report/script explicitly no claim; central bay labeled planning dimension only |
| V-10 | 12 identifiable tables T01–T12 | **PASS** | Blender object query |
| V-11 | 48 separate chairs | **PASS** | Blender object query |
| V-12 | Original approved table coordinates & rotations | **PASS** | All 12 `matches_original_position/rotation/seats/dimensions = True` |
| V-13 | World-space child placement (bases/chairs/markers) | **PASS** | `matrix_parent_inverse` fix; world == intended local coordinates |
| V-14 | 0.9 m clearance markers | **PASS (visual aids)** | 12 markers, correct size/center/world position, wire/non-render; overlaps documented |
| V-15 | Mesh quality / non-manifold edges | **PASS** | 0 non-manifold edges, 0 loose verts across 154 mesh objects; no remaining modifiers |
| V-16 | Minimal cleanup recorded; no hidden artifacts | **PASS** | `mesh-quality.json` records before/after and empty residuals |
| V-17 | Updated required renders (top/front/side/perspective) | **PASS (programmatic)** | 1920×1080 PNGs, changed hashes, non-blank pixel stats |
| V-18 | Updated supplementary renders | **PARTIAL** | 5 present; `CAM_window_dining.png` low-variance pre-existing framing concern |
| V-19 | Human visual inspection of corrected screenshots | **NOT TESTED** | No image input available in this session; references provided |
| V-20 | Tight table-to-partition clearances documented | **PASS (documented)** | 1.165 m / 1.115 m / 1.150 m; no tables moved (R1) |
| V-21 | Marker overlap documentation | **PASS (documented)** | 6 overlapping pairs; visual-only distinction recorded |
| V-22 | Door-swing clearance | **NOT TESTED** | Deferred per R2; no leaves/swing markers |
| V-23 | Restroom accessibility / fixture compliance | **NOT TESTED** | Deferred per R3; no accessibility claim |
| V-24 | Accessibility / fire / structural / building-code compliance | **NOT TESTED** | Out of scope; not claimed |
| V-25 | Booking app / DB / backend / deployment untouched | **PASS** | All modifications confined to `blender/` and `docs/stage-2/` |

---

## 7) Remaining risks and human decisions

- **Human visual review still required** for `docs/stage-2/renders_corrected/` (especially `CAM_top_down.png` and `CAM_private_dining.png` to confirm D-INT-04 central bay and wall thickness visually).
- **Tight clearances (R1):** T06–T08 north 1.165 m, T12 north 1.115 m, T11–T12 1.150 m accepted as documented blockout conditions; no table moves made.
- **Door swings (R2)** and **restroom accessibility (R3)** deferred; remain unresolved/not tested.
- **`CAM_window_dining.png`** supplementary view has low pixel variance identical to original; camera framing not assessed visually.
- **Symbolic frame boxes** protrude ~0.02 m beyond 0.20 m walls; acceptable blockout placeholder, not a finished opening frame.
- **Stage 2 approval** and **Stage 3 authorization** are separate human decisions and were **not** granted by this implementation.

**Stopped after correction implementation and validation.**
