# Stage 2E — Approved Single-Light Implementation & Verification Report

**Project:** `E:\cafe 3d booking application`  
**Date:** 2026-12-24  
**Scope:** One user-approved `AREA` light (`160 W`, `SQUARE 5.0 m` at `(19.6, 2.6, 5.5)`) + nine 1920×1080 renders in `docs/stage-2/renders_stage2e/`  
**Status:** **IMPLEMENTED AND PROGRAMMATICALLY VERIFIED — AWAITING HUMAN VISUAL REVIEW**  
**Gates:** Stage 2 final approval: **PENDING HUMAN APPROVAL** (not granted) · Stage 3: **NOT AUTHORIZED** (not started)  
**Compliance disclaimer:** No accessibility, fire, structural, egress, or building-code compliance is claimed or verified.

> **Transparency:** Direct visual observation of the nine new PNGs is **NOT TESTED** (no image-input capability in this session). All verdicts below are programmatic (exact light/scene comparison, mesh validation, PNG luminance statistics and hashes). Predicted effects in `STAGE_2E_WINDOW_LIGHTING_INVESTIGATION.md` were **estimates**, and two predicted numeric bands were not met (disclosed in §7); no unauthorized adjustment was made to the approved 160 W setting.

---

## 1) Approved scope

**Explicitly approved and implemented:** the single-light experiment from `docs/stage-2/STAGE_2E_WINDOW_LIGHTING_INVESTIGATION.md` §4.3 — `area("LIGHT_fill_window_dining", (19.6, 2.6, 5.5), 160, 5)`, i.e. one `AREA` light, `160 W`, `SQUARE 5.0 m`, rotation `(0,0,0)`, white `(1,1,1)`, spread `180°`, shadows enabled.

**Explicitly NOT implemented:** tuning band 140–180 W, hollowing of `_frame` objects (`2D-N2`), exposure/AgX/gamma/world/material changes, camera changes, geometry/furniture changes, additional lights, Stage 3, commit/push, deployment, or cleanup.

---

## 2) Pre-implementation safeguards, baseline and backup hashes

- Active project directory: `E:\cafe 3d booking application`; current Blender file: `blender\restaurant_stage2_blockout.blend`.
- `docs/stage-2/STAGE_2E_WINDOW_LIGHTING_INVESTIGATION.md` read before editing; baseline matched expected Stage 2D state exactly → implementation proceeded (no STOP).

| File | SHA-256 | Role |
|---|---|---|
| `blender/restaurant_stage2_blockout.blend` | `6896ea9530aeb850cca558ac6bdf0f6b3611885737d586c0b1cda8ede2b215d5` | Pre-implementation baseline (Stage 2D) |
| `blender/scripts/stage2_blockout.py` | `5e4552e8a227e50224a84044308a62ae383f9c66a70d4f77021965f89d8f1b09` | Pre-implementation script baseline |
| `blender/backups/restaurant_stage2_blockout.pre-stage2e.20261224_205113.blend` | `6896ea9530aeb850cca558ac6bdf0f6b3611885737d586c0b1cda8ede2b215d5` | **Backup, hash-verified identical** |
| `blender/scripts/backups/stage2_blockout.pre-stage2e.20261224_205113.py` | `5e4552e8a227e50224a84044308a62ae383f9c66a70d4f77021965f89d8f1b09` | **Backup, hash-verified identical** |
| `blender/restaurant_stage2_blockout.blend` | `8d38121e650072eae0a1bdc234e0a7a2169bf6f6996bccd7f16697eae177a2a5` | Post-implementation (Stage 2E) |
| `blender/scripts/stage2_blockout.py` | `87687acb88e9f024ed0f1def50b69589e521e030d4b23855dd6e73aaa1b563a1` | Post-implementation script |

**Preservation:** all 9 Stage 2C PNG hashes and all 9 Stage 2D PNG hashes rechecked → **18/18 unchanged**; all prior reports, evidence folders and backups untouched.

---

## 3) Exact change made

Added **one line** to `add_lights_blockout()` in `blender/scripts/stage2_blockout.py` after line 678:

```diff
     sun("LIGHT_sun_blockout", (10, -10, 20), 2.5)
     area("LIGHT_fill_main", (8.5, 9.0, 5.5), 250, 6)
     area("LIGHT_fill_private", (21.0, 9.0, 5.5), 180, 4)
+    area("LIGHT_fill_window_dining", (19.6, 2.6, 5.5), 160, 5)
```

Verified `LIGHT_fill_window_dining` object properties in the final `.blend`:

| Property | Approved | Verified | Match |
|---|---|---|---|
| Type | `AREA` | `AREA` | PASS |
| Location | `(19.6, 2.6, 5.5)` | `(19.6, 2.6, 5.5)` | PASS |
| Rotation XYZ° | `(0, 0, 0)` | `(0, 0, 0)` | PASS |
| Energy | `160 W` | `160.0` | PASS |
| Shape / size | `SQUARE`, `5.0 m` | `SQUARE`, `size = 5.0` (`size_y = 0.25` unused) | PASS |
| Color | `(1, 1, 1)` | `(1.0, 1.0, 1.0)` | PASS |
| Spread | `180°` | `180.000005°` (float32 π, identical to existing AREA lights) | PASS |
| Shadows / linking | enabled / none | `use_shadow = True`, `light_linking = None` | PASS |
| Collection | Lighting | `['Lighting']` | PASS |

---

## 4) Scene-object comparison against backup baseline

Independent read-only Blender snapshot comparison of every object (transform, parent, hide flags, collections, modifiers, constraints, mesh vertex/face SHA-256 signature, material slots), all lights, all 17 materials/node values, and all scene/world/color-management/render settings:

| Check | Result |
|---|---|
| Object count | `167` → `168` (**+1**: `LIGHT_fill_window_dining`) |
| Light count | `3` → `4` (all 3 pre-existing lights **identical**: `LIGHT_sun_blockout` 2.5, `LIGHT_fill_main` 250 W/6 m, `LIGHT_fill_private` 180 W/4 m) |
| Unexpected changed/added/removed objects | **0** (`[]`) |
| Cameras (9), meshes (154), materials (17), parenting, modifiers, visibility | **0 differences** |
| Scene / world / color management | **0 differences** — `BLENDER_EEVEE_NEXT`, `1920×1080 @100%`, 64 TAA samples, `AgX`, look `None`, `exposure 0.0`, `gamma 1.0`, `use_curve_mapping False`, world `(0.050876,0.050876,0.050876)` strength `1.0`, `ceiling_slab_blockout` hidden |

---

## 5) Blender validation

- Blender 4.5.10 LTS `--background` build/render completed with **no errors**; `STAGE2_BLOCKOUT_COMPLETE`, `TABLES=12`.
- Fresh mesh validation on final `.blend`: **154 mesh objects, 0 issues** (no empty meshes, no zero-area polygons).
- Script-generated `mesh-quality.json`: `cleanup_performed = []`, `after_cleanup` = 154 objects, **0 non-manifold edges, 0 loose vertices**, `remaining_artifacts = []`.
- `blockout-summary.json`: 25 × 18 m footprint, 0.20 m exterior / 0.12 m interior walls, 3.6 m wall height, 12 tables / 48 seats unchanged.

---

## 6) New renders, hashes and objective check results (V2–V6)

All nine renders generated into `docs/stage-2/renders_stage2e/` from the final `blender/restaurant_stage2_blockout.blend` (`1920×1080`, PNG metadata `File` points to the final `.blend`); no prior render directory overwritten.

| Render (`docs/stage-2/renders_stage2e/`) | SHA-256 | Mean (Δ vs 2D) | Std (Δ) | Median | P95 | P95−P5 | `<40` | `>160` | Clip ≥245 / any ch ≥250 | Largest 32-bin |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `CAM_top_down.png` | `dac5ca7b8f719e8ecbd90897ffd9a6592d97fdd7213b7212630fdf861cc07795` | 86.90 (**+4.33**) | 40.95 (+0.93) | 59.0 | 160.1 | 122.1 | 6.07% | 5.09% | 0.000% / 0.000% | 54.49% |
| `CAM_front_south.png` | `b68504bb335ec51706a90300a7d80df443765326538eee928b5779979af0baee` | 74.26 (+0.00) | 33.29 (+0.00) | 59.0 | 148.4 | 90.4 | 0.00% | 0.00% | 0.000% / 0.000% | 81.06% |
| `CAM_side_east.png` | `40fd0314fce346be217bd5fa3fa73699d262c3da1c348a2d41bc380c95e63289` | 78.67 (+0.00) | 35.22 (+0.00) | 59.0 | 143.4 | 85.4 | 0.01% | 0.00% | 0.000% / 0.000% | 74.73% |
| `CAM_perspective.png` | `a9cd75b05585a98f671db1e810d52909b8970e376b00114c80473305da5c7bef` | 78.24 (+1.42) | 37.20 (+0.75) | 59.0 | 157.3 | 108.1 | 1.41% | 3.97% | 0.000% / 0.000% | 68.33% |
| `CAM_iso_overview.png` | `434d5f250c94c5464376c7926e041ac2a7214f20d27202aac791a4073af88d8d` | 81.73 (+2.03) | 38.83 (+0.70) | 59.0 | 159.1 | 110.0 | 1.73% | 4.84% | 0.000% / 0.000% | 61.64% |
| `CAM_entrance.png` | `5eba471c6027fae816619dac62d11b95302969201f238ab46d3f89d62c274a4c` | 118.83 (+0.00) | 46.11 (+0.00) | 132.1 | 179.1 | 128.6 | 3.53% | 24.34% | 0.000% / 0.000% | 27.40% |
| `CAM_main_dining.png` | `d897171a9333eae7b46a295b5a148d78fe508eaf0ed95f73e16ebb1b5b7a678b` | 110.59 (+0.08) | 47.99 (−0.00) | 107.1 | 180.4 | 155.3 | 8.56% | 20.12% | 0.000% / 0.000% | 20.35% |
| `CAM_private_dining.png` | `f78d3afec25540282a3a47aeb8b614c77ecfbde5fd921a22a84ff5e323f80ffc` | 127.83 (**+3.56**) | 46.92 (−0.01) | 151.5 | 178.4 | 120.4 | 0.63% | 40.35% (+3.95 pp) | 0.000% / 0.000% | 40.37% |
| **`CAM_window_dining.png`** | **`f7f575831bb2baa38cd2374fc0727f0ff0778473017eefbcb722d246c04e4b26`** | **97.33 (+42.27)** | **29.31 (+12.07)** | **97.7** | **135.8** | **90.1** | **1.35%** | **0.29%** | **0.000% / 0.000%** | **31.70%** |

**`CAM_window_dining` improvement:** mean 55.06 → **97.33** (+42.27), std 17.24 → **29.31** (+12.07), median 53.2 → **97.7**, P95 74.1 → **135.8**, P95−P5 ≈44.7 → **90.1**, `<40` 11.1% → **1.35%**, largest 32-wide grey bin 77.97% → **31.70%**, **0.000% clipping**.

**Spill summary:** `CAM_private_dining` +3.56 mean and +3.95 pp `>160` (within V6 tolerance); `CAM_top_down` +4.33 mean (exceeds V6 ≤3 threshold — see §7); `CAM_iso_overview` +2.03; `CAM_perspective` +1.42; `CAM_main_dining` +0.08; `CAM_entrance`, `CAM_front_south`, `CAM_side_east` ≈0.00 (east elevation pixel-identical).

---

## 7) Requirement verification matrix (V1–V8) and deviations

| ID | Criterion from `STAGE_2E_WINDOW_LIGHTING_INVESTIGATION.md` §8 | Status | Measured evidence |
|---|---|---|---|
| **V1** | Scene diff: exactly one added `LIGHT_fill_window_dining` with approved settings; 0 other changes; 0 mesh issues | **PASS** | §3, §4, §5 (`spread 180.000005°` = float32 π, matches existing AREA lights) |
| **V2** | `CAM_window_dining` mean 85–115, median 75–105, P95 125–160 | **PASS** | 97.33 / 97.7 / 135.8 |
| **V3** | std ≥28, P95−P5 ≥75, largest 32-wide grey bin <45% | **PASS** | 29.31 / 90.1 / 31.70% (baseline 17.24 / ~44.7 / 77.97%) |
| **V4** | `<40` ≤4%; `>160` 5–25% | **PARTIAL** | `<40` **1.35% PASS**; `>160` **0.29%** — below the *predicted* 5–25% band, but no clipping and no over-brightening; highlight share depends on AgX roll-off of mid-grey blockout materials. No power change made without approval. |
| **V5** | Clipping `<1%` (luminance ≥245 or any channel ≥250) on all nine renders | **PASS** | 0.000% on all nine |
| **V6** | Other views: mean |Δ| ≤3 (≤8 for private dining); private `>160` increase ≤5 pp | **PARTIAL** | 7/8 cameras within limits (`private_dining` +3.56, +3.95 pp PASS; `iso_overview` +2.03, `perspective` +1.42, `main_dining` +0.08, `entrance`/`front_south` +0.00, `side_east` 0.00). **`CAM_top_down` +4.33 exceeds ≤3** because the top-down view directly sees the newly illuminated window-dining floor/table area (expected physical spill, +1.33 above threshold). |
| **V7** | Human visual review of full-resolution `CAM_window_dining.png` + 9-render contact sheet | **NOT TESTED** | Awaiting user review |
| **V8** | Prior Stage 2C and Stage 2D render hashes unchanged; pre-Stage-2E backups verified | **PASS** | 9/9 Stage 2C + 9/9 Stage 2D PNG hashes unchanged; backups hash-verified |

**Deviations / unexpected findings (disclosed, no unauthorized repairs):**
1. V4 predicted highlight band (`>160` 5–25%) was **not reached** (0.29%); the brightness/contrast targets V2/V3 and dark-share target passed without any clipping.
2. V6 `CAM_top_down` mean delta **+4.33** exceeded the predicted ≤3 level threshold; this is direct top-down visibility of the newly lit window-dining zone, not an exposure or scene change.
3. `spread_deg = 180.000005` on the new AREA light is Blender's float32 representation of π, identical to `LIGHT_fill_main` and `LIGHT_fill_private`.
4. Residual limitations remain unchanged by design: opaque `_frame` boxes and 0.0% exterior/sky in `CAM_window_dining`, elevation PARTIAL findings, and building-code/accessibility compliance **NOT TESTED**.

**Overall:** **PASS** on implementation/scope/V1/V2/V3/V5/V8; **PARTIAL** on V4 (predicted highlight band) and V6 (`CAM_top_down` mean delta); **NOT TESTED** on V7 human visual review; **FAIL: none** on the approved change itself.

---

## 8) Exact render hashes (`docs/stage-2/renders_stage2e/`)

| Render | SHA-256 |
|---|---|
| `CAM_top_down.png` | `dac5ca7b8f719e8ecbd90897ffd9a6592d97fdd7213b7212630fdf861cc07795` |
| `CAM_front_south.png` | `b68504bb335ec51706a90300a7d80df443765326538eee928b5779979af0baee` |
| `CAM_side_east.png` | `40fd0314fce346be217bd5fa3fa73699d262c3da1c348a2d41bc380c95e63289` |
| `CAM_perspective.png` | `a9cd75b05585a98f671db1e810d52909b8970e376b00114c80473305da5c7bef` |
| `CAM_iso_overview.png` | `434d5f250c94c5464376c7926e041ac2a7214f20d27202aac791a4073af88d8d` |
| `CAM_entrance.png` | `5eba471c6027fae816619dac62d11b95302969201f238ab46d3f89d62c274a4c` |
| `CAM_main_dining.png` | `d897171a9333eae7b46a295b5a148d78fe508eaf0ed95f73e16ebb1b5b7a678b` |
| `CAM_private_dining.png` | `f78d3afec25540282a3a47aeb8b614c77ecfbde5fd921a22a84ff5e323f80ffc` |
| `CAM_window_dining.png` | `f7f575831bb2baa38cd2374fc0727f0ff0778473017eefbcb722d246c04e4b26` |

---

## 9) Rollback (available, not executed)

Hash-verified pre-Stage-2E backups exist at `blender/backups/restaurant_stage2_blockout.pre-stage2e.20261224_205113.blend` (`6896ea95…`) and `blender/scripts/backups/stage2_blockout.pre-stage2e.20261224_205113.py` (`5e4552e8…`). If the human visual review rejects the light or any criterion is deemed a failure, remove the single `area("LIGHT_fill_window_dining", ...)` line and restore from those backups; regenerate evidence into a clearly labelled rollback directory without deleting prior renders, reports, or backups. **No rollback performed**, no commit/push/cleanup, no Stage 2 final approval, and no Stage 3 work.

**STOPPED — awaiting human visual review of `docs/stage-2/renders_stage2e/CAM_window_dining.png` and the nine-render set.**
