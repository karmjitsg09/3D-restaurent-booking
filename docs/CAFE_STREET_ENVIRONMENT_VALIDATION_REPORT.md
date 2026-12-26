# Café Street Environment — Validation Report

**Independent validation script:** `blender/scripts/street_environment_validation.py`
**Machine-readable results:** `docs/CAFE_STREET_ENVIRONMENT_VALIDATION_DATA.json`
**Validated scene:** `blender/restaurant_street_environment.blend`
**Validated export:** `web/public/models/restaurant.glb`
**Render directory:** `renders/street_environment/`

Run command:
```
blender --background blender/restaurant_street_environment.blend --python blender/scripts/street_environment_validation.py
```

## Status Summary

| Category | Result |
|---|---|
| All independent checks | **33 PASS / 0 FAIL / 1 PARTIAL / 1 NOT TESTED** (35 total) |
| Geometry preservation | **PASS** |
| Street environment completeness | **PASS** |
| Materials & shaders | **PASS** |
| Lighting, shadows & cameras | **PASS** |
| GLB & booking integration | **PASS** |
| Web build + R3F hover/click + GLB 200 | **PASS** (supplementary browser check) |
| Visual aesthetic quality | **NOT TESTED** — this model cannot read image input; renders were verified numerically and must be visually reviewed by a human |

**Scene stats:** 660 objects, 608 meshes, 96,959 vertices, 83,122 polygons, 54 materials retained in saved `.blend` (57 created at build), render engine `BLENDER_EEVEE_NEXT`.

## Detailed Check Results

| # | Check | Status | Detail |
|---:|---|---|---|
| 1 | 12 tables preserved (names + positions) | PASS | all 12 exact |
| 2 | 48 chairs preserved | PASS | 48 chairs |
| 3 | building footprint 25 x 18 m | PASS | X 0.00..25.00, Y 0.00..18.00 |
| 4 | exterior wall height 3.6 m | PASS | 3.600 m |
| 5 | entrance / exits / 8 windows preserved | PASS | all present (`D-ENT-01`, `D-EXT-02`, `D-EXT-03`, `W-01_frame`–`W-08_frame`) |
| 6 | D-INT-04 screen + 0.92 m pass-through | PASS | objects=6, clear gap between posts=0.920 m |
| 7 | no environmental geometry inside restaurant interior | PASS | clear (vertex-level test on all visible new meshes) |
| 8 | entrance D-ENT-01 approach unobstructed | PASS | clear |
| 9 | suggested collections present | **PARTIAL** | 8/10; missing=['CAFE_INTERIOR', 'BACKGROUND_ENVIRONMENT'] — represented by existing `Restaurant/*` and `ENVIRONMENT_SIDEWALK` |
| 10 | scene geometry stats | PASS | 660 objects, 608 meshes, 96,959 verts, 83,122 polys |
| 11 | noise displacement sources | PASS | `['TEX_DISP_asphalt', 'TEX_DISP_canopy', 'TEX_DISP_foliage']` |
| 12 | instanced foliage (linked duplicates + GN) | PASS | 91 instances over 5 shared meshes, 2 GN host(s) |
| 13 | PBR material library | PASS | 52 Principled BSDF materials / 54 total |
| 14 | clear architectural glass | PASS | transmission=0.92 |
| 15 | water shader (IOR + transmission) | PASS | IOR=1.333, transmission=0.80 |
| 16 | shallow puddles integrated in road | PASS | 3 puddles |
| 17 | Nishita sky texture | PASS | 1 Nishita nodes |
| 18 | lighting preset LIGHTING_DAY | PASS | 2 lights |
| 19 | lighting preset LIGHTING_GOLDEN | PASS | 2 lights |
| 20 | lighting preset LIGHTING_NIGHT | PASS | 8 lights |
| 21 | lighting preset CAFE_LIGHTING | PASS | 11 lights |
| 22 | EEVEE shadow mapping configured | PASS | engine=BLENDER_EEVEE_NEXT, shadows=True, samples=64; 0 `Shadow buffer full` warnings in final build |
| 23 | subtle volumetric atmosphere | PASS | density=0.0012 |
| 24 | 8 required cameras exist | PASS | all present |
| 25 | default presentation camera | PASS | `STREET_ESTABLISHING_CAMERA` |
| 26 | camera clipping | PASS | clip_end >= 100 m (500 m) |
| 27 | no floating trees / planter vegetation | PASS | grounded |
| 28 | GLB binary valid | PASS | 5,533,864 bytes, nodes=485, meshes=387, materials=48, ext=`['KHR_materials_clearcoat', 'KHR_materials_transmission', 'KHR_materials_emissive_strength', 'KHR_materials_ior']` |
| 29 | GLB preserves all 12 table nodes + positions | PASS | all 12 exact (glTF Y-up) |
| 30 | GLB self-contained (no external textures) | PASS | embedded |
| 31 | GLB excludes hidden asset sources | PASS | clean |
| 32 | required render images generated | PASS | 10 PNGs in `renders/street_environment` |
| 33 | renders non-blank (numeric variance) | PASS | 10/10 non-blank |
| 34 | rendered visually by this model | **NOT TESTED** | NOT VISUALLY VERIFIED — model cannot read image input |
| 35 | original .blend intact + timestamped backup | PASS | original=4,169,522 B, backup=`restaurant_stage2_blockout.pre-street-env.20261226_104348.blend` |

## Supplementary Web Integration Checks (PASS)

- `npm run build` in `web/`: succeeded (600 modules transformed, 7.40 s; pre-existing vendor chunk-size warning only).
- Live Vite app at `http://localhost:5173/`: `GET /models/restaurant.glb` → `200`, 5,533,864 bytes, `model/gltf-binary`; `GET /stage-3/scene-effects.json` → `200`; 0 network failures, 0 console errors.
- R3F canvas pointer hover resolved `table_T08` and `table_T05`; click selected `T05` (`Selected: T05 — capacity 4`) with availability panel intact. No booking records were created or modified.

## Known Limitations

- Pixel-level aesthetic qualities (photorealism, composition, lighting balance, absence of visual artifacts) are **NOT VISUALLY VERIFIED** by this model; a human must inspect the renders in `renders/street_environment/` or `web/public/street-environment/`.
- glTF/GLB cannot carry Blender Nishita world lighting, volumetric atmosphere or EEVEE shadow-map settings; the web app approximates these via `web/src/components/SceneEffects.jsx` and `web/public/stage-3/scene-effects.json`.
- Geometry Nodes instancing is Blender-side only; linked-duplicate instances are exported for web compatibility.
- `CAFE_INTERIOR` and `BACKGROUND_ENVIRONMENT` are represented by the existing `Restaurant/*` subcollections and `ENVIRONMENT_SIDEWALK` rather than duplicate empty collection names (check #9 PARTIAL).
