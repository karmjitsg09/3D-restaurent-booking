# Stage 2E — Vision-Capable Visual Inspection Report (READ-ONLY)

**Project:** `E:\cafe 3d booking application`  
**Report date:** 2026-12-24  
**Inspection type:** Genuine vision-model inspection of the nine existing Stage 2E renders — read-only  
**Primary inspector:** `opencode/muse-ember-1.1-free` (all 9 images)  
**Independent corroborator:** `opencode/mimo-v2.6-flash-free` (all 9 images cross-checked)  
**Status:** **Stage 2E technical implementation: PASS · V7 visual review: COMPLETED (vision-model) · Stage 2E visual acceptance: PARTIAL · Stage 2 final approval: PENDING · Stage 3: NOT AUTHORIZED**  
**Compliance disclaimer:** No accessibility, fire, structural, egress, or building-code compliance is claimed or verified.

---

## 1) Inspection date and scope

- **Date:** 2026-12-24.
- **Scope:** Genuine visual inspection of the nine existing full-resolution (1920×1080) PNGs in `docs/stage-2/renders_stage2e/`, using already-configured, vision-capable OpenCode models accessed through read-only subagents calling the `read` tool. No image was modified, regenerated, or replaced.
- **Boundaries honored:** no `.blend` or `blender/scripts/stage2_blockout.py` change; no light, camera, geometry, material, furniture, or scene-setting change; no render regeneration; no modification of previous reports, backups, or evidence; no application/database/backend/deployment change; no configuration or security change; no package/plugin/model install; no upload of project images to an external service; no commit/push/deploy; no Stage 3; no automatic Stage 2 approval. **Only this new Markdown report was created.**
- **Evidence categories kept strictly separate:**
  | Category | Meaning |
  |---|---|
  | **Direct vision-model observations** | Genuine visual perception of the PNG content by two configured vision-capable models, with independent cross-checks and any status disagreements disclosed |
  | **Programmatically measured** | Earlier luminance/percentile/clipping statistics and hashes from local PNGs — not visual findings |
  | **Earlier user-provided descriptions** | Written 7 PROVISIONAL PASS / 2 PARTIAL labels from `STAGE_2E_VISUAL_ACCEPTANCE_REVIEW.md` |
  | **Unverified assumptions / NOT TESTED** | Not established by vision inspection (e.g. code compliance, exact object labels visible in-image) |

---

## 2) Vision model capability verification

| Model / tool | Verification result |
|---|---|
| Active model `opencode/big-pickle` | **Not vision-capable.** A prior `browse.screenshot` image was rejected by the harness: `this model does not support image input`. |
| `opencode/nemotron-3.5-super-vl-free` (name suggests VL) | Configured and `active`, but **endpoint unavailable**: two independent read-only subagent probes both failed with `Upstream request failed: Endpoint is unavailable.` A model-agnostic subagent dispatch succeeded, isolating the failure to this model's endpoint. Not used. |
| `tools.classify` | Text/JSON input only; no image input. |
| `opencode/muse-image-2.0`, `opencode/seedream-5.5`, `opencode/grok-imagine-image-2.0` | Image **generation** models (type `image`), not visual understanding. Not used. |
| **`opencode/muse-ember-1.1-free`** | **GENUINE VISION CONFIRMED.** Returned concrete, view-discriminating visual details on `read` of PNGs: e.g. `CAM_entrance` (tan tabletop slabs, chunky grey block chairs, one dark-grey wall panel, right-side freestanding partitions, hard triangular shadows); `CAM_top_down` (12 tan tables: 4×2 left, 2 right-centre, 2 bottom-right, near-black rooms, broad diagonal bright band); `CAM_window_dining` (two cropped tan tables, four blue-teal wall panels, even diffuse light, no bright hotspot). **Primary inspector for all nine images.** |
| **`opencode/mimo-v2.6-flash-free`** | **GENUINE VISION CONFIRMED.** Three independent probes of `CAM_entrance` produced consistent concrete details matching Muse Ember (tan rectangular tables, grey cube chairs, left dark-grey wall panel, tall right-side partitions, sharp diagonal shadows); its `CAM_top_down` description independently matched the 4×2 + 2 + 2 table layout, rectangular footprint, high-contrast diagonal bright zone, dark rooms, and jagged wall/chair edges. Subsequently cross-checked **all nine** renders independently. **Independent corroborator.** |

**Capability conclusion:** genuine visual understanding was available without installing anything, changing configuration, or uploading images externally. No API keys, tokens, or private configuration values were accessed or exposed.

---

## 3) All nine individual inspection results

Statuses below are **direct vision-model assessments** under strict blockout-visual criteria (composition, readability, representation, lighting, artifacts, intended purpose), **not** automatic PASS conversions of earlier user descriptions. No FAIL was found on the Stage 2E lighting change itself.

### 3.1 `CAM_entrance.png` — **PARTIAL**
- **Loaded / visually inspected:** Yes (Muse Ember; corroborated by MiMo, 3 independent probes).
- **Visible observations:** Eye-level interior view across dining rows; tan rectangular tabletop slabs with bulky grey-brown block chairs (featureless cubes, no backs/legs); broad off-white back wall with one dark-grey rectangular panel; tall narrow pale column and several freestanding grey partitions on the right; dark-grey featureless band above the walls; hard-edged triangular/rectangular shadows from upper-left; central light-grey aisle readable between cropped foreground tables.
- **Strengths:** Table rows, central aisle, back wall, and partition layout are clear; coherent single-source lighting; no blown highlights or visible artifacts.
- **Defects / concerns:** No identifiable entrance door, threshold, handle, or signage; blank left/back wall; large cropped foreground tabletops and chairs occlude circulation read; dark recesses behind right partitions approach black; destination of central route ambiguous.
- **Interpretation:** Reads as an interior view from near the seating area rather than a clear exterior entrance approach. These are pre-existing blockout/framing limitations, not Stage 2E light regressions.
- **Prior user description:** PROVISIONAL PASS (vision-model assessment is stricter).

### 3.2 `CAM_front_south.png` — **PARTIAL**
- **Loaded / visually inspected:** Yes (Muse Ember; corroborated by MiMo).
- **Visible observations:** Straight-on south elevation; long shallow light-grey wall band floating in a dark-grey void, occupying only the middle ~25% vertically; one dark-grey door left of centre; five muted blue-grey square/rectangular window panels (one right of door, four grouped to the right, last narrower); flat uniform lighting with no meaningful shadow or relief; no ground plane, surrounding context, frames, mullions, handles, or visible wall thickness. No interior tables visible.
- **Strengths:** Overall façade proportions, door position, and opening spacing are immediately legible; no clipping or artifacts.
- **Defects / concerns:** Excessive empty background and undersized subject; no entrance approach or ground line; flat schematic opening patches; MiMo additionally observed the dark door's bottom edge extending slightly below the wall's lower edge (visual appearance only — not verified as a geometry defect).
- **Prior user description:** PROVISIONAL PASS.

### 3.3 `CAM_iso_overview.png` — **PASS**
- **Loaded / visually inspected:** Yes (Muse Ember; corroborated by MiMo).
- **Visible observations:** High oblique roofless isometric-style view of the full rectangular footprint diagonally across the frame; light-grey perimeter walls and interior partitions forming connected zones and smaller back/service compartments; blue-grey window panels on far and near-right walls; dark door-like panels; approximately 12 tan rectangular tables with 2–6 grey block chairs each, including a longer multi-seat table in the upper-right room; central corridor and routes between partition gaps visible; strong hard-edged directional shadows.
- **Strengths:** Clearest overall comprehension of zoning, circulation, furniture distribution, and façade openings; substantial footprint visible; no clipping or major artifacts.
- **Defects / concerns:** Dark bottom-centre compartment and back-left service bays lose detail; minor bottom-edge crop noted by MiMo; stark shadows and low-detail block furniture. These do not prevent the view from communicating its intended purpose.
- **Prior user description:** PROVISIONAL PASS (vision-model assessment agrees at PASS).

### 3.4 `CAM_main_dining.png` — **PARTIAL**
- **Loaded / visually inspected:** Yes (Muse Ember; corroborated by MiMo with a differing status — see below).
- **Visible observations:** Elevated oblique interior view diagonally across the room; brown table tops with dark pedestal legs and tall solid grey-brown block chairs; pale left/right walls and grey background partitions; dark rectangular panel partly cropped at far-left wall; blue-grey panels and a brighter blue rectangle in the distant background; broad light-grey floor route between table groups; diffuse overall lighting with distinct shadows beneath furniture and partitions; bright left wall not obviously clipped; darker areas behind central partitions.
- **Strengths:** Multiple dining groups, circulation space, and background partitions visible together; no major rendering breaks or overexposure.
- **Defects / concerns:** Bottom-centre foreground table/chairs are cropped and prominent (partial obstruction, though main room remains visible); block chairs ambiguous as seating; left wall largely blank; private-dining entrance **ambiguous** — a gap between background blue-grey partition panels at upper right with small tables beyond suggests a passage but is not clearly presented as a finished entrance.
- **Cross-model note:** MiMo independently assessed **PASS** on this view — ~8–9 tan pedestal tables with 3–4 cube chairs, readable aisles, strong upper-left directional key with crisp shadows, balanced exposure and no clipping or artifacts. MiMo likewise noted foreground tables clipped along the lower ~quarter of the frame and a distant, under-emphasised rear glass-panelled passage into private dining. Both models agree on the visible facts; they differ on whether the cropped foreground and ambiguous entrance warrant PARTIAL. The conservative **PARTIAL** from the primary inspector is retained.
- **Prior user description:** PROVISIONAL PASS (Muse Ember stricter; MiMo agrees at PASS).

### 3.5 `CAM_perspective.png` — **PASS**
- **Loaded / visually inspected:** Yes (Muse Ember; corroborated by MiMo, both PASS).
- **Visible observations:** High oblique dollhouse cutaway of nearly the entire rectangular floorplate diagonally against a dark-grey surround, roof removed; perimeter walls, internal partitions, room divisions, and circulation gaps generally clear; light-blue rectangles along right/lower-right walls read as windows; dark rectangle near top wall reads as a door/opening; internal blue-grey panels near centre; brown tables with block chairs in lower-left/main area, centre, and upper-right; broadly even interior illumination with partition shadows; darker lower-centre enclosed rooms.
- **Strengths:** Complete footprint, zoning, window placement, and general circulation visible simultaneously; no obvious overexposure or major artifacts; no unexpected foreground obstruction (camera outside/above model).
- **Defects / concerns:** Furniture small and chair form indistinct at this distance; some lower-centre rooms dark; wall cut height limits full-height door/window understanding.
- **MiMo corroboration:** **PASS** — high-angle axonometric cutaway, ~11–12 main-grid table sets plus rear/right and far-right groups, four blue windows on the right long wall, one on the near-right short wall, dark far-wall door, long light-grey servery/counter against the left wall, consistent diagonal shadows, no clipping or artifacts; near-bottom partitions hide some floor and bottom-right enclosed room is near-black, judged acceptable for a cutaway.
- **Prior user description:** PROVISIONAL PASS (both vision models agree at PASS).

### 3.6 `CAM_private_dining.png` — **PARTIAL**
- **Loaded / visually inspected:** Yes (Muse Ember; corroborated by MiMo, both PARTIAL).
- **Visible observations:** Straight-on view across two foreground long brown tables and tall block chairs toward a central partition wall and pass-through bay; two large off-white partitions flank a centred opening containing two pale blue-grey panels with dark vertical edges; narrow central passage leading to a corridor-like space; dark bench/block arrangement in darkened left background; bright pale foreground partitions without obvious clipping; dark upper band above walls; floor shadows around foreground tables and through the bay.
- **Strengths:** Central pass-through bay clearly centred and aligned; glass panels distinguishable by colour/edges from white partitions; foreground tables legible; no major geometric artifacts.
- **Defects / concerns:** White partitions and opaque-appearing glass panels dominate the frame and conceal most of the private-dining seating behind the bay; only indistinct edge-on block forms visible beyond; glass does not visibly transmit the view; block chairs lack seating features; large dark upper band uses frame area.
- **MiMo corroboration:** **PARTIAL** — symmetric framing makes the central pass-through bay unmistakable; pale blue glass panels render opaque/matte with no transparency or reflections; white slabs and glass occupy roughly the middle two-thirds and wall off left/right thirds so the private dining interior is only glimpsed through a narrow slot; foreground tables clipped at bottom edge; thin dark seams along exposed partition tops; even ambient light with soft floor/contact shadows, no blowouts, crushed blacks, clipping, or z-fighting. MiMo additionally observed further tables/chairs visible at mid-depth and deeper beyond the bay, confirming the spatial connection.
- **Prior user description:** PROVISIONAL PASS (both vision models agree at PARTIAL).

### 3.7 `CAM_side_east.png` — **PARTIAL**
- **Loaded / visually inspected:** Yes (Muse Ember; corroborated by MiMo, both PARTIAL).
- **Visible observations:** Straight-on east elevation; long shallow light-grey wall centered horizontally in the lower-middle, spanning most of the width but a small fraction of the height; thin darker strip along base; three flat blue-grey square window panels (left, near-centre, centre-right) and one narrow dark vertical door rectangle at the right; flat uniform lighting with virtually no shadow modelling; no roof detail, ground plane, context, frames, mullions, handles, sills, or glazing reflections; no interior tables visible.
- **Strengths:** Whole wall length and positions of three windows and one door are clear; no clipping or rendering artifacts.
- **Defects / concerns:** Poor vertical framing with excessive empty dark background; flat surface markings rather than architectural openings; no evidence of wall thickness or glazing depth. Consistent with known pre-existing elevation limitations.
- **MiMo corroboration:** **PARTIAL** — whole wall length visible as a horizontal band in a dark-grey void (~45% empty above), three square blue-grey window panels and one dark vertical door at far right, no wall thickness, frames, sills, roof, or ground contact; flat ambient wash with no cast shadows, no clipping or artifacts; valid but information-poor minimal elevation check.
- **Prior user description:** PROVISIONAL PASS (both vision models agree at PARTIAL).

### 3.8 `CAM_top_down.png` — **PARTIAL** (critical)
- **Loaded / visually inspected:** Yes (Muse Ember; corroborated by MiMo with a differing status — see below).
- **Visible observations:** Direct overhead plan view, full rectangular building footprint inside frame with dark-grey margin; 12 tan rectangular tables (two rows of four left/centre, two larger right-centre, two smaller bottom-right) with small grey square chairs around most; thin light outer wall and internal partitions dividing top-left large room, narrow top rooms, central/right dining areas, and bottom rooms; small gaps for some doors; continuous dark-grey surround; very dark/near-black top-left, narrow top, and bottom-left rooms; broad hard-edged diagonal band of light from top-centre toward bottom-centre/right; long, jagged polygonal shadows from tables, chairs, and walls.
- **Strengths:** Complete footprint visible; room divisions traceable; most tables and chairs distinguishable; brighter right-hand dining zone is light grey rather than blown white.
- **Defects / concerns:** Extreme lighting contrast; diagonal bright band and triangular shadows dominate the central circulation and compete with walls/routes; some doors, lower-left table/chairs, and dark-room contents merge into shadow; stepped/jagged shadow boundaries. No pure-white clipped region visible.
- **Cross-model note:** MiMo independently assessed **PASS** on this view — complete orthographic floor plan with perimeter and internal partitions visible edge to edge, 12 tables (2 rows of 4 left = 8, 2 right 4-tops, 2 bottom-right 2-tops) and clearly distinguishable small grey chair blocks, wide unobstructed central aisle, right/window zone **not excessively bright** (floor tone and furniture detail retained, no blowout/clipping), no clipping or artifacts. MiMo also observed the pronounced diagonal bright/dark shadow banding dominating the centre and top-left/bottom-left rooms crushed near-black, but judged the plan legible ("draws the eye without obstructing layout reading"). Both models agree on the physical visual facts; they differ on whether the diagonal spill is distracting enough to warrant PARTIAL. Given programmatic **V6 PARTIAL** (`+4.33` > ≤3) and Muse Ember's "distracts" finding, the conservative **PARTIAL** is retained for top-down spill.
- **Prior user description:** PARTIAL (Muse Ember agrees; MiMo stricter-by-facts, less strict on threshold).

### 3.9 `CAM_window_dining.png` — **PARTIAL** (critical)
- **Loaded / visually inspected:** Yes (Muse Ember, including dedicated cross-check; corroborated by MiMo with a differing status — see below).
- **Visible observations:** Symmetrical eye-level/slightly downward interior view toward a plain grey window wall; four large blue-grey rectangular panels across the upper wall (partial panels at both edges, tops cropped); two tan rectangular tables at left and right foreground/midground, both cropped at outer ends; four chunky block chairs per table with foreground chairs heavily cropped at bottom corners; wide empty unobstructed central aisle; diffuse, fairly even illumination across floor, tables, and wall with slight darkening toward wall base; soft, faint contact shadows under tables/chairs; no obvious bright AREA-light patch or blown hotspot; dark camera-facing sides of block chairs from solid shading; no visible clipping or major rendering artifact.
- **Strengths:** Both target tables present in a balanced composition; tabletop surfaces clearly distinguishable from block chairs; central circulation clear; lighting even without an artificial hotspot; no excessively dark cast shadows.
- **Defects / concerns:** Window tops and table outer ends cropped; oversized cropped foreground chair blocks dominate bottom corners; chairs remain featureless blocks; window panels are flat, frameless, opaque blue-grey with no mullions, reflections, or exterior view; central floor is empty; individual labels `T09`/`T10` cannot be verified from the image alone. These are pre-existing blockout/framing limitations, not Stage 2E light defects.
- **Cross-model note:** MiMo independently assessed **PASS** on this view — symmetric eye-level shot with two window-side tables flanking a wide central aisle and four evenly spaced large blue window panels; warm tan tabletop surfaces contrast clearly with grey block chairs; "natural, soft" lighting with gentle floor gradient, subtle contact shadows, slight brightening toward the wall, **no obvious artificial bright patch**, **no excessively dark shadows**, and no clipping, banding, or artifacts. MiMo's listed concerns are the flat opaque blue window slabs (weakest element), low-contrast monochrome palette, and plain box chairs. Both models agree on the Stage 2E lighting facts (even, diffuse, no hotspot, no clipping, no excessively dark cast shadows); they differ on whether the cropped tables/window tops and opaque placeholder glazing warrant PARTIAL. The conservative **PARTIAL** from the primary inspector is retained for overall view quality, while **window-dining lighting quality itself is a shared PASS**.
- **Prior user description:** PARTIAL (Muse Ember agrees; MiMo's lighting assessment is PASS).

---

## 4) Detailed `CAM_window_dining` analysis (Stage 2E light)

| Critical question | Direct vision-model answer (both models agree unless noted) |
|---|---|
| Are T09 and T10 clearly visible? | **Yes as two window-side tables** (left and right), clearly visible but cropped at their outer ends. Exact object labels cannot be read from the image; identification as T09/T10 relies on prior scene/LOS documentation, not visual labels. |
| Are table surfaces and chairs distinguishable? | **Yes, at blockout level.** Warm tan tabletop slabs (MiMo notes visible edge thickness) contrast clearly with grey-brown block chairs; chairs have no backs, legs, or seat detail, and foreground chairs are heavily cropped. |
| Is lighting naturally distributed? | **Yes.** Muse Ember: diffuse and fairly even across floor, tables, and wall with slight darkening toward the wall base. MiMo: "natural, soft" with gentle floor gradient, subtle contact shadows, slight brightening toward the wall. Visually corroborates measured mean 55.06 → 97.33 and largest 32-bin share 77.97% → 31.70%. |
| Does the new AREA light produce an obvious bright patch? | **No (both models).** No obvious bright rectangular patch, hotspot, or blown highlight on floor, tables, or wall. Consistent with 0.000% clipping and `>160` only 0.29% (V4 PARTIAL: below the predicted 5–25% band, but with no over-brightening). |
| Are shadows excessively dark? | **No (both models).** Cast/contact shadows are soft and moderate; dark areas retain detail. The camera-facing sides of the block chairs are dark from solid shading, not excessively dark cast shadows. Consistent with `<40` 1.35% (down from 11.1%). |
| Are windows and glass panels readable? | **Readable as four flat blue-grey window panels only**, not realistic glass: no frames, mullions, sills, reflections, or exterior view; tops cropped. MiMo calls this the weakest element. Matches the known opaque `_frame` placeholder limitation (α = 1.0; 0.0% sky/exterior by prior programmatic grid analysis). |

**Window-dining conclusion:** **Both vision models independently confirm the Stage 2E lighting quality as a PASS** — even, diffuse, natural, unclipped, no artificial bright patch, no excessively dark shadows. The overall view remains **PARTIAL** under the primary inspector (and PARTIAL in the earlier user description) because of **pre-existing blockout framing, opaque glazing placeholders, and primitive chair forms**, not any lighting defect introduced in Stage 2E.

---

## 5) Detailed `CAM_top_down` spill analysis

| Critical question | Direct vision-model answer (both models agree unless noted) |
|---|---|
| Is the complete floor plan visible? | **Yes (both models).** All four outer perimeter edges lie inside the frame with a dark-grey margin; perimeter and internal partitions visible edge to edge, including top-left back-of-house room, top-centre/right rooms, bottom-left stalls, bottom-centre rooms, and main dining hall. |
| Are all tables and chairs distinguishable? | **Yes, with dark-region caveats.** 12 tan tables are countable (4×2 left = 8, 2 right-centre, 2 bottom-right); MiMo judges table/chair distinguishability "good"; Muse Ember notes lower-left table/chairs and parts of the leftmost upper table partially merge into shadow, and both note top-left/bottom-left rooms crushed near-black (Muse Ember: "not equally"; MiMo: back-of-house/restroom areas too dark to read). |
| Is the newly illuminated window zone excessively bright? | **No (both models) — no visible clipping / not blown out.** The brighter right-hand dining zone is light grey rather than pure white, retaining floor tone and furniture detail; consistent with 0.000% clipping and `>160` 5.09%. |
| Does the brightness spill distract from the overall layout? | **Models differ on severity, agree on the facts.** Both see a pronounced broad hard-edged diagonal bright band with long triangular/jagged shadows dominating the centre. Muse Ember: **Yes, distracts** — competes with walls and routes, obscures some thresholds. MiMo: **PASS threshold** — "draws the eye without obstructing layout reading", plan stays legible. Given programmatic **V6 PARTIAL** (`+4.33` mean delta, 1.33 above ≤3), the conservative **PARTIAL** is retained. |

**Top-down conclusion:** the spill is **visually prominent and judged distracting by the primary inspector, but not blown out or clipped**. No exposure change contributed; the band reflects the top-down camera directly seeing the newly lit window-dining area plus strong directional shadows. V6 remains **PARTIAL**; no silent conversion to PASS.

---

## 6) Comparison with existing V1–V8 results

Existing programmatic statuses are preserved verbatim from `STAGE_2E_LIGHTING_IMPLEMENTATION_REPORT.md` §7 and `STAGE_2E_VISUAL_ACCEPTANCE_REVIEW.md` §4.3; **only V7 is updated in this NEW report** because genuine visual inspection has now been completed.

| ID | Criterion | Existing status | Updated in this report | Relationship to visual findings |
|---|---|---|---|---|
| **V1** | Scene diff: exactly one approved light; 0 other changes; 0 mesh issues | **PASS** | **PASS (unchanged)** | Independent verification, not visual. |
| **V2** | Window-dining mean 85–115, median 75–105, P95 125–160 | **PASS** | **PASS (unchanged)** | 97.33 / 97.7 / 135.8; visual evenness consistent. |
| **V3** | std ≥28, P95−P5 ≥75, largest 32-bin share <45% | **PASS** | **PASS (unchanged)** | 29.31 / 90.1 / 31.70%; visual flattening resolved. |
| **V4** | `<40` ≤4%; `>160` 5–25% | **PARTIAL** | **PARTIAL (unchanged — not silently passed)** | `<40` 1.35% PASS; `>160` 0.29% below predicted band, no clipping; vision sees no hotspot, agreeing with "no over-brightening". |
| **V5** | Clipping `<1%` on all nine renders | **PASS** | **PASS (unchanged)** | 0.000% all nine; vision finds no blown highlights. |
| **V6** | Other views mean \|Δ\| ≤3 (≤8 private dining); private `>160` ≤5 pp | **PARTIAL** | **PARTIAL (unchanged — not silently passed)** | `CAM_top_down` +4.33; vision confirms diagonal bright band distracts from floor plan. |
| **V7** | Human visual review of full-resolution `CAM_window_dining.png` + 9-render contact sheet | **NOT TESTED** | **COMPLETED (vision-model inspection; PASS as inspection coverage, not human sign-off)** | All nine full-resolution PNGs individually inspected by two independent genuine vision-capable models; `CAM_window_dining` lighting quality PASS in both (overall composition conservative PARTIAL), `CAM_top_down` spill conservative PARTIAL (MiMo PASS). This does **not** constitute human Stage 2 approval. |
| **V8** | Prior render hashes unchanged; pre-Stage-2E backups verified | **PASS** | **PASS (unchanged)** | Independent hash verification, not visual. |

No PARTIAL or NOT TESTED implementation status (V4, V6, compliance) has been silently converted to PASS.

---

## 7) Overall visual acceptance matrix

Allowed statuses: **PASS / PARTIAL / FAIL / NOT TESTED / NOT AUTHORIZED**.

| Category | Status | Basis |
|---|---|---|
| Genuine vision capability available | **PASS** | `opencode/muse-ember-1.1-free` + `opencode/mimo-v2.6-flash-free` confirmed by view-discriminating visual descriptions |
| All nine PNGs loaded and visually inspected | **PASS (9/9)** | Full-resolution `read` on each exact file; no image inaccessible |
| Window-dining lighting improvement (visual) | **PASS** | Even, diffuse, unclipped illumination; no artificial bright patch; soft shadows; `<40` 1.35%, 0.000% clipping corroborated |
| Window-dining overall composition/readability | **PARTIAL** | Two tables and four blue-grey panels visible but cropped; opaque flat glass placeholders, featureless block chairs |
| Top-down spill (visual) | **PARTIAL** | Full plan and 12 tables visible, no clipping, but diagonal bright band/jagged shadows distract (V6 PARTIAL) |
| Other eight views preservation (visual) | **PARTIAL** | Primary inspector (Muse Ember): 2 PASS (`iso_overview`, `perspective`), 6 PARTIAL (`entrance`, `front_south`, `main_dining`, `private_dining`, `side_east`, `top_down`); MiMo: 5 PASS (`iso_overview`, `perspective`, `main_dining`, `top_down`, `window_dining`), 4 PARTIAL (`entrance`, `front_south`, `private_dining`, `side_east`). PARTIAL items are predominantly pre-existing blockout/framing limitations, not Stage 2E lighting defects |
| Visible rendering artifacts / clipping | **PASS** | No blown highlights, clipping, or geometric rendering breaks observed; jagged shadow edges and dark recesses are blockout/EEVEE limitations |
| Stage 2E technical implementation | **PASS** | Preserved: single 160 W AREA light, 167→168 objects, 3→4 lights, 0 unexpected differences, V1/V2/V3/V5/V8 PASS |
| V7 visual review coverage | **PASS (vision-model)** | Genuine visual inspection of all nine images completed; human sign-off still pending |
| V4 / V6 programmatic thresholds | **PARTIAL** | Unchanged: V4 `>160` 0.29%; V6 `CAM_top_down` +4.33 |
| Stage 2E visual acceptance | **PARTIAL** | No lighting defect found, but documented PARTIAL composition/spill items and earlier user PARTIAL descriptions remain open |
| Restroom/accessibility compliance | **NOT TESTED** | Outside visual inspection scope |
| Building-code/fire/egress/structural compliance | **NOT TESTED** | Outside visual inspection scope |
| Stage 2 final approval | **PENDING** | Explicit human approval not granted |
| Stage 3 | **NOT AUTHORIZED** | Not started |

**Visual status tally (0 FAIL in either model):**
| View | Muse Ember (primary) | MiMo (cross-check) | Consensus |
|---|---|---|---|
| `CAM_entrance` | PARTIAL | PARTIAL | **PARTIAL** |
| `CAM_front_south` | PARTIAL | PARTIAL | **PARTIAL** |
| `CAM_iso_overview` | PASS | PASS | **PASS** |
| `CAM_main_dining` | PARTIAL | PASS | **Conservative PARTIAL** (disagreement disclosed) |
| `CAM_perspective` | PASS | PASS | **PASS** |
| `CAM_private_dining` | PARTIAL | PARTIAL | **PARTIAL** |
| `CAM_side_east` | PARTIAL | PARTIAL | **PARTIAL** |
| `CAM_top_down` | PARTIAL | PASS | **Conservative PARTIAL** (V6 PARTIAL; disagreement disclosed) |
| `CAM_window_dining` | PARTIAL | PASS | **Conservative PARTIAL** overall; **lighting quality PASS (both models)** |

---

## 8) Remaining concerns and limitations

1. **Vision-model vs human sign-off:** genuine visual understanding was performed by configured models, not by the human reviewer. V7 inspection coverage is complete, but **Stage 2 final approval remains PENDING explicit human approval**.
2. **Top-down diagonal brightness spill (V6 PARTIAL):** visually distracting even though not clipped; mean +4.33 exceeds ≤3 by 1.33.
3. **Window-dining highlight band (V4 PARTIAL):** `>160` 0.29% below the predicted 5–25% band; vision confirms no artificial hotspot or clipping, so this is not a visual defect but remains an unmet predicted numeric band.
4. **Pre-existing blockout limitations (unchanged by Stage 2E):** opaque solid `_frame` window/door placeholders (α = 1.0, no mullions/glass depth/exterior view; 0.0% sky in `CAM_window_dining`); primitive block chairs/tables; cropped foreground furniture and window tops; flat shadowless exterior elevations with no ground plane or wall-depth cue; near-black service/partition recesses in overview views; jagged EEVEE shadow boundaries; no physical luminaire geometry.
5. **Cross-model agreement and disagreements:** Both models inspected all nine images. They agree on 6/9 statuses (`entrance` PARTIAL, `front_south` PARTIAL, `iso_overview` PASS, `perspective` PASS, `private_dining` PARTIAL, `side_east` PARTIAL) and on all core lighting facts (window dining even/unclipped/no hotspot/no dark cast shadows; top-down right/window zone not blown out, pronounced diagonal bright/dark banding). They differ on 3/9 status thresholds: `CAM_main_dining` (Muse Ember PARTIAL vs MiMo PASS), `CAM_top_down` (Muse Ember PARTIAL vs MiMo PASS), and `CAM_window_dining` (Muse Ember PARTIAL vs MiMo PASS). The conservative primary-inspector PARTIAL is retained for those three, with both models' observations disclosed above; **V6 and V4 remain PARTIAL** regardless. Minor counting/impression differences: MiMo estimated "~14 tables" in `CAM_top_down` while enumerating 8+2+2 = 12, matching Muse Ember's exact count of 12 and the documented 12-table inventory; MiMo's note that the `CAM_front_south` door appears to breach the wall's lower edge is a visual impression only and has **not** been verified as a geometry defect.
6. **Compliance:** accessibility, restroom, fire, egress, building-code, and structural compliance remain **NOT TESTED**.
7. **No further lighting change justified:** no additional light tuning, exposure/AgX change, or geometry change is recommended or performed without a separate investigation and explicit approval.

---

## 9) Recommended next step

**Smallest necessary next step:** human review of this report and the two critical views — `docs/stage-2/renders_stage2e/CAM_window_dining.png` and `docs/stage-2/renders_stage2e/CAM_top_down.png` — to decide whether the documented PARTIAL visual items (blockout framing/opaque glazing, and top-down diagonal brightness spill) are acceptable for Stage 2 final review.

- The Stage 2E **lighting change itself is visually sound**: no bright patch, no clipping, no excessively dark shadows, even illumination in `CAM_window_dining`. **Do not tune the 160 W light.**
- If the top-down spill is judged unacceptable, open a **separate, explicitly approved investigation** before any change; available hash-verified pre-Stage-2E backups support rollback only under explicit approval.
- **Stage 2 technical implementation: COMPLETE / PASS. Stage 2E visual acceptance: PARTIAL. Stage 2 final approval: PENDING until explicit human approval. Stage 3: NOT AUTHORIZED.**

---

## 10) Evidence references and change-control confirmation

- **Inspected files (unchanged):** the nine exact PNGs in `docs/stage-2/renders_stage2e/`; `CAM_window_dining.png` SHA-256 prefix `f7f575831bb2baa3…` matches the implementation report.
- **Source reports cross-referenced, not modified:** `STAGE_2E_LIGHTING_IMPLEMENTATION_REPORT.md`, `STAGE_2E_WINDOW_LIGHTING_INVESTIGATION.md`, `STAGE_2E_VISUAL_ACCEPTANCE_REVIEW.md`, `STAGE_2E_BROWSER_VISUAL_INSPECTION_REPORT.md`, `STAGE_2C_FINAL_INDEPENDENT_AUDIT.md`, `STAGE_2_FINAL_ACCEPTANCE_REVIEW.md`.
- **Hash confirmation:** `blender/restaurant_stage2_blockout.blend` = `8d38121e650072eae0a1bdc234e0a7a2169bf6f6996bccd7f16697eae177a2a5`; `blender/scripts/stage2_blockout.py` = `87687acb88e9f024ed0f1def50b69589e521e030d4b23855dd6e73aaa1b563a1` (unchanged).
- **Change control:** only this new Markdown report was created; no Blender scene, script, render, previous report, backup, application, database, Git, or deployment change occurred (`git status --short` = `?? blender/`, `?? docs/`).

**STOPPED — awaiting user review and explicit approval.**
