# Stage 2E — Window Dining Lighting Investigation (READ ONLY)

**Project:** `E:\cafe 3d booking application`  
**Date:** 2026-12-24  
**Type:** Read-only lighting/occlusion investigation + proposed (unimplemented) localized AREA fill  
**Status:** **INVESTIGATION COMPLETE — AWAITING EXPLICIT APPROVAL**  
**Gates:** Stage 2 final approval: **PENDING HUMAN APPROVAL** (not granted) · Stage 3: **NOT AUTHORIZED** (not started)  
**Compliance disclaimer:** No accessibility, fire, structural, egress, or building-code compliance is claimed or verified.

> **Read-only guarantee:** `blender/restaurant_stage2_blockout.blend` (`6896EA95…`) and `blender/scripts/stage2_blockout.py` (`5E4552E8…`), representing the implemented Stage 2D state, were **opened and read only**. **No light was added**, not even temporarily in memory; no object, exposure, gamma, world setting, material, camera, geometry, render, or application file was changed; no renders were regenerated; no commit/push. All candidate irradiance figures come from **analytical Lambertian area-light quadrature + Blender `scene.ray_cast` visibility queries** on the unmodified scene.  
> **Coordinate convention:** Blender world space (`x` = Spec X 0–25 m W–E, `y` = Spec Z 0–18 m S–N, `z` = vertical height, ground = 0). Irradiance figures are Blender-relative W/m²-equivalents, used **comparatively** against existing lit zones, not as absolute photometric lux.  
> **Transparency:** Direct visual observation of any render is **NOT TESTED** (no image-input capability); existing Stage 2D PNG statistics are used as the measured baseline, and all proposed effects are **predictions**, not rendered results.

---

## 1) All existing light objects (exact, freshly extracted)

There are **only three lights** in the entire scene, all unchanged since Stage 2 blockout and Stage 2D:

| Light | Type | Location (m) | Rotation XYZ° | Direction (forward `-Z`) | Energy | Size / geometry | Spread | Shadows |
|---|---|---|---|---|---|---|---|---|
| `LIGHT_sun_blockout` | `SUN` | `(10.0, -10.0, 20.0)` | `(55.0, 10.0, 35.0)` | `(-0.551434, +0.613882, -0.564862)` (toward surface); **toward sun** `(+0.551434, -0.613882, +0.564862)` | `2.5` | angular diameter `0.526°` (`angle = 0.00918 rad`) | n/a | enabled |
| `LIGHT_fill_main` | `AREA` | `(8.5, 9.0, 5.5)` | `(0, 0, 0)` | `(0, 0, -1)` straight down | `250 W` | `SQUARE` `size = 6.0 m` (`size_y = 0.25` unused for SQUARE); footprint `X 5.5–11.5`, `Y 6.0–12.0`, `Z = 5.5` | `180°` (full hemisphere) | enabled |
| `LIGHT_fill_private` | `AREA` | `(21.0, 9.0, 5.5)` | `(0, 0, 0)` | `(0, 0, -1)` straight down | `180 W` | `SQUARE` `size = 4.0 m`; footprint `X 19.0–23.0`, `Y 7.0–11.0`, `Z = 5.5` | `180°` | enabled |

Additional verified light properties: `color = (1, 1, 1)`, no light linking, `hide_render = False` on all three. Sun elevation above horizontal **34.39°**, travelling toward −X, +Y, −Z (i.e. from the south-east above, so rays heading toward the sun climb `Δz = 0.92016 × Δy` toward the south façade).

**Coverage gap:** `LIGHT_fill_main`'s square covers `Y 6–12` and `LIGHT_fill_private`'s square covers `Y 7–11`. The **window-dining zone (`X 15–25, Y 0–5`, tables `T09` at `(17.8, 2.6)` and `T10` at `(21.4, 2.6)`)** has **no dedicated fill light**; `LIGHT_fill_private` is 6.4 m north of `T09/T10` and its 4 m square does not reach `Y = 2.6`.

---

## 2) Why window dining receives insufficient illumination

### 2.1 Quantitative irradiance comparison (existing scene, 12×12 emitter quadrature + ray visibility)

| Sample point (z just above surface) | `LIGHT_fill_main` | `LIGHT_fill_private` | `LIGHT_sun_blockout` | World ambient est. | **Total** |
|---|---:|---:|---:|---:|---:|
| `T09_top` `(17.8, 2.6, 0.76)` | 0.015 | 0.256 | **0.000** | 0.160 | **0.431** |
| `T10_top` `(21.4, 2.6, 0.76)` | 0.001 | 0.342 | **0.000** | 0.160 | **0.502** |
| `window_floor_center` `(19.6, 2.6, 0.01)` | 0.000 | 0.340 | **0.000** | 0.160 | **0.500** |
| `window_south_y1.0` `(19.3, 1.0, 0.76)` | 0.020 | 0.173 | **0.000** | 0.160 | **0.352** |
| `window_east_x23_y2.6` `(23.0, 2.6, 0.76)` | 0.001 | 0.305 | **0.000** | 0.160 | **0.466** |
| `window_north_y4.2` `(19.6, 4.2, 0.76)` | 0.000 | 0.604 | **1.412** | 0.160 | **2.176** |
| `private_floor_center` `(21.0, 9.0, 0.01)` | 0.039 | 1.618 | 0.000 | 0.160 | **1.818** |
| `T11_top` `(20.6, 7.6, 0.76)` | 0.035 | 1.827 | 1.412 | 0.160 | **3.434** |
| `T12_top` `(20.6, 10.8, 0.76)` | 0.026 | 1.698 | 1.412 | 0.160 | **3.297** |
| `main_dining_center` `(8.5, 9.0, 0.76)` | 2.326 | 0.042 | 1.412 | 0.160 | **3.940** |
| `entrance_hall` `(8.0, 4.5, 0.76)` | 1.027 | 0.012 | 1.412 | 0.160 | **2.611** |
| `BOH_corridor` `(12.0, 16.0, 0.76)` | 0.215 | 0.000 | 0.000 | 0.160 | **0.375** |

**Root cause (three compounding factors, no exposure misconfiguration):**

1. **No local area fill:** `T09`/`T10` receive only 0.256 / 0.342 W/m²-equivalent of weak grazing spill from `LIGHT_fill_private` (whose footprint ends at `Y = 7.0`), plus dark world ambient ≈0.160. Their total (0.431 / 0.502) is **7–9× lower** than lit dining surfaces (1.8–3.9).
2. **Sun shadow from the 3.6 m south wall:** with sun elevation 34.39° (`Δz/Δy = 0.92016`) and `wall_ext_south` spanning `Y 0–0.2`, `Z 0–3.6`, the shadow line at table-top height `z = 0.76` is `y = 0.2 + (3.6 − 0.76)/0.92016 = 3.285 m`. At floor level (`z = 0.01`) it is `3.901 m`. Ray casts confirm **0.000 sun** at all window-zone points with `y ≤ 2.6, z = 0.76` (all 7 x-positions `15.5..24.0` blocked); sun only appears from `y = 4.2` onward (1.412 W/m² on unshadowed horizontal surfaces), producing a sharp dim-to-bright gradient across the zone.
3. **Opaque window-frame placeholders** (§6) block the direct sun that would otherwise pass through the cut south-wall openings, and `CAM_window_dining` sees **0.0% sky/exterior** (Stage 2D grid: `wall_ext_south` 21.7%, `W-01/W-03_frame` 6.25% each, floor 10.42%, chairs ~14.2%, empty 0%).

`ceiling_slab_blockout` is `hide_render = True` (`hide_viewport = True`) and is **not** the cause.

---

## 3) World lighting, color management, AgX, exposure, gamma (read only, unchanged)

| Setting | Verified value |
|---|---|
| Render engine | `BLENDER_EEVEE_NEXT`, `1920×1080 @ 100%`, PNG, `film_transparent = False` |
| EEVEE | `taa_render_samples = 64`, `use_shadows = True`, `shadow_ray_count = 1`, `shadow_step_count = 6`, `use_gtao = False`, `use_raytracing = False`, `use_volumetric_shadows = False` |
| World `World` | `Background` color `(0.050876, 0.050876, 0.050876, 1.0)`, strength `1.0`, only `Background` + `World Output` nodes |
| Display device | `sRGB` |
| View transform | **AgX** |
| Look | `None` |
| **Exposure** | **`0.0`** |
| **Gamma** | **`1.0`** |
| Curve mapping | `False` |

**Conclusion:** color management is **global and neutral** — identical across all nine renders. Under AgX / exposure `0.0`, the same Stage 2D renders measure `CAM_private_dining` mean luminance 124.27 (36.4% >160), `CAM_entrance` 118.83 (24.3% >160), `CAM_main_dining` 110.51 (20.1% >160), and **`CAM_window_dining` 55.06 (std 17.24, median 53.2, P95 74.1, 11.1% <40, 0.0% >160, 77.97% in the `[32,64)` bin)**. Raising global exposure would over-brighten the other five/six views and clip private dining; **the defect is localized lighting distribution, not exposure or gamma**.

---

## 4) Evaluation of a localized AREA fill near `(19.6, 2.6, 5.5)`

### 4.1 Geometry / visibility (ray-cast verified, no light added)

- Proposed emitter center `(19.6, 2.6, 5.5)` is above the 3.6 m wall tops, with `ceiling_slab_blockout` hidden in render.
- **42/42** ray casts from the proposed center to sample points across `X 15.5–24.0, Y 1.0–9.0, Z 0.75–1.5` returned **no blocker** (`None`) — unobstructed line of sight into the entire window-dining zone and toward adjacent private dining.
- For a downward-facing square emitter of side `s` at that center, the footprint is `X (19.6 ± s/2)`, `Y (2.6 ± s/2)` at `Z = 5.5`:
  - `s = 4 m` → `X 17.6–21.6`, `Y 0.6–4.6` (covers both table centers, tighter chair margin)
  - `s = 5 m` → `X 17.1–22.1`, `Y 0.1–5.1` (covers both tables + inner chair ring + south wall interior face)
  - `s = 6 m` → `X 16.6–22.6`, `Y −0.4–5.6` (approaches full table clearance bboxes `X 16.3–22.9, Y 1.3–3.9`, but extends outside the south façade and adds more spill north)

### 4.2 Justified power and size (analytical, calibrated to existing fills)

For a downward Lambertian square area emitter, irradiance at a horizontal receiver is
`E = (P / (π·s²)) · ∫∫ (h² / (h² + ρ²)²) dA`, where `P` = power (W), `s` = side (m), `h` = vertical separation. Thus at fixed `P`, larger `s` lowers peak irradiance but widens/softens coverage; at fixed `s`, `E` scales linearly with `P`. Existing `LIGHT_fill_private` (180 W, 4 m) yields 1.618 W/m² at `private_floor_center` (existing total 1.818) — the scene's established **single-fill reference level**.

Per-watt irradiance at key points for the proposed location:

| Size | `T09_top` /W | `T10_top` /W | window floor /W | `T11_top` /W | `T12_top` /W | main dining center /W |
|---|---:|---:|---:|---:|---:|---:|
| `4.0 m` | 0.009521 | 0.009521 | 0.008991 | 0.003220 | 0.000933 | 0.000172 |
| `5.0 m` | 0.008879 | 0.008879 | 0.008302 | 0.003295 | 0.000968 | 0.000172 |
| `6.0 m` | 0.008182 | 0.008182 | 0.007594 | 0.003366 | 0.001010 | 0.000189 |

Resulting **total** irradiance (existing + candidate) and spill percentage:

| Size | Power | `T09_top` | `T10_top` | window floor | `T11_top` (spill) | `T12_top` (spill) | main dining center |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4.0 m | 120 W | 1.57 | 1.64 | 1.58 | 3.82 (+11%) | 3.41 (+3%) | 3.96 (+0.5%) |
| 4.0 m | 150 W | 1.86 | 1.93 | 1.85 | 3.92 (+14%) | 3.44 (+4%) | 3.97 (+0.7%) |
| **5.0 m** | **160 W (recommended)** | **1.85** | **1.92** | **1.83** | **3.96 (+15%)** | **3.45 (+5%)** | **3.97 (+0.7%)** |
| 5.0 m | 180 W | 2.03 | 2.10 | 1.99 | 4.03 (+17%) | 3.47 (+5%) | 3.97 (+0.8%) |
| 5.0 m | 200 W | 2.21 | 2.28 | 2.16 | 4.09 (+19%) | 3.49 (+6%) | 3.97 (+0.9%) |
| 6.0 m | 180 W | 1.90 | 1.98 | 1.87 | 4.04 (+18%) | 3.48 (+6%) | 3.97 (+0.9%) |
| 6.0 m | 240 W | 2.39 | 2.47 | 2.32 | 4.24 (+24%) | 3.54 (+7%) | 3.98 (+1.0%) |

**Why the earlier 150–250 W estimate is not simply assumed:** the photometric target is to raise `T09/T10` from 0.431/0.502 to approximately the scene's existing single-fill level (~1.8–1.9 W/m², cf. `private_floor_center` 1.818) rather than to match the brightest sunlit tabletops (3.3–3.9). **160 W at 5.0 m** achieves 1.85/1.92 (≈3.4–4.4× current) with symmetric coverage of both tables, keeps private-dining spill ≤15% / ≤5%, and main-dining spill <1%. A `4.0 m` emitter would be slightly hotter per watt with marginally less north spill; `6.0 m` would cover outer chairs better but adds spill and extends past the façade. **Recommended tuning band: 140–180 W if measured render statistics undershoot/overshoot the criteria in §8**; `>200 W` is not recommended without explicit re-approval (increases highlight/clipping risk in `CAM_private_dining`).

### 4.3 Exact proposed settings (NOT APPLIED — awaiting approval)

Name `LIGHT_fill_window_dining`, added inside `add_lights_blockout()` in `blender/scripts/stage2_blockout.py` after line 678 using the existing `area()` helper:

```python
    area("LIGHT_fill_window_dining", (19.6, 2.6, 5.5), 160, 5)
```

| Property | Proposed exact value |
|---|---|
| Type | `AREA` |
| Location | `(19.6, 2.6, 5.5)` |
| Rotation Euler XYZ | `(0, 0, 0)` (points straight down `-Z`) |
| Energy | **`160 W`** (140–180 W tuning band only on approval) |
| Shape / size | `SQUARE`, `size = 5.0 m` |
| Color | `(1, 1, 1)` (helper default) |
| Spread | `180°` (helper default) |
| Shadows | enabled (helper default) |
| Existing lights | `LIGHT_sun_blockout`, `LIGHT_fill_main`, `LIGHT_fill_private` **unchanged** |
| Exposure / gamma / AgX / world / materials | **unchanged** |

---

## 5) Do existing window-frame geometry / materials block incoming light?

**Yes — partially, and the 3.6 m south wall is the dominant blocker.**

- All 20 door/window `_frame` markers are **solid boxes** (`stage2_blockout.py:438–474`), not hollow perimeters. The eight window markers use `MAT_frame_glass_blockout`: `Base Color (0.35, 0.50, 0.58, 1.0)`, **`Alpha = 1.0` (opaque)**, roughness `0.6`, metallic `0.0`, `surface_render_method = DITHERED` (no transparency at α=1).
- South-wall window frame bboxes: `W-01_frame X 15.80–17.60`, `W-02_frame X 18.40–20.20`, `W-03_frame X 21.00–22.80`, `W-04_frame X 23.20–24.60`, all `Y −0.02–0.22`, `Z 0.90–2.80` (1.9 m tall, sill `0.9 m`, head `2.8 m`); plus `W-08_frame X 9.2–10.8`; east `W-05_frame X 24.78–25.02, Y 1.0–3.0, Z 0.9–2.8`.
- **Ray-cast evidence toward the sun** (7 x-positions × 2 heights at `y = 1.0`): **7/7 at `z = 0.75` and 7/7 at `z = 1.5` hit either `W-01..04_frame` or `wall_ext_south`** — zero direct sun passes through the window openings at `Y = 1.0`. At `X = 24.0, Y = 2.6`, rays hit `W-05_frame` or `wall_ext_east`. Total window-zone sun-ray blocker tally: `wall_ext_south` 11, `W-01/W-02/W-03/W-04/W-05_frame` 2 each (10), `wall_ext_east` 3, `table_T10` 1; clear 17 (all at `y = 2.6, z = 1.5` or `y = 4.2`).
- **Important nuance:** even if the `_frame` boxes were hollowed (separate `2D-N2` approval, **not** part of this investigation's implementation), sun through the `Z 0.9–2.8` window band at `y = 2.6` and table height `0.76` would cross the wall plane at `z = 0.76 + 0.92016 × 2.4 = 2.968 m` — **above the 2.8 m window head**, i.e. into the solid wall. The hollow-window sun band at `z = 0.76` is `y ∈ [0.35, 2.42]` (before x-alignment with actual openings), so `T09/T10` at `y = 2.6` remain shadowed regardless. **Therefore hollowing frames alone would not fix `CAM_window_dining`; a localized fill is the primary lighting remedy.**

---

## 6) Expected effect on `CAM_window_dining` and spill onto other zones

### 6.1 `CAM_window_dining` (predicted, not rendered)

- `CAM_window_dining` `(19.6, 5.0, 2.2)` → `(19.6, 2.6, 0.9)`, `20 mm`, sees `T09`/`T10`, `W-01_frame`, `W-02_frame`, `wall_ext_south` (21.7%), floor (10.42%), chairs (~14.2%). All of these surfaces fall within or near the 5 m emitter footprint and receive 3–5× more irradiance (table tops 0.431/0.502 → 1.85/1.92; floor center 0.500 → 1.83).
- **Predicted PNG statistics** (model-based estimate using the measured Stage 2D baseline and AgX compression, to be verified by actual render): mean luminance **~85–110** (baseline 55.06); std **~28–40** (baseline 17.24); median **~75–100** (baseline 53.2); P95 **~125–160** (baseline 74.1); `<40` share **≤4%** (baseline 11.1%); `>160` share **~5–20%** (baseline 0.0%); dominant 32-wide grey bin share **<45%** (baseline 77.97%). No clipping expected at 160 W.
- **Composition caveat:** the light does **not** make opaque `_frame` boxes look like real glazing, nor add exterior/sky content (0.0% sky in view). Elevation and opening-readability PARTIAL findings remain unresolved without separate geometry approval.

### 6.2 Spill onto other dining zones

| Zone / camera | Predicted irradiance change | Expected render impact |
|---|---|---|
| `CAM_private_dining` (`T11`, `T12`) | `T11` +0.524 (+15%, 3.434 → 3.96); `T12` +0.155 (+5%, 3.297 → 3.45) | **Moderate spill — main risk**: `CAM_private_dining` already has 36.4% >160; expect mean luminance +2–6 levels and >160 share +1–4 pp. Must be checked numerically. |
| `CAM_main_dining` / `CAM_entrance` | `main_dining_center` +0.027 (+0.7%); entrance hall ~0 | Negligible (under ~1 luminance level) |
| `CAM_top_down`, `CAM_iso_overview`, `CAM_perspective` | Window-dining floor brightens locally (~10% of building footprint); other zones unchanged | Small global mean increase (+1–3 levels); no exposure change elsewhere |
| `CAM_front_south`, `CAM_side_east` | Orthographic exterior elevations; light above wall tops, no exterior surfaces in view | Effectively unchanged (pixel-identical or near-identical expected) |

---

## 7) Risks

1. **Private-dining highlight creep** (highest risk): `T11` +15% could push `CAM_private_dining` further toward highlight saturation (currently 36.4% >160). Mitigation: start at 160 W / 5 m; if >160 share rises >5 pp, reduce to 140 W or shrink to 4 m (T11 spill +14% at 150 W / 4 m).
2. **Over-flattening / loss of shadow gradient:** window dining currently transitions from shadowed `y ≤ 3.1` to sunlit `y ≥ 4.2`. A 5 m fill may soften this gradient; 160 W is calibrated to preserve the stronger sunlit band (2.176 W/m² vs fill-lit 1.85).
3. **EEVEE shadow-map artifacts:** `shadow_ray_count = 1`, `shadow_step_count = 6` with a 5 m area emitter may produce soft/low-resolution contact shadows or shadow bias artifacts under `T09`/`T10` chairs; inspect at full resolution.
4. **Opaque `_frame` boxes remain:** daylight through windows stays physically blocked; this proposal does not solve elevation/opening appearance or real glazing.
5. **Blockout lighting only:** no physical luminaire geometry is added at `z = 5.5` (invisible in all nine cameras), consistent with the existing `LIGHT_fill_*` convention; this is not a final lighting design.
6. **Scope isolation:** any approval must be specifically for one new light; no exposure, AgX, world, material, camera, or geometry changes may be bundled.

---

## 8) Objective verification criteria (for a future approved implementation)

If approved, generate renders **only** in a new `docs/stage-2/renders_stage2e/` directory (preserving `renders/`, `renders_corrected/`, `renders_stage2c/`, `renders_stage2d/`, all evidence and backups), record SHA-256 hashes for all 9 PNGs, and run the same full-scene object/light/material/settings diff used in Stage 2D.

| Check | Metric | PASS criterion |
|---|---|---|
| V1 — Scene diff | Full object/light/material/scene snapshot vs Stage 2D `.blend` | **Exactly one added object** `LIGHT_fill_window_dining` (AREA, `(19.6,2.6,5.5)`, `(0,0,0)`, `160 W`, `SQUARE 5.0`); 0 changes to all other objects, lights, materials, cameras, exposure, gamma, world; 0 mesh issues on 154 meshes |
| V2 — Window-dining brightness | `CAM_window_dining.png` luminance mean / median / P95 | mean **85–115** (baseline 55.06); median **75–105** (53.2); P95 **125–160** (74.1) |
| V3 — Contrast | std, P95−P5, largest 32-wide grey-bin share | std **≥28** (17.24); P95−P5 **≥75** (~44.7); largest bin **<45%** (77.97%) |
| V4 — Dark/highlight balance | `<40` share, `>160` share | `<40` **≤4%** (11.1%); `>160` **5–25%** (0.0%) |
| V5 — Clipping | share of pixels with any RGB channel ≥250 or luminance ≥245 | **<1%** on all nine renders; no blown-out tabletop/south-wall patches |
| V6 — Preservation of other views | Per-camera mean / std / percentile deltas vs `renders_stage2d/` | `CAM_top_down`, `CAM_front_south`, `CAM_side_east`, `CAM_perspective`, `CAM_iso_overview`, `CAM_main_dining`, `CAM_entrance`: mean |Δ| **≤3** luminance levels; `CAM_private_dining`: mean |Δ| **≤8** and `>160` share increase **≤5 pp** |
| V7 — Human visual review | Full-resolution `CAM_window_dining.png` + 9-render contact sheet | **NOT TESTED** by AI; human reviewer must confirm brightness/contrast improvement and acceptable spill |
| V8 — Evidence integrity | SHA-256 of all prior renders/backups | All Stage 2C and Stage 2D PNG hashes and pre-Stage-2E backups unchanged |

---

## 9) Rollback plan (for a future approved implementation)

1. **Before any edit:** create hash-verified timestamped backups `blender/backups/restaurant_stage2_blockout.pre-stage2e.<timestamp>.blend` and `blender/scripts/backups/stage2_blockout.pre-stage2e.<timestamp>.py` matching Stage 2D hashes (`6896EA95…`, `5E4552E8…`).
2. **On any V1–V6 failure or human rejection:** remove the single `area("LIGHT_fill_window_dining", ...)` line from `add_lights_blockout()` and restore the `.blend` from the pre-Stage-2E backup (or delete only the added light object in a fresh generation from the restored script), then regenerate evidence into a clearly labelled rollback directory or discard `renders_stage2e/` — **without deleting any prior render/evidence/report/backup**.
3. **Verify rollback:** SHA-256 of `.blend` and script equal the Stage 2D baseline hashes; exactly 3 lights present (`LIGHT_sun_blockout`, `LIGHT_fill_main`, `LIGHT_fill_private`); full-scene diff shows 0 differences.
4. **No commit/push/cleanup** at any point.

---

## 10) Requirement status matrix and stop condition

| # | Investigation requirement | Status | Basis |
|---|---|---|---|
| 1 | Inspect all existing light objects, types, locations, rotations, energy, size, coverage | **PASS** | §1 (3 lights, full properties + footprints) |
| 2 | Identify why window-dining zone (`Y ≈ 0–5`) is insufficiently lit | **PASS** | §2 (7–9× lower irradiance; no fill, south-wall sun shadow, opaque frames) |
| 3 | Inspect world, color management, AgX, exposure, gamma without changing them | **PASS** | §3 (AgX, exposure 0.0, gamma 1.0, world 0.050876 @1.0) |
| 4 | Evaluate localized AREA fill near `(19.6, 2.6, 5.5)` | **PASS** | §4.1 (42/42 clear LOS, footprint analysis) |
| 5 | Propose justified power and size instead of assuming 150–250 W | **PASS** | §4.2 (photometric calibration; **160 W / 5.0 m SQUARE**, 140–180 W band) |
| 6 | Determine whether window-frame geometry blocks incoming light | **PASS** | §5 (yes: 7/7 y=1.0 rays hit frames/wall; 3.6 m wall is dominant blocker) |
| 7 | Explain expected effect on `CAM_window_dining` and spill on other zones | **PASS (predicted)** / **NOT TESTED (rendered)** | §6 (analytical; no renders generated per read-only restriction) |
| 8 | Propose objective render checks for brightness, contrast, clipping, preservation | **PASS** | §8 (V1–V8) |
| — | Implementation, new renders, human visual approval, Stage 2 sign-off, Stage 3 | **NOT TESTED / NOT PERFORMED** | Outside authorization |

**STOPPED — awaiting explicit approval of the proposed `LIGHT_fill_window_dining` settings and verification/rollback plan.** No `.blend`, script, light, exposure, material, camera, geometry, render, or Git state was modified; no Stage 2 approval; no Stage 3.
