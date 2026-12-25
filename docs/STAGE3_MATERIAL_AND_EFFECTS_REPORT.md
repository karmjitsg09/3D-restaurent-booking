# Stage 3 — Material, Lighting & Effects Upgrade

**Blender file:** `blender/restaurant_stage2_blockout.blend` (pre-edit snapshots in `blender/backups/restaurant_stage2_blockout.pre-stage3.*.blend`)
**Upgrade script:** `blender/scripts/stage3_material_effects.py`
**Runtime model:** `web/public/models/restaurant.glb` (1,335,624 bytes, 339 nodes, 240 meshes, 20 PBR materials)
**Effects manifest:** `web/public/stage-3/scene-effects.json`
**App files:** `web/src/components/SceneEffects.jsx`, `web/src/pages/Book.jsx`, `web/src/styles.css`, `web/vite.config.js`

## Requested effects — implemented in both Blender and the WebGL application

| Effect | Blender (.blend) | Web application |
| --- | --- | --- |
| Noise displacement | Applied `DISPLACE` modifiers with Clouds/Distorted Noise textures on the subdivided stone feature wall, planter soil and water surfaces (`NoiseDisplaceStoneFeature`, `NoiseDisplaceSoil`, `NoiseDisplaceWaterRipples`) | Displaced mesh geometry exported in GLB; water ripples additionally animated in the GLSL vertex shader |
| Procedural modelling | 30 oak acoustic slats with rails, 12 lathed pendant shades + cords + emissive bulbs, 9 lathed ceramic planters, courtyard deck + curbs, ceiling track rails, water basins | All exported in GLB with PBR materials and shadow flags |
| Instanced foliage | Geometry Nodes `Instance on Points` (`GN_InstancedFoliage`) using one procedural 7-blade leaf rosette mesh (`GEO_leaf_cluster`), 99 instances; 99 linked-duplicate instances sharing that single mesh datablock for GLB export | 99 `foliage_inst_000..098` nodes sharing `GEO_leaf_cluster` in GLB |
| PBR material | Principled BSDF node networks with Noise / Wave / Voronoi driving Base Color ramp, Roughness range and Bump; metallic, clearcoat, transmission, IOR, subsurface and emission where appropriate | glTF PBR (`KHR_materials_clearcoat`, `KHR_materials_transmission`, `KHR_materials_emissive_strength`, `KHR_materials_ior`) |
| Shadow mapping | Shadow-casting sun (`LIGHT_sun_shadow`), 3 shadow-casting area fills, 3 shadow-casting volumetric spots; EEVEE shadow resolution 2.0 / volumetric shadows; Cycles denoised 48 samples | `<Canvas shadows="soft">`, 2048×2048 shadow-map directional sun, `castShadow`/`receiveShadow` on GLB meshes (glass/clearance excluded) |
| Water shader | Principled BSDF transmission (IOR 1.333) + wave/noise bump + baked ripple displacement on `water_surface` and `water_surface_indoor` | Animated GLSL shader (`createWaterMaterial`) with vertex wave displacement, normal ripples, fresnel, caustics and sun glint; `uTime` advanced in `useFrame` |
| Volumetric light | Nishita sky + `Principled Volume` atmosphere box + 3 spotlights with `volume_factor=2.2` + translucent shaft cones in `_BlenderOnly_Volumetrics` (excluded from GLB) | 3 additive-blended volumetric cone shaders (`VolumetricShafts`) driven by `scene-effects.json`, with drifting dust and edge falloff, plus exponential fog |
| Sky lighting | Physical `ShaderNodeTexSky` (`NISHITA`, sun elevation 32°, rotation 155°) world background | drei `<Sky>` + directional sun + hemisphere light + warm interior point lights; ground plane for horizon and shadow receiving |

## Blender showcase renders (Cycles, 1280×720)

- `docs/stage-3/renders/CAM_stage3_app_view.png` — camera at Blender `(12.5, -18, 16)` aimed at `(12.5, 8, 0.8)`, matching the app camera `[12.5, 15, 16]` targeting `[12.5, 0.8, -8]`.
- `docs/stage-3/renders/CAM_stage3_water_volume.png` — close-up of the courtyard water feature, instanced foliage and volumetric shafts.
- Both are also served at `http://localhost:5173/stage-3/renders/` for in-browser viewing.

## Verification performed

- All 12 `table_T01`–`table_T12` nodes remain in the GLB at their exact original coordinates (e.g. `table_T01` `[2, 0.725, -7.2]`, `table_T12` `[20.6, 0.725, -10.8]` in glTF Y-up).
- `npm run build` passes; Vite dev server on `http://localhost:5173` serves GLB (200, 1,335,624 bytes) and manifest (200).
- Browser console: 0 errors, 0 warnings after reload.
- Animation confirmed by pixel diff between two canvas captures (13,544 changed pixels, 1.27%).
- Booking interaction confirmed with real mouse hover and click (`Hover: T09`, `Selected: T09 — capacity 4`).

## Important fixes found during Stage 3

1. `useGLTF({ path: '/models/restaurant.glb' })` passed an object instead of a path string; the GLB was never loaded. Replaced with direct `GLTFLoader` loading in `Model`.
2. Table meshes had raw `obj.onPointerOver` / `obj.onClick` properties, which R3F v9 ignores; the 12 table meshes are now mounted as JSX `<primitive>` elements with real event handlers.
3. `<Canvas>` had no fixed `.viewport` height, causing a resize feedback loop (canvas grew on every measurement). `.viewport` now has `height: min(72vh, 700px)`.
4. Added `<Sky distance={2000}>` with camera `far: 5000` and a ground plane so the horizon is grounded and shadows are visible.

**NOT TESTED:** direct visual/pixel aesthetic inspection by this agent — the current model cannot read image input. Structural checks, pixel statistics and live browser interaction were used instead; please review the rendered PNGs and the live 3D Restaurant page visually.
