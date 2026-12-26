# Café Street Environment — Implementation Report

**Project:** `E:\cafe 3d booking application`
**Source scene (unchanged):** `blender/restaurant_stage2_blockout.blend` (Blender 4.5.10 LTS)
**Completed editable scene:** `blender/restaurant_street_environment.blend`
**Reproducible builder:** `blender/scripts/street_environment_builder.py`
**Web model:** `web/public/models/restaurant.glb`
**Rendering:** EEVEE Next (interactive/presentation) + Cycles (hero stills)

---

## 1. Summary

The approved Stage 3 Industrial Urban Restaurant (25 m × 18 m, 3.6 m exterior walls, 0.20 m wall thickness) was transformed into a complete, believable urban street café inside a new editable Blender scene. A timestamped backup of the original `.blend` and the previous GLB were created before any modification:

- `blender/backups/restaurant_stage2_blockout.pre-street-env.20261226_104348.blend` (4,169,522 bytes)
- `web/public/models/restaurant.pre-street-env.glb` (1,335,624 bytes)

The original `blender/restaurant_stage2_blockout.blend` was **never overwritten**. All approved architectural elements, openings, 12 dining tables (`table_T01`–`table_T12`), 48 chairs, and `D-INT-04` steel-and-glass screen with its 0.92 m central pass-through were preserved with identical names and transforms.

The environment was built procedurally with reusable Python generators and a shared PBR material library; foliage uses linked duplicates plus a Geometry Nodes scatter network; street surfaces use baked low-strength noise displacement; shallow puddles use a physically based water shader; lighting is split into three selectable presets (Daytime default, Golden Hour, Nighttime) with a Nishita sky and subtle atmospheric volume.

---

## 2. Original Geometry Preserved

| Item | Requirement | Result |
|---|---|---|
| Footprint | 25 m × 18 m | Preserved (`X 0..25`, `Y 0..18`) |
| Exterior wall height | 3.6 m | Preserved |
| Exterior wall thickness | 0.20 m | Preserved |
| Main entrance | `D-ENT-01` at X 7..9, Y ≈ 0.10 | Preserved; refined with glass double doors, canopy and threshold without blocking the opening |
| Exits | `D-EXT-02` (east), `D-EXT-03` (north) | Preserved; east side street and north service yard keep clear access |
| Windows | `W-01_frame`..`W-08_frame` | Preserved; existing marker meshes upgraded to transparent glass with added metal mullions and stone sills |
| Screen | `D-INT-04` 6 objects, 0.92 m clear pass-through | Unchanged |
| Tables | `table_T01`–`table_T12`, exact positions | Unchanged (verified by independent validation) |
| Chairs | 48 `chair_T...` objects | Unchanged |

No new environmental geometry penetrates the restaurant interior or blocks the entrance approach.

---

## 3. New Environment Systems

### A. Road (`ENVIRONMENT_ROAD`)
- Two-lane asphalt avenue south of the café (`Y -13.6..-3.4`) and a side street east of the café (`X 27.8..37.8`), split around the intersection to prevent coplanar Z-fighting.
- Road surface at `Z = -0.16 m`, 0.16 m below the sidewalk (`Z = 0.0 m`) with real curb height difference.
- Baked low-strength Clouds displacement (`0.005 m`) on subdivided asphalt meshes plus Voronoi/Noise PBR bump, aggregate variation and 6 subtle asphalt repair/wear patches.
- Yellow dashed centre lines, solid white edge lines, zebra pedestrian crossing aligned with the café entrance (`X 7.0..10.2`), stop line, side-street dashes and a crossing near `D-EXT-02`.
- 3 manhole covers with rims and bars; 4 gutter storm-drain frames with metal grate bars.
- 3 shallow irregular puddles (`ROAD_puddle_0..2`) using the water shader — no flooding.

### B. Sidewalks (`ENVIRONMENT_SIDEWALK`)
- `build_tiled_sidewalk()` generates one efficient multi-material mesh of individually varied 0.8 m / 1.0 m concrete paving slabs (3 procedural stone/concrete variants, ~10 mm joints, ±3 mm height jitter) over a concrete bedding slab.
- Covers the full front sidewalk, east sidewalk, opposite avenue sidewalk, pocket plaza across the street, and far-east sidewalk; west service walk and rear service yard keep `D-EXT-03` clear.
- Jointed 1 m curb-stone runs (`build_curb_run`) along both avenue edges and both sides of the side street.
- Curb ramp with tactile yellow paving strips at the entrance crossing, plus subtle dark inlaid pavement cracks.

### C. Surrounding Buildings (`ENVIRONMENT_BUILDINGS`)
- `build_building()` is a reusable procedural urban commercial-building generator (mass, plinth, cornice, parapet, roof gravel, AC units with fan discs, recessed window bays with frames/mullions/sills, ground-floor glazed storefront with awning, pilasters, downspouts, optional balconies and illuminated storefront signage).
- Five neighbouring buildings frame the café without hiding it: west brick mercantile, north backing block, east offices across the side street, and two opposite-avenue blocks leaving an open landscaped pocket plaza directly across from the café so architectural camera sightlines stay clear.
- Storefront identity signage: `MERCER GOODS`, `MARKET HALL`, `CITY OFFICES`, `STUDIO 28`.

### D. Café Exterior (`CAFE_EXTERIOR`)
- Preserves the approved project identity name **INDUSTRIAL URBAN RESTAURANT & CAFE** on an illuminated 9.4 m signboard with brass trim and two gooseneck sign lights.
- Refined entrance assembly: glass double doors, dark steel stiles, brass pull handles, transom, stone threshold, doormat, cantilevered steel canopy with brass fascia and brackets.
- Stone plinth, cornice and plaster pilasters; window heads, sills, jambs, mullions and transoms on all south/east windows.
- Four warm exterior wall sconces; two outdoor bistro sets in the clear bay `X 11.2..15.6` (entrance and crossing remain unobstructed); A-frame menu board; 7 stone trough planters with soil.

### E. Street Furniture (`ENVIRONMENT_STREET_PROPS`)
- 7 linked-duplicate street lamps (shared `ASSET_street_lamp` mesh) with glowing lenses and dedicated nighttime point lights.
- 4 linked-duplicate timber/iron benches, 4 crosswalk bollards with reflective bands, 3 trash bins, a 4-hoop bicycle rack, a fire hydrant, and a pedestrian signal pole.

---

## 4. Procedural Modeling & Organization

Reusable functions in `street_environment_builder.py`:
`pbr`, `add_box`, `add_cylinder`, `add_icosphere`, `add_subdivided_plane`, `apply_noise_displacement`, `join_meshes`, `make_linked`, `make_text_mesh`, `build_tiled_sidewalk`, `build_curb_run`, `build_road_markings`, `build_drain_and_manholes`, `build_building`, `build_cafe_exterior`, `build_foliage_assets`, `create_geometry_nodes_foliage`, `build_street_props`, `build_lighting`, `apply_lighting_preset`, `build_cameras`, `configure_render`, `render_views`, `export_glb`.

Collections:
`ENVIRONMENT_ROAD`, `ENVIRONMENT_SIDEWALK`, `ENVIRONMENT_BUILDINGS`, `ENVIRONMENT_FOLIAGE`, `ENVIRONMENT_ASSETS` (hidden source meshes), `ENVIRONMENT_STREET_PROPS`, `CAFE_EXTERIOR`, `CAMERAS`, `LIGHTING_DAY`, `LIGHTING_GOLDEN`, `LIGHTING_NIGHT`, `CAFE_LIGHTING`, `VOLUMETRICS_STREET`, plus the original `Restaurant/*` and Stage 3 collections.

Meshes sharing identical geometry use linked duplicates (street lamps, benches, trees, shrubs, grasses) and static repeated elements are joined into single meshes (paving slabs, curb stones, road markings, window metalwork, architectural trim) to keep draw calls manageable.

---

## 5. Noise Displacement

`apply_noise_displacement()` bakes low-strength Blender `Displace` modifiers (Clouds texture, `GLOBAL` coordinates, `Z` direction, `mid_level = 0.5`) into the geometry so displacement is glTF-safe:

| Surface | Strength | Noise scale | Purpose |
|---|---|---|---|
| Asphalt (main + side street) | 0.005 m | 0.8–0.9 | Subtle road undulation, never rough terrain |
| Shrub rosette / tree canopy | 0.025 / 0.08 m | 0.35 / 0.65 | Organic leaf silhouette |

Clean architectural edges (walls, frames, signage, curbs) are **not** displaced; they rely on procedural bump/normal mapping instead.

---

## 6. PBR Material System

Shared procedural material library (33 new `MAT_SE_*` materials, 57 total in the scene) built by `pbr()` with reusable `TexCoord → Mapping → Noise/Voronoi/Wave → Mix Color + MapRange Roughness + Bump → Principled BSDF` networks:

- Asphalt, asphalt wear, road paint white/yellow, concrete, 3 paving variants, curb, brick, light/dark plaster, natural stone, roofing.
- Dark steel, painted metal, brass, cast iron, oak wood (Wave grain), clear/tinted/dark architectural glass, tactile paving, sign backing, glowing sign and lamp emissives.
- Foliage A/B, bark, soil, shallow puddle water.

Glass materials use `DITHERED`/`BLENDED` surface rendering with transmission (clear glass 0.92, IOR 1.45; tinted 0.62) and remain transparent. Painted metal uses moderate metallic (0.35) and 0.42 roughness to avoid plastic look.

**Water shader (`MAT_SE_WATER_PUDDLE`):** Principled BSDF with transmission 0.80, IOR 1.333, roughness ~0.06 with procedural wave-normal distortion and clearcoat 0.6 for Fresnel reflections; applied only to three shallow puddles integrated into the asphalt.

---

## 7. Instanced Foliage & Landscaping

Reusable procedural assets in hidden `ENVIRONMENT_ASSETS`: `ASSET_shrub_rosette` (84 verts, 7 noise-displaced leaf lobes), `ASSET_tree_canopy` (108 verts, 9 noise-displaced lobes), `ASSET_tree_trunk` (68 verts, trunk + 3 branches), `ASSET_grass_tuft` (48 verts).

- 12 street/ornamental trees with trunk pits, placed clear of the café entrance, signage and windows; varied rotation and 0.88–1.20 scale.
- 19 planter shrub instances plus ornamental grasses in the 7 café troughs, with randomized rotation/scale and grounded soil contact (`Z ≈ 0.46`).
- 7 pocket-plaza planters with 35 shrub instances across the street.
- `GN_StreetFoliage` Geometry Nodes modifier (`Mesh Grid → Random Value → Object Info(shrub) → Instance on Points`) on `GN_street_grass_scatter` provides Blender-side procedural instancing. Web export uses the linked duplicates because Blender 4.5's glTF exporter does not emit GPU-instancing extensions for Geometry Nodes instances.

---

## 8. Shadow Mapping, Volumetric Light & Sky Lighting

**Render engine:** EEVEE Next default at 1280×720, 64 TAA render samples, GTAO enabled, 2 shadow rays, `shadow_resolution_scale = 1.0`, `use_shadows = True`, volumetric samples 32 with volumetric shadows enabled. Cycles hero renders use 48 samples with denoising, 6 max bounces (3 diffuse / 3 glossy / 4 transmission / 1 volume). Color management: AgX, exposure +0.10 (look set when supported by the build).

**Shadows:** Sun and street/sign lights cast shadows from the café architecture, street trees, lamps, neighbouring buildings, window frames, outdoor bistro furniture and signboards. `shadow_pool_size = '1024'` (the largest EEVEE Next pool) and small decorative café sconces have shadows disabled to avoid pool exhaustion; the final full build produced **0** `Shadow buffer full` warnings. Ambient sky fill keeps shadow regions readable rather than black.

**Volumetrics:** `VOL_street_atmosphere` box with `MAT_SE_VOLUME_AIR` (Principled Volume, density `0.0012`, anisotropy `0.35`) provides gentle sunlight scattering without thick fog; the volume box is excluded from the GLB.

**Sky:** World `ShaderNodeTexSky` with `NISHITA` sky texture, sun disc enabled, altitude 120 m, configurable elevation/rotation and background strength per preset. Three isolated lighting collections:

| Preset | Sun | Sky strength | Extra lights |
|---|---|---|---|
| **DAYTIME (default)** | `DAY_sun` 2.8, elev 32°, rot 155° | 0.55 | `DAY_sky_fill` area 320 |
| **GOLDEN** | `GOLDEN_sun` 3.4 warm, elev 9°, rot 245° | 0.42 | `GOLDEN_fill` + café sconces/sign/interior glow |
| **NIGHT** | `NIGHT_moon_fill` 0.18 cool, elev -7° | 0.06 | 7 street lamps + café sconces/sign/entrance/interior glow + emissive signage |

Presets are mutually exclusive — only one collection is enabled at a time via `apply_lighting_preset()`.

---

## 9. Camera System

All 8 required cameras exist in `CAMERAS` with 0.1 m near clip and 500 m far clip:

| Camera | Purpose |
|---|---|
| `STREET_ESTABLISHING_CAMERA` (default) | Café within the full surrounding street |
| `CAFE_FRONT_CAMERA` | Full south front elevation |
| `CAFE_45_DEGREE_CAMERA` | Building, street and landscaping at 45° |
| `CAFE_ENTRANCE_CAMERA` | Entrance and exterior detail |
| `STREET_LEVEL_CAMERA` | Pedestrian viewpoint |
| `CAFE_INTERIOR_CAMERA` | Interior and furniture |
| `AERIAL_CAMERA` | Restaurant and environment overview |
| `NIGHT_STREET_CAMERA` | Nighttime lighting composition |

---

## 10. Rendering Outputs

Rendered to `renders/street_environment/` (and copied to `web/public/street-environment/` for browser viewing):
- 8 EEVEE camera views (7 Daytime + `NIGHT_STREET_CAMERA` in Night preset)
- `HERO_DAY_cycles.png` and `HERO_NIGHT_cycles.png` (Cycles, 48 samples)

Exact per-view timings and byte sizes are recorded in `renders/street_environment/build_summary.json`:

| Render | Preset / engine | Bytes | Seconds |
|---|---|---:|---:|
| `STREET_ESTABLISHING_CAMERA.png` | DAYTIME / EEVEE Next | 1,355,565 | 27.67 |
| `CAFE_FRONT_CAMERA.png` | DAYTIME / EEVEE Next | 1,170,620 | 11.86 |
| `CAFE_45_DEGREE_CAMERA.png` | DAYTIME / EEVEE Next | 1,384,443 | 11.67 |
| `CAFE_ENTRANCE_CAMERA.png` | DAYTIME / EEVEE Next | 1,203,175 | 5.34 |
| `STREET_LEVEL_CAMERA.png` | DAYTIME / EEVEE Next | 1,170,325 | 6.87 |
| `CAFE_INTERIOR_CAMERA.png` | DAYTIME / EEVEE Next | 1,019,147 | 6.32 |
| `AERIAL_CAMERA.png` | DAYTIME / EEVEE Next | 1,275,861 | 4.76 |
| `NIGHT_STREET_CAMERA.png` | NIGHT / EEVEE Next | 1,404,836 | 15.99 |
| `HERO_DAY_cycles.png` | DAYTIME / Cycles (48 samples) | 1,211,631 | 15.11 |
| `HERO_NIGHT_cycles.png` | NIGHT / Cycles (48 samples) | 1,348,666 | 15.17 |

All 10 PNGs passed numeric non-blank pixel-variance checks. Full build + renders + GLB export completed in **198.9 s** with **0** shadow-buffer warnings. Final scene: **660 objects, 608 meshes, 96,959 vertices, 83,122 polygons, 57 materials** (54 retained in the saved `.blend`), 12 trees, 19 planter shrubs, `GN_StreetFoliage` modifier.

---

## 11. GLB Export & Web Integration

`export_glb()` selects all visible environment + approved restaurant meshes while excluding `CAMERAS`, all lighting collections, `VOLUMETRICS_STREET`, hidden `ENVIRONMENT_ASSETS`, `_BlenderOnly_Volumetrics`, `_Cutters`, `_FoliageSource` and `Stage3_FoliageExport`. Exported with `export_yup=True`, normals, texcoords, shared accessors and extras; cameras/lights/animations/GPU instances disabled.

Result: self-contained GLB (`5,533,864 bytes`, 485 nodes, 387 meshes, 48 materials) with 12 exact `table_T01`–`table_T12` nodes and positions (glTF Y-up), 48 chairs, and PBR extensions `KHR_materials_clearcoat`, `KHR_materials_transmission`, `KHR_materials_emissive_strength`, `KHR_materials_ior`. No booking APIs, authentication, database schema, or booking logic were changed.

**Web compatibility checks (PASS):**
- `npm run build` in `web/` succeeded (`600 modules transformed`, 7.40 s; only the pre-existing vendor chunk-size warning).
- Live Vite app at `http://localhost:5173/`: `/models/restaurant.glb` returned `200`, `5,533,864 bytes`, `model/gltf-binary`; `/stage-3/scene-effects.json` returned `200`; 0 network failures and 0 console errors.
- Pointer hover over the R3F canvas resolved `table_T08` and `table_T05`; clicking `T05` selected it (`Selected: T05 — capacity 4`) while availability list and booking panel remained functional. No booking records were created or modified.

---

## 12. Known Limitations & NOT TESTED

- **Visual quality is NOT VISUALLY VERIFIED** by this model: it cannot read image input. Renders were verified numerically (file size, non-blank pixel variance) and camera/lighting/material configuration was verified structurally; a human must inspect the actual renders and live app for aesthetic quality.
- The GLB carries geometry and PBR materials only; Blender sky/world lighting, volumetric atmosphere, and real-time shadow-map settings are not representable in glTF and remain approximated in the web app by `web/src/components/SceneEffects.jsx`.
- Geometry Nodes foliage is Blender-side only; the web model uses the linked-duplicate instances for cross-viewer compatibility.
- Three procedural puddles are intentionally subtle; no large water feature was added.
- `CAFE_INTERIOR` and `BACKGROUND_ENVIRONMENT` are logical collections in the requested list; the approved interior lives in the existing `Restaurant/*` hierarchy and the background plaza in `ENVIRONMENT_SIDEWALK`, so these two suggested collection names were not created as duplicates.
