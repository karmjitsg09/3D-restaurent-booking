# Stage 2E — Visual Acceptance Review (READ-ONLY)

**Project:** `E:\cafe 3d booking application`  
**Report date:** 2026-12-24  
**Type:** Documentation-only visual acceptance review — consolidates user-provided written render descriptions with independently verified implementation evidence  
**Status:** **Stage 2E technical implementation: PASS · Stage 2E visual acceptance: PARTIAL · Stage 2 final acceptance: PENDING · Stage 3: NOT AUTHORIZED**  
**Gates:** Stage 2 final approval: **PENDING HUMAN APPROVAL** (not granted) · Stage 3: **NOT AUTHORIZED** (not started)  
**Compliance disclaimer:** No accessibility, fire, structural, egress, or building-code compliance is claimed, verified, or assumed.

---

## 1) Scope and read-only declaration

This report creates **only** `docs/stage-2/STAGE_2E_VISUAL_ACCEPTANCE_REVIEW.md`. It is a documentation-only task.

**Boundaries honored:**
- `blender/scripts/stage2_blockout.py` and `blender/restaurant_stage2_blockout.blend` were **read only** (hash operations only; neither file was opened for saving, modified, or saved).
- No light was added, removed, repositioned, or tuned; no camera, geometry, material, furniture, world setting, exposure, AgX, or gamma change.
- No render was regenerated or overwritten; no evidence, render, or backup was deleted, renamed, or overwritten.
- No application, database, backend, deployment, or configuration file was modified.
- No Git commit or push; Stage 3 not begun.
- **No direct image inspection is claimed.** The nine Stage 2E assessments below are **user-provided written observations**, not independently verified pixel observations by this session's model.

**Evidence categories used throughout this report (kept strictly separate):**
| Category | Meaning |
|---|---|
| **Independently verified** | Reproducible file/Blender snapshot comparison or SHA-256 check on local files |
| **Programmatically measured** | Pixel-statistic computation from local PNG files (luminance/percentiles/histograms), not by-eye inspection |
| **User-described** | Written assessment supplied by the human reviewer; not independently verified pixel observation |
| **NOT TESTED** | Not evaluated; requires direct human visual inspection, qualified professional review, or a deferred stage |

---

## 2) Source documents inspected

All required sources were read before writing:

1. `docs/stage-2/STAGE_2E_WINDOW_LIGHTING_INVESTIGATION.md` — read-only root-cause investigation and proposed single-light settings / V1–V8 verification criteria.
2. `docs/stage-2/STAGE_2E_LIGHTING_IMPLEMENTATION_REPORT.md` — **source of truth** for Stage 2E implementation facts, measured render results, hashes, and V1–V8 statuses.
3. `docs/stage-2/STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` — independent camera-only audit, geometry preservation, all nine Stage 2C render hashes, and residual limitations.
4. `docs/stage-2/STAGE_2_FINAL_ACCEPTANCE_REVIEW.md` — consolidated Stage 2 acceptance preparation, A-01..A-11 matrix, VQ limitations, compliance disclaimers.
5. `docs/stage-2/STAGE_2D_VISUAL_REVIEW_FINDINGS.md` — nine preliminary human contact-sheet verdicts on Stage 2C renders and read-only camera/lighting investigation.
6. Supporting historical reports checked for consistency: `STAGE_2C_CAMERA_IMPLEMENTATION_REPORT.md`, `STAGE_2D_CAMERA_IMPLEMENTATION_REPORT.md`, `STAGE_2_FINAL_INDEPENDENT_AUDIT.md`, `STAGE_2_CORRECTION_IMPLEMENTATION_REPORT.md`.

### 2.1 Fresh read-only hash verification performed in this review

| Artifact | SHA-256 (freshly computed) | Match to reported Stage 2E state |
|---|---|---|
| `blender/restaurant_stage2_blockout.blend` | `8d38121e650072eae0a1bdc234e0a7a2169bf6f6996bccd7f16697eae177a2a5` | **MATCH** (Stage 2E implementation) |
| `blender/scripts/stage2_blockout.py` | `87687acb88e9f024ed0f1def50b69589e521e030d4b23855dd6e73aaa1b563a1` | **MATCH** (Stage 2E implementation) |
| `blender/backups/restaurant_stage2_blockout.pre-stage2e.20261224_205113.blend` | `6896ea9530aeb850cca558ac6bdf0f6b3611885737d586c0b1cda8ede2b215d5` | **MATCH** (Stage 2D baseline) |
| `blender/scripts/backups/stage2_blockout.pre-stage2e.20261224_205113.py` | `5e4552e8a227e50224a84044308a62ae383f9c66a70d4f77021965f89d8f1b09` | **MATCH** (Stage 2D baseline) |

All nine Stage 2E PNG hashes match `STAGE_2E_LIGHTING_IMPLEMENTATION_REPORT.md` §8; all nine Stage 2C and nine Stage 2D PNG hashes match their respective historical reports (**18/18 unchanged**). `git status --short` = `?? blender/`, `?? docs/` (no commits or pushes).

---

## 3) User-provided nine-render descriptions (Stage 2E)

The following status labels are **user-provided visual observations** of the nine Stage 2E renders in `docs/stage-2/renders_stage2e/`. They are **not independently verified pixel observations** by this session's model, and they do **not** constitute direct full-resolution image inspection.

| Render | Description-based assessment |
|---|---|
| `CAM_entrance` | **PROVISIONAL PASS** |
| `CAM_front_south` | **PROVISIONAL PASS** |
| `CAM_iso_overview` | **PROVISIONAL PASS** |
| `CAM_main_dining` | **PROVISIONAL PASS** |
| `CAM_perspective` | **PROVISIONAL PASS** |
| `CAM_private_dining` | **PROVISIONAL PASS** |
| `CAM_side_east` | **PROVISIONAL PASS** |
| `CAM_top_down` | **PARTIAL** |
| `CAM_window_dining` | **PARTIAL** |

**Interpretation and limits:** The descriptions indicate generally readable architectural composition across the nine views, with `CAM_top_down` and `CAM_window_dining` still showing limitations. However, **written descriptions cannot establish actual pixel-level quality, natural light distribution, clipping, or visual artifacts** (e.g. shadow-map banding, edge aliasing, blown highlights, subtle wall/frame defects). Consequently these labels are recorded as **provisional, user-described** evidence only; the formal human visual inspection criterion **V7 remains NOT TESTED**, and window-dining human visual quality remains **NOT TESTED** in the acceptance matrix below.

---

## 4) Measured Stage 2E render results (source of truth: implementation report)

All values below are **programmatically measured** (luminance statistics on 1920×1080 PNGs in `docs/stage-2/renders_stage2e/`), not by-eye observations. Stage 2D values are the pre-Stage-2E baseline.

### 4.1 Window dining (`CAM_window_dining.png`)

| Metric | Stage 2D baseline | Stage 2E measured | Direction |
|---|---:|---:|---|
| Mean brightness | 55.06 | **97.33** | +42.27 |
| Standard deviation | 17.24 | **29.31** | +12.07 |
| Median | 53.2 | **97.7** | +44.5 |
| P95 | 74.1 | **135.8** | +61.7 |
| P95−P5 | 44.7 | **90.1** | +45.4 |
| Pixels below 40 | 11.1% | **1.35%** | −9.75 pp |
| Largest 32-bin share | 77.97% | **31.70%** | −46.27 pp |
| Clipping (luminance ≥245 or any RGB channel ≥250) | 0.000% | **0.000%** | none |

### 4.2 Spill measurements (Stage 2E vs Stage 2D)

| Camera | Mean brightness delta | Other reported spill metrics |
|---|---:|---|
| `CAM_private_dining` | **+3.56** | `>160` pixels **+3.95 pp** (within V6 private-dining tolerance) |
| `CAM_top_down` | **+4.33** | **Exceeds predicted ≤3 threshold by 1.33** (V6 PARTIAL) |
| `CAM_iso_overview` | **+2.03** | within ≤3 |
| `CAM_perspective` | **+1.42** | within ≤3 |
| `CAM_main_dining` | **+0.08** | within ≤3 |
| `CAM_entrance` | **unchanged (+0.00)** | within ≤3 |
| `CAM_front_south` | **unchanged (+0.00)** | within ≤3 |
| `CAM_side_east` | **unchanged (+0.00)** | **pixel-identical** to Stage 2D |

### 4.3 Original implementation verification statuses (preserved verbatim)

| ID | Criterion | Original status | Evidence |
|---|---|---|---|
| **V1** | Scene diff: exactly one approved light added; 0 other changes; 0 mesh issues | **PASS** | §5 below |
| **V2** | `CAM_window_dining` mean 85–115, median 75–105, P95 125–160 | **PASS** | 97.33 / 97.7 / 135.8 |
| **V3** | std ≥28, P95−P5 ≥75, largest 32-wide grey bin <45% | **PASS** | 29.31 / 90.1 / 31.70% |
| **V4** | `<40` ≤4%; `>160` 5–25% | **PARTIAL** | `<40` 1.35% PASS; `>160` **0.29%**, below predicted 5–25% band; no clipping |
| **V5** | Clipping `<1%` on all nine renders | **PASS** | 0.000% on all nine |
| **V6** | Other views: mean \|Δ\| ≤3 (≤8 private dining); private `>160` ≤5 pp | **PARTIAL** | 7/8 cameras within limits; `CAM_top_down` +4.33 exceeds ≤3 by 1.33 |
| **V7** | Human visual review of full-resolution `CAM_window_dining.png` + 9-render contact sheet | **NOT TESTED** | Direct human visual inspection outstanding; only written descriptions supplied |
| **V8** | Prior render hashes unchanged; pre-Stage-2E backups verified | **PASS** | 9/9 Stage 2C + 9/9 Stage 2D PNG hashes unchanged; backups hash-verified |

No PARTIAL or NOT TESTED status has been silently converted to PASS.

---

## 5) Independent implementation verification (separate from visual assessment)

**Independently verified** facts from `STAGE_2E_LIGHTING_IMPLEMENTATION_REPORT.md` and fresh read-only hash checks in §2.1:

- **Exactly one light added:** `LIGHT_fill_window_dining` (`AREA` light at `(19.6, 2.6, 5.5)`, **160 W**, `SQUARE`, `size = 5.0 m`, rotation `(0,0,0)`, white, spread `180.000005°` = float32 π, shadows enabled, no light linking).
- **Scene object count: 167 → 168** (+1 light only); **light count: 3 → 4**.
- **Zero unexpected scene differences** across all objects (transforms, parenting, hide flags, collections, modifiers, constraints, mesh vertex/face SHA-256 signatures, material slots), all 17 materials, and all scene/world/color-management settings vs the pre-Stage-2E backup.
- **154 meshes, zero reported mesh issues** (no empty meshes, no zero-area polygons; script evidence `mesh-quality.json`: 0 non-manifold edges, 0 loose vertices, 0 artifacts).
- **Existing cameras (9), materials (17), world, exposure (`0.0`), AgX (`look None`), and gamma (`1.0`) unchanged**; `ceiling_slab_blockout` remains hidden in render.
- **All 18 previous Stage 2C and Stage 2D render hashes unchanged** (freshly recomputed in this review).
- **Nine new Stage 2E renders at 1920×1080** in `docs/stage-2/renders_stage2e/`; all nine hashes match the implementation report.
- **Pre-Stage-2E backups hash-verified** (`.blend` `6896ea95…`, script `5e4552e8…`, §2.1).
- Script diff = **one added line** in `add_lights_blockout()` after line 678.

These facts establish **technical implementation correctness only**; they do not establish human visual acceptance.

---

## 6) Final acceptance matrix

Allowed statuses: **PASS / FAIL / PARTIAL / NOT TESTED / NOT AUTHORIZED**.

| Category | Status | Evidence and limitations |
|---|---|---|
| **Stage 2 geometry and layout preservation** | **PASS** | 25 × 18 m footprint, 0.20 m exterior / 0.12 m interior walls, 3.6 m wall height, 12 tables / 48 seats, 20 `_frame` placeholders, 154 meshes with 0 issues, opening cutouts and D-INT-04 Option A verified in `STAGE_2_FINAL_ACCEPTANCE_REVIEW.md` and `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md`; Stage 2E diff shows 0 non-light geometry differences. |
| **Stage 2C camera corrections** | **PASS** | `C-CAM-01..08` (6 changed cameras, 3 unchanged) independently verified exact in `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md`; 0 non-camera differences. Visual adequacy of Stage 2C renders remained NOT TESTED and was later superseded by Stage 2D/2E work. |
| **Stage 2D camera corrections** | **PASS** | Exactly three user-approved transforms (`2D-C1`, `2D-C2`, `2D-C3-ALT`) implemented and verified in `STAGE_2D_CAMERA_IMPLEMENTATION_REPORT.md` (max rotation error <0.00005°), 0 other object differences; subsequent user descriptions of the nine Stage 2E views are provisional, not full-resolution sign-off. |
| **Stage 2E single-light implementation** | **PASS** | §5: one `AREA` light `LIGHT_fill_window_dining` at `(19.6, 2.6, 5.5)`, 160 W, size 5; 167→168 objects, 3→4 lights; 0 unexpected differences; backups hash-verified (V1, V8 PASS). |
| **Window-dining quantitative improvement** | **PASS** | §4.1: mean 55.06→97.33, std 17.24→29.31, median 53.2→97.7, P95 74.1→135.8, P95−P5 44.7→90.1, `<40` 11.1%→1.35%, largest 32-bin 77.97%→31.70%, 0.000% clipping; V2/V3/V5 PASS. **Caveat:** V4 remains PARTIAL (`>160` 0.29% vs predicted 5–25% band, with no clipping). |
| **Window-dining human visual quality** | **NOT TESTED** | Direct full-resolution visual inspection not performed; user-provided description for `CAM_window_dining` is **PARTIAL**. Written description does not establish pixel-level quality, natural light distribution, or artifacts; V7 NOT TESTED. |
| **Top-down light spill** | **PARTIAL** | `CAM_top_down` mean delta **+4.33** exceeds the predicted ≤3 threshold by 1.33 (V6 PARTIAL); user-provided description for `CAM_top_down` is also **PARTIAL**. No exposure or scene change contributed; spill is direct visibility of the newly lit window-dining zone. |
| **Other eight views preservation** | **PARTIAL** | 7/8 other views within V6 thresholds (`private_dining` +3.56 / +3.95 pp `>160`; `iso_overview` +2.03; `perspective` +1.42; `main_dining` +0.08; `entrance`/`front_south` unchanged; `side_east` pixel-identical), but `CAM_top_down` +4.33 exceeds ≤3; seven cameras carry user **PROVISIONAL PASS** descriptions that are not independently verified pixel observations. |
| **Restroom/accessibility compliance** | **NOT TESTED** | No accessibility review or certification performed; planning-level geometry (including 0.90 m doors, 0.92 m clear pass-through face-to-face) is **not** an accessibility compliance finding. |
| **Building-code/fire/egress/structural compliance** | **NOT TESTED** | No code, fire, egress, or structural review performed or claimed in any Stage 2 report. |
| **Final Stage 2 approval** | **NOT TESTED** | **PENDING explicit human approval** — not approved. Technical implementation checks PASS, but V4/V6 PARTIAL, V7 NOT TESTED, and compliance items NOT TESTED remain open. |
| **Stage 3 authorization** | **NOT AUTHORIZED** | Stage 3 not requested, not started, and not authorized. |

**No FAIL was found on the approved Stage 2E change itself.**

---

## 7) Missing, contradictory, or unresolved evidence

**Missing evidence (not invented):**
1. **Direct full-resolution human visual inspection** of `docs/stage-2/renders_stage2e/CAM_window_dining.png` and the nine-render contact sheet (V7 **NOT TESTED**). User-written descriptions are preliminary observations only.
2. **No pixel-level verification of natural light distribution, clipping appearance, shadow artifacts, or subtle geometry defects from visual inspection** — only programmatic luminance statistics exist.
3. **No qualified professional compliance review** for restroom/accessibility, fire, egress, building-code, or structural requirements (all **NOT TESTED**).
4. **No explicit human Stage 2 final approval** (PENDING) and **no Stage 3 authorization**.

**Documented deviations (not contradictions):**
- **V4 PARTIAL:** `>160` share in `CAM_window_dining` is 0.29%, below the *predicted* 5–25% band, while brightness/contrast targets and clipping checks passed.
- **V6 PARTIAL:** `CAM_top_down` mean delta +4.33 exceeds the predicted ≤3 threshold by 1.33.
- `spread_deg = 180.000005` on the added light is Blender's float32 π, identical to the two existing AREA lights.
- **Historical documentation typo (already resolved):** `STAGE_2_FINAL_INDEPENDENT_AUDIT.md` prose mentions "19 frame objects" while listing 20; `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md` §2.4 confirms the actual count is **20** and that all are unchanged. No Stage 2E contradiction.

**No contradictory implementation evidence found:** final `.blend`/script hashes, pre-Stage-2E backup hashes, nine Stage 2E render hashes, and 18 prior Stage 2C/2D render hashes all match their reported values.

**Unresolved risks and limitations (by design, outside this task):**
- Opaque solid `_frame` boxes (`MAT_frame_glass_blockout`, α = 1.0) still fill window/door opening volumes; `CAM_window_dining` shows 0.0% sky/exterior. The 3.6 m south wall and opaque frames remain the dominant daylight blockers; hollowing frames alone would not light `T09/T10`.
- Elevation views (`CAM_front_south`, `CAM_side_east`) still cannot show 0.20 m wall depth or true open glazing.
- Blockout lighting only — no physical luminaire geometry at `z = 5.5`; EEVEE `shadow_ray_count = 1`, `shadow_step_count = 6` may show soft contact shadows; no visual artifact check performed.
- `CAM_private_dining` already has 40.35% `>160` pixels (though 0.000% clipping); spill increased +3.95 pp.
- Residual Stage 2C/2D framing limitations (south footprint corner crops in overview perspectives, partition occlusions, `T01`/`T02` outside `CAM_main_dining`) remain unchanged.

**Change-control position on further lighting work:** **No additional light tuning is justified by the available evidence.** Do not recommend or perform another lighting change (including the 140–180 W tuning band), exposure/AgX change, or geometry change without a **separate investigation and explicit user approval**. Available backups (`restaurant_stage2_blockout.pre-stage2e.20261224_205113.blend` and `stage2_blockout.pre-stage2e.20261224_205113.py`) support rollback if explicit approval later directs it.

---

## 8) Change-control status

| Control item | Status |
|---|---|
| Only this Markdown report created | **CONFIRMED** |
| `.blend` and script hashes unchanged during this documentation task | **CONFIRMED** (`8D38121E…` / `87687ACB…` before and after) |
| No light, camera, geometry, material, furniture, world, exposure, AgX, or gamma modification | **CONFIRMED** |
| No render regenerated or overwritten; no evidence/backup deleted, renamed, or overwritten | **CONFIRMED** |
| No application, database, backend, deployment, or configuration modification | **CONFIRMED** |
| No Git commit or push (`git status --short` = `?? blender/`, `?? docs/`) | **CONFIRMED** |
| Stage 2 final approval | **PENDING — not approved** |
| Stage 3 | **NOT AUTHORIZED — not started** |

---

## 9) Final verdict

**Stage 2E technical implementation: PASS.**

**Stage 2E visual acceptance: PARTIAL.**

**Stage 2 final acceptance: PENDING.**

**Stage 3: NOT AUTHORIZED.**

The user-provided descriptions are useful preliminary observations but do not constitute direct image inspection. No additional light tuning is justified by the available evidence; any further lighting change requires a separate investigation and explicit approval.

**STOPPED — awaiting explicit user approval.**
