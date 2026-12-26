# Procedural Modelling Review — Industrial Urban City Block

**Working scene (backup copy):** `blender/restaurant_procedural_city_block.blend`
**Timestamped source backup:** `blender/backups/restaurant_street_environment.pre-city-block.20261226_111418.blend`
**Original approved scene (never overwritten):** `blender/restaurant_stage2_blockout.blend`
**Reproducible builder:** `blender/scripts/procedural_city_block_builder.py`
**Independent validator:** `blender/scripts/procedural_city_block_validation.py`
**Validation data:** `docs/PROCEDURAL_MODELLING_VALIDATION_DATA.json`
**Vision-review log:** `docs/PROCEDURAL_MODELLING_VISION_REVIEW.json`

---

## 1. Rendered Images (Required Views)

| View | Image path | Camera / engine |
|---|---|---|
| Top-down city-block view | `renders/procedural_city_block/CB_TOP_DOWN_CITY_BLOCK.png` | `CB_TOP_DOWN_CITY_BLOCK` (orthographic, 84 m scale), Cycles 48 samples, 1440×810 |
| Street-level café view | `renders/procedural_city_block/CB_STREET_LEVEL_CAFE.png` | `CB_STREET_LEVEL_CAFE` (28 mm, eye height 1.75 m), Cycles 48 samples, 1440×810 |
| 45-degree architectural view | `renders/procedural_city_block/CB_45_DEGREE_ARCHITECTURAL.png` | `CB_45_DEGREE_ARCHITECTURAL` (32 mm, elevated 3/4), Cycles 48 samples, 1440×810 |

Copies of all three PNGs are also placed in `web/public/street-environment/` for browser viewing.
The initial overexposed pass is archived in `renders/procedural_city_block/first_pass/` for auditability; the three paths above are the corrected final renders actually inspected visually.

---

## 2. Procedural City-Block Features Built

1. **Industrial urban café:** existing 25 × 18 m, 3.6 m wall-height structure preserved; entrance canopy and glass double doors at `D-ENT-01`; deepened extruded 3D main signage plus a double-sided projecting `CAFE` blade sign; south and east storefront windows with stone sills/heads and dark steel mullions; **new outdoor reflecting-pool terrace** in the front-right bay (`X 15.80..23.40`, `Y -2.80..-0.70`) with grid-tiled deck, 6.3 × 1.4 m dark-stone basin, reflective water shader, coping, stepping stones, fountain nozzles, benches and flower planters. Entrance, crosswalk (`X 7.0..10.2`) and bistro bay remain unobstructed.
2. **Three-storey building behind café:** `BLD_north_three_story` (`X -2..28`, `Y 21.5..33.5`, 10.6 m, 3 window rows).
3. **Two-storey commercial building on left:** `BLD_west_two_story` (`X -15..-0.4`, `Y 0..20`, 7.8 m, 2 window rows, `MERCER GOODS` storefront).
4. **East & south commercial buildings:** `BLD_east_offices`, `BLD_south_west`, `BLD_south_east`, plus new `BLD_south_corner` (`CORNER SUPPLY`) closing the south-east corner while keeping the open pocket plaza opposite the café.
5. **Intersecting two-lane roads:** south avenue (`Y -13.6..-3.4`) and east side street (`X 27.8..37.8`), white/yellow lane markings, zebra crosswalks, stop lines, storm drains and manholes.
6. **Grid-tiled sidewalks, benches & flower planters:** varied 0.8/1.0 m concrete slab grid with joints and height jitter, jointed curbs, curb ramp, 4 linked-duplicate benches + 2 terrace benches, café/plaza/terrace trough planters populated with low-poly flower blossoms in four colours.
7. **Low-poly street trees, L-shaped streetlamps, bollards & bins:** 12 low-poly icosphere-canopy trees (two frontage trees relocated to the opposite sidewalk to clear the terrace), 9 linked-duplicate L-shaped streetlamps with elbow brace and downward luminaire, 4 reflective crosswalk bollards, 6 bin objects, bicycle rack, hydrant and pedestrian signal.
8. **Rooftop HVAC & architectural details:** per-building AC units with fan discs plus joined HVAC duct runs, exhaust stacks with rain caps, roof access hatches, safety railings and parapet stone caps; pilasters, cornices, plinths, downspouts, awnings and balconies.

### Backup & preservation discipline
- Original `blender/restaurant_stage2_blockout.blend` was **not overwritten** (SHA256 `7DDEB8FB...349` unchanged from baseline); `blender/restaurant_street_environment.blend` also untouched (`5D188C88...72`).
- Builder snapshots and re-verifies all 12 `table_T01`–`table_T12` names/positions, 48 chairs, `D-ENT-01`/`D-EXT-02`/`D-EXT-03`, `W-01_frame`–`W-08_frame`, 6 `D-INT-04` objects, and exterior wall dimensions. No booking API, auth, database or booking logic was modified.

---

## 3. Geometry Validation

Independent script: `blender/scripts/procedural_city_block_validation.py` → `docs/PROCEDURAL_MODELLING_VALIDATION_DATA.json`

**Result: 20 PASS / 0 FAIL / 0 NOT TESTED** (including genuine vision-capable image inspection recorded in `docs/PROCEDURAL_MODELLING_VISION_REVIEW.json`).
Final scene: **697 objects, 642 meshes, 113,445 vertices, 98,777 polygons, 62 materials**. Build + 3 Cycles renders: 280.17 s.

| Check | Status | Detail |
|---|---|---|
| 12 tables preserved (names + positions) | PASS | all 12 exact |
| 48 chairs preserved | PASS | 48 chairs |
| 25 × 18 m café footprint | PASS | X 0.00..25.00, Y 0.00..18.00 |
| 3.6 m exterior wall height | PASS | 3.600 m |
| 0.20 m exterior wall thickness | PASS | 0.200 m |
| Approved doors + 8 windows preserved | PASS | `D-ENT-01`, `D-EXT-02`, `D-EXT-03`, `W-01_frame`..`W-08_frame` |
| `D-INT-04` screen + 0.92 m pass-through | PASS | 6 objects, 0.920 m clear gap |
| 1. Café canopy / 3D signage / storefront / reflecting-pool terrace | PASS | canopy, deepened 3D sign + blade sign, window metalwork, 6.3 × 1.4 m pool |
| 2. Three-storey building behind café | PASS | 3 storeys, Y 21.5..33.5 |
| 3. Two-storey commercial building on left | PASS | 2 storeys, X -15.0..-0.4 |
| 4. Surrounding commercial buildings east + south | PASS | east_offices + south_west + south_east + south_corner |
| 5. Intersecting two-lane roads + markings + crosswalks | PASS | 32 road objects, crosswalk + bollards |
| 6. Grid-tiled sidewalks, benches & flower planters | PASS | 5 benches, 29 planters, 4 flower-blossom meshes |
| 7. Low-poly trees, L-shaped lamps, bollards & bins | PASS | 12 trees, 9 lamps, L-shaped shared asset, bollards, 6 bin objects |
| 8. Rooftop HVAC & architectural details | PASS | 3 HVAC detail meshes, 6 building metalwork/HVAC meshes |
| No new geometry inside café interior | PASS | clear (vertex-level test) |
| `D-ENT-01` approach unobstructed | PASS | clear (vertex-level test) |
| 3 required rendered views generated | PASS | 3/3 PNGs at 1440×810, Cycles 48 samples |
| Renders non-blank (numeric variance) | PASS | 3/3 non-blank |
| Visual quality inspected by vision-capable model | PASS | `google/gemini-flash-lite-latest` viewed all 3 actual PNGs |

**Final render statistics** (`renders/procedural_city_block/city_block_build_summary.json`):
- `CB_TOP_DOWN_CITY_BLOCK.png` — 1,445,337 bytes, 74.59 s
- `CB_STREET_LEVEL_CAFE.png` — 1,438,558 bytes, 89.08 s
- `CB_45_DEGREE_ARCHITECTURAL.png` — 1,405,644 bytes, 69.63 s

---

## 4. Visual Findings (Actual Vision-Capable Image Review)

All three final PNGs were opened and described by a vision-capable model (`google/gemini-flash-lite-latest`) using the `read` tool on the actual files, with a second pass by `google/gemini-3.8-flash`. The first pass (`renders/procedural_city_block/first_pass/`) was also inspected and revealed a genuine defect that was then fixed.

### Iteration 1 defect (archived, now fixed)
- Severe overexposure / white blowout over the café, terrace and reflecting pool, plus chaotic black-and-coloured chromatic tearing at the bright boundary in all three views.
- **Root cause:** the legacy Stage 3 `Lighting` collection (`LIGHT_sun_blockout` 2.5, `LIGHT_sun_shadow` 3.2, `LIGHT_fill_main_shadow` 220 W, volumetric spots 1600–2200 W) stayed enabled alongside `LIGHTING_DAY` (`DAY_sun` 2.8, `DAY_sky_fill` 320 W) and the Nishita `TEX_SKY` sun disc; several volumetric shafts were also active.
- **Fix applied in builder:** isolate `Lighting`, `CAFE_LIGHTING`, `LIGHTING_GOLDEN`, `LIGHTING_NIGHT`; hide `VOL_atmosphere` / `VOL_shaft_vol_*`; disable `TEX_SKY.sun_disc`; `exposure = 0.0`; `cycles.sample_clamp_direct = 20.0`, `sample_clamp_indirect = 8.0`. Rebuilt from the original timestamped backup and re-rendered all three views.

### Iteration 2 — final renders, view-by-view

#### `CB_TOP_DOWN_CITY_BLOCK.png` (top-down city-block view)
- **Visible:** Orthographic block layout with the central single-storey café and its interior seating layout; 3-storey rear building, 2-storey west building and surrounding commercial blocks; intersecting two-lane roads with yellow dashed centre lines, white lane lines and striped zebra crosswalks; grid sidewalks, planters, benches and low-poly trees; rooftop HVAC boxes clearly dotted on roofs. Soft diagonal sunlight from upper right produces clean building shadows; exposure balanced, no clipping or chromatic artifacts.
- **Problems / artifacts:** Flat, clay-like procedural surfaces with little micro-variation; sidewalk/road borders look geometrically clean but artificial; the reflecting pool reads as a flat dark rectangle without visible ripples, depth or caustics from above.
- **Missing / weak details:** No visible surface wear, gravel or asphalt texture; rooftop detail is sparse from this elevation; vertical signage is naturally not legible from straight overhead.

#### `CB_STREET_LEVEL_CAFE.png` (street-level café view)
- **Visible:** Eye-level industrial urban café façade with double entrance doors and overhang canopy, clearly legible 3D signage **"INDUSTRIAL URBAN"** with smaller "RESTAURANT & CAFE" subtext, dark-framed storefront windows, outdoor reflecting-pool terrace in front of the right-hand windows with greenish-blue water, terrace tree and potted plants, tall L-shaped streetlamps, bollards, a bin and menu board near the left edge, and a zebra crosswalk on the foreground asphalt. Balanced daylight with soft downward/right shadows, crisp readable text, no overexposure or tearing.
- **Problems / artifacts:** Tree foliage reads as extremely low-poly faceted blocks, clashing with the more detailed architecture; pool water looks flat and opaque/mirror-like rather than transparent and refractive; walls and paving lack bump/normal-map depth, producing a smooth CG look; bollards and bins are minimal/partly obscured from this angle.
- **Missing / weak details:** Rooftop HVAC on the single-storey café is not visible from this low angle (HVAC is visible on taller background buildings); window reflections and visible interior depth are limited.

#### `CB_45_DEGREE_ARCHITECTURAL.png` (45-degree architectural view)
- **Visible:** Elevated three-quarter view of the whole block showing the café's open-top interior plan (partition walls, seating clusters, counter zones), 3-storey rear building, pinkish-brick 2-storey west building, surrounding commercial blocks, streets, crosswalks, street furniture, trees and rooftop HVAC units. Neutral grey/beige/terracotta palette with soft diagonal shadows defining volumes and recessed storefronts; clean, well-balanced exposure.
- **Problems / artifacts:** The café's white interior partition walls are exposed like a dollhouse cutaway with untextured surfaces and blocky furniture; surrounding roofs are plain flat grey planes with only a few simple box/cylinder HVAC units; rooftop clutter (pipes, vents, cables) is sparse; road markings and road wear are minimal.
- **Missing / weak details:** Roof membrane/gravel texture, brick mortar depth, extra rooftop mechanical detail and signage/facade weathering.

### Independent cross-check (`google/gemini-3.8-flash`, all 3 final PNGs)
A second vision-capable pass confirmed the exposure fix and legible 3D signage (`INDUSTRIAL URBAN`, `RESTAURANT & CAFE`, plus the projecting blade `CAFE` sign), the canopy with warm soffit, dark-framed storefront glazing showing interior pendant lamps and tables, the turquoise reflecting pool with sky/building reflections, L-shaped lamps, faceted low-poly trees and round planters, crosswalks, lane markings, grid sidewalks, 3-storey north building with window grids and roof railings, 2-storey pinkish-brick west building with pilasters, rooftop HVAC boxes with circular fan grilles, and flower planters with colourful blossoms. Additional visible defects reported:
- **Top-down ground-plane truncation:** black void at the far left / upper-left edges where the modeled ground plane ends.
- **Faint rectangular ghost patches on the asphalt** in the top-down view (possible decal/Z-buffer or shadow artifacts).
- **Pool water reads as a flat unshaded cyan polygon** from overhead, and as a pristine mirror plane without ripples or meniscus at street level.
- **Flat brick façades and featureless grey roofs** with no mortar relief, membrane seams, gravel, dirt gradients or drainage grading; **raw flat white cutaway wall tops** on the café in the elevated view; **zero-radius sharp edges** on curbs, stairs and parapets.
- **Empty neutral grey-green fog horizon** with no distant skyline silhouettes.

### Cross-cutting visual improvements
1. **Exposure discipline:** keep legacy Stage 3 `Lighting` disabled whenever `LIGHTING_DAY` is active; retain clamping and AgX exposure 0.0 for presentation renders.
2. **World/horizon & decals:** extend the ground plane beyond the orthographic top-down frame to remove the black void, check road decal Z-offsets against the asphalt to remove faint rectangular ghosting, and add subtle distant skyline silhouettes or fog graded to the horizon.
3. **Surface micro-detail:** procedural noise bump/displacement and roughness variation on asphalt, concrete sidewalk slabs, plaster walls, brick façades and flat roof membranes to eliminate the smooth clay-like look; add chamfered/bevelled curb and parapet edges.
4. **Water & glass:** give the reflecting pool subtle wave-normal ripples, slight transparency/refraction via `Transmission Weight` and IOR 1.333, and visible coping/basin depth; add subtle glass reflections and interior warm fill so storefront windows read as glazing rather than dark flat panels.
5. **Foliage & roof detail:** richer low-poly canopy silhouettes (more icosphere lobes / leaf clusters) and denser rooftop HVAC piping, vents, cable trays and gravel texture; cap raw cutaway wall tops with coping/flashings.
6. **Street-level legibility:** make bollards/bins slightly more prominent along the entrance approach without obstructing the 0.92 m `D-INT-04` pass-through or `D-ENT-01`.

---

## 5. Recommendations for Next Keyword: NOISE DISPLACEMENT

The next task should apply **procedural noise displacement** to the city block while keeping all approved geometry and coordinates intact. Based directly on the visible flatness and artifacts in the final renders, prioritise:

0. **Prerequisite visual cleanup (before/alongside displacement):** extend the ground plane so the top-down orthographic frame has no black void; raise or inset road decal markings slightly to eliminate the faint rectangular ghost patches on the asphalt; keep the isolated daytime lighting setup so exposure remains safe.

1. **Asphalt roads (`ROAD_*`, MAT_SE_ASPHALT):** layered multi-scale noise (fine grain + coarse patchiness) driving Bump/Normal plus true mesh Displacement on subdivided road planes, with subtle roughness variation and worn tyre tracks. This addresses the flat, pure-grey roads seen in the top-down and 45-degree views.
2. **Grid-tiled sidewalks & terrace paving (`ENVIRONMENT_SIDEWALK`, `TERRACE_grid_paving`):** low-amplitude noise displacement (≈3–8 mm) on slab tops and joint edges for uneven settlement, plus aggregate speckle in colour/roughness so tiles stop reading as uniform clay.
3. **Café plaster/concrete and neighbouring brick façades (`MAT_SE_PLASTER_DARK`, `MAT_SE_BRICK`, `MAT_SE_CONCRETE`):** fine stucco pitting and brick/mortar relief via noise + Voronoi/Brick-texture displacement, plus grime streaks near plinths and sills; directly fixes the untextured white interior partitions and smooth exterior walls noted in the street-level and 45-degree reviews.
4. **Flat roof membranes (`BLD_*_roof`, HVAC surrounds):** gravel/felt grain displacement and patchy weathering to break up the plain grey roof planes visible from above.
5. **Reflecting-pool water (`TERRACE_reflecting_water`, `MAT_CB_WATER_REFLECT`):** gentle animated wave-noise normal/bump displacement (not large geometry offsets) with transparent/refractive shading to remove the flat opaque panel look; keep water level below coping and clear of stepping stones.
6. **Low-poly foliage (`TREE_canopy_*`, flower blossoms):** mild noise displacement of canopy lobe vertices and per-leaf colour variation to soften the faceted blocky silhouettes while retaining the low-poly style.
7. **Constraints to preserve:** run on a fresh timestamped backup of `blender/restaurant_procedural_city_block.blend`; never alter the 25 × 18 m café footprint, the 12 table names/positions, 48 chairs, `D-ENT-01` / `D-EXT-02` / `D-EXT-03`, `W-01_frame`..`W-08_frame`, the 0.92 m `D-INT-04` gap, or the entrance/terrace circulation; keep displacement modest so furniture, planters and water stay grounded and no new intrusions appear inside the café. Keep the isolated daytime lighting setup so visual reviews remain exposure-safe.

**Explicitly not started:** NOISE DISPLACEMENT implementation, any commit/push to GitHub, and any deployment.
