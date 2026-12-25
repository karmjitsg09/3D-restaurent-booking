# Stage 1.1 — Architectural Review and Finalization
Project: Industrial Urban Restaurant (3D Booking Application)
Status: **STAGE 1.1 REVISED DRAFT — AWAITING EXPLICIT APPROVAL**
Date: 2026-12-23
Supersedes: Stage 1 draft

## 0. Execution Boundary (strict)
This is **Stage 1 only** (review/finalization of plan). 
- No Stage 2 started.
- No detailed furniture geometry generated.
- No final Blender models created.
- No GLB files exported.
- No booking application, database, or deployment modified.
- No unverified architectural/regulatory requirement is marked PASS.

## 1. Approved Decisions (incorporated)
1. **Zone J (8m × 5m, X 17–25, Z 13–18)** approved as **BOH Corridor / Staff Support**.
2. **D-INT-06** optional kitchen food pass approved.
3. **D-EXT-03** optional north kitchen delivery door approved.
4. **D-INT-04** 3.0 m private dining opening approved **with industrial steel + glass privacy screen** (semi-private, maintains visual connection; screen details in Stage 3).
5. **All 12 dining tables and capacity assignments preserved** (48 seats total).
6. **Complete 25m × 18m external footprint preserved**.

## 2. Locked Project Configuration
- Theme: Industrial Urban
- Footprint: **25.0 m (X) × 18.0 m (Z)** = **450.0 m²** (fixed)
- Floors: 1
- Ground: Y = 0
- Axes: X West→East, Y vertical, Z South→North
- Main entrance: south-facing (Z = 0)
- Units: metres (1 Blender unit = 1 m)
- Tables: 12 (T01–T12), 48 seats

## 3. Wall Thickness & Geometry Assumptions
These are planning assumptions for blockout; they must be confirmed in Blender before final geometry.

| Element | Assumption | Notes |
|---|---:|---|
| Exterior wall thickness | 0.20 m | Inside face offsets inward from footprint (X0+0.2, X25-0.2, Z0+0.2, Z18-0.2) |
| Interior partition thickness | 0.12 m | Centered on zoning boundary unless noted |
| Main wall height | 3.60 m | To underside of ceiling/beam zone |
| Floor slab (visual) | 0.20 m | Top at Y=0 |
| Door height | 2.10 m | Nominal leaf height |
| Main entrance height | 2.40 m | Taller glazed/steel entry |
| Window sill / head | 0.90 m / 2.80 m | South/east dining windows |
| Structural columns | 0.30 × 0.30 m | Grid-aligned, placed to avoid circulation/table zones |

**Geometry rule:** zoning boundaries in Section 4 are nominal planning boundaries. Clear internal dimensions are calculated by subtracting wall/partition thicknesses (Section 5). Wall segments must be modeled as non-overlapping solids with openings cut at specified door/window positions.

## 4. Complete Room Dimensions (Nominal Zoning) & Area Calculations

| Zone | Name | Nominal Boundary (X, Z) | Nominal Size | Nominal Area | Program / Capacity |
|---|---|---|---:|---:|---|
| A | Main Dining Hall | X 0–17, Z 5–13 | 17.0 × 8.0 m | 136.0 m² | 8 tables (T01–T08), 28 seats |
| B | Kitchen | X 0–10, Z 13–18 | 10.0 × 5.0 m | 50.0 m² | Cook/prep/storage/service |
| C | Service & Utility | X 10–14, Z 13–18 | 4.0 × 5.0 m | 20.0 m² | Utility/staff circulation |
| D | Storage & Office | X 14–17, Z 13–18 | 3.0 × 5.0 m | 15.0 m² | Storage/admin |
| E | Private Dining | X 17–25, Z 5–13 | 8.0 × 8.0 m | 64.0 m² | 2 tables (T11–T12), 12 seats |
| F | Window-side Dining | X 15–25, Z 0–5 | 10.0 × 5.0 m | 50.0 m² | 2 tables (T09–T10), 8 seats |
| G | Reception | X 5–11, Z 0–5 | 6.0 × 5.0 m | 30.0 m² | Check-in/branding |
| H | Waiting Area | X 11–15, Z 0–5 | 4.0 × 5.0 m | 20.0 m² | Waiting seating |
| I | Restrooms | X 0–5, Z 0–5 | 5.0 × 5.0 m | 25.0 m² | 2 WC compartments + washbasin/vestibule |
| J | BOH Corridor / Staff Support | X 17–25, Z 13–18 | 8.0 × 5.0 m | 40.0 m² | Staff corridor, rear egress, support |
| **Total** |  | X 0–25, Z 0–18 | 25.0 × 18.0 m | **450.0 m²** | 12 tables / 48 seats |

**Area check:** 136+50+20+15+64+50+30+20+25+40 = **450.0 m²** (matches footprint exactly).

## 5. Clear Internal Dimensions (After Wall Thickness Assumptions)

Calculated using: exterior wall 0.20 m inward; interior partition 0.12 m centered on boundary (0.06 m to each side). Openings do not reduce wall thickness except at the opening itself.

| Zone | Nominal | Clear Internal (approx.) | Calculation notes |
|---|---:|---:|---|
| A Main Dining | 17.0 × 8.0 | **16.74 × 7.88 m** | W: 17.0-0.20(west ext)-0.06(E partition)=16.74. D: 8.0-0.06(south)-0.06(north)=7.88 |
| B Kitchen | 10.0 × 5.0 | **9.74 × 4.74 m** | W: 10.0-0.20-0.06. D: 5.0-0.06-0.20(north ext) |
| C Service | 4.0 × 5.0 | **3.88 × 4.74 m** | W: 4.0-0.06-0.06. D: 5.0-0.06-0.20 |
| D Storage/Office | 3.0 × 5.0 | **2.88 × 4.74 m** | W: 3.0-0.06-0.06. D: 5.0-0.06-0.20 |
| E Private Dining | 8.0 × 8.0 | **7.74 × 7.88 m** | W: 8.0-0.06-0.20(east ext). D: 8.0-0.06-0.06 |
| F Window Dining | 10.0 × 5.0 | **9.74 × 4.74 m** | W: 10.0-0.06-0.20. D: 5.0-0.20(south ext)-0.06 |
| G Reception | 6.0 × 5.0 | **5.88 × 4.74 m** | W: 6.0-0.06-0.06. D: 5.0-0.20-0.06 |
| H Waiting | 4.0 × 5.0 | **3.88 × 4.74 m** | W: 4.0-0.06-0.06. D: 5.0-0.20-0.06 |
| I Restrooms | 5.0 × 5.0 | **4.74 × 4.74 m** | W: 5.0-0.20-0.06. D: 5.0-0.20-0.06 |
| J BOH Corridor | 8.0 × 5.0 | **7.74 × 4.74 m** | W: 8.0-0.06-0.20. D: 5.0-0.06-0.20 |

**Note:** These are calculated planning clearances. Actual clear widths at door frames, built-up columns, and screen posts will be slightly less and must be verified in Blender dimension checks.

## 6. Door & Window Positions (Revised)

### 6.1 Doors / Openings

| ID | Type | Position (nominal) | Size (W×H) | Swing / operation | Connects | Notes |
|---|---|---|---:|---|---|---|
| D-ENT-01 | Main entrance (double leaf) | South wall, X 7.00–9.00, Z 0.00 | 2.00 × 2.40 m | Inward swing (both leaves) with hold-open option; clear path kept 1.8m+ | Exterior → Reception | Primary south entry. Threshold/level change NOT TESTED. |
| D-INT-01 | Wide opening (no door) | Reception/Main Dining boundary, X 6.50–9.50, Z 5.00 | 3.00 m clear opening | Open | Reception ↔ Main Dining | Visual connection; reduced from 4.0m to preserve wall segments/structure. |
| D-INT-02 | Wide opening (no door) | Waiting/Window Dining, X 15.00, Z 1.20–4.00 | 2.80 m opening | Open | Waiting ↔ Window Dining | Open flow; keeps south/east corner wall segment. |
| D-INT-03 | Wide opening (no door) | Waiting/Main Dining, X 11.80–14.20, Z 5.00 | 2.40 m opening | Open | Waiting ↔ Main Dining | Secondary guest flow. |
| D-INT-04 | Semi-private opening + screen | Main/Private Dining, X 17.00, Z 7.50–10.50 | 3.00 m opening | Fixed/swinging screen panels (detail Stage 3) | Main Dining ↔ Private Dining | **Industrial steel + glass privacy screen approved**. Must not block egress. |
| D-INT-05 | Service door | Kitchen/Main Dining, X 8.50–9.50, Z 13.00 | 1.00 × 2.10 m | Swings into Kitchen (north) | Kitchen → Main Dining | Keeps service traffic out of dining swing zone. |
| D-INT-06 | Kitchen food pass | Kitchen/Main Dining, X 3.00–5.00, Z 13.00 | 2.00 × 1.20 m (counter pass) | Counter opening (no swing) | Kitchen → Main Dining | **Approved optional**. Sill height ~1.05m (detail Stage 3). |
| D-INT-07 | Staff door | Kitchen/Service, X 10.00, Z 15.00–15.90 | 0.90 × 2.10 m | Swings into Service/Utility (east) | Kitchen ↔ Service | Clear of kitchen work line. |
| D-INT-08 | Staff door | Service/Storage, X 14.00, Z 15.00–15.90 | 0.90 × 2.10 m | Swings into Storage/Office (east) | Service ↔ Storage | Staff circulation. |
| D-INT-09 | Staff door | Storage/BOH Corridor, X 17.00, Z 15.00–15.90 | 0.90 × 2.10 m | Swings into BOH Corridor (east) | Storage ↔ BOH Corridor | Connects support chain to rear egress. |
| D-INT-10 | Restroom entry door (WC-1 access) | Restroom north partition, X 1.20–2.10, Z 5.00 | 0.90 × 2.10 m | Swings into restroom vestibule (south) | Public circulation ↔ Restroom vestibule | Privacy offset; no direct sightline to dining. |
| D-INT-11 | Restroom entry door (WC-2 access) | Restroom north partition, X 2.90–3.80, Z 5.00 | 0.90 × 2.10 m | Swings into restroom vestibule (south) | Public circulation ↔ Restroom vestibule | Separate entry to second compartment route. |
| D-INT-12 | WC-1 compartment door | Internal restroom partition, X 1.20–2.10, Z 3.90 | 0.90 × 2.10 m | Outward swing into vestibule (north) / or sliding (TBD) | Vestibule ↔ WC-1 | Outward/sliding preferred for accessible maneuvering; verify in detail. |
| D-INT-13 | WC-2 compartment door | Internal restroom partition, X 2.90–3.80, Z 3.90 | 0.90 × 2.10 m | Outward swing into vestibule (north) / or sliding (TBD) | Vestibule ↔ WC-2 | Same note as D-INT-12. |
| D-EXT-02 | Rear service/emergency exit | East wall, X 25.00, Z 15.00–16.00 | 1.00 × 2.10 m | Outward swing (east, egress direction) | BOH Corridor → Exterior | **Retained as proposed design element**. Panic hardware/signage NOT TESTED. |
| D-EXT-03 | Kitchen delivery door | North wall, X 1.00–2.00, Z 18.00 | 1.00 × 2.10 m | Outward swing (north) or double-action (TBD) | Kitchen → Exterior | **Approved optional**. Delivery landing/threshold NOT TESTED. |

### 6.2 Windows

| ID | Location | Position (nominal) | Size (W×H) | Notes |
|---|---|---|---:|---|
| W-01 | South wall, Window Dining | X 15.80–17.60, Z 0.00 | 1.80 × 1.90 m | Sill 0.90m, head 2.80m |
| W-02 | South wall, Window Dining | X 18.40–20.20, Z 0.00 | 1.80 × 1.90 m |  |
| W-03 | South wall, Window Dining | X 21.00–22.80, Z 0.00 | 1.80 × 1.90 m |  |
| W-04 | South wall, Window Dining | X 23.20–24.60, Z 0.00 | 1.40 × 1.90 m | Smaller near east corner for structure |
| W-05 | East wall, Window Dining | X 25.00, Z 1.00–3.00 | 2.00 × 1.90 m | East daylight/view |
| W-06 | East wall, Private Dining | X 25.00, Z 6.50–8.50 | 2.00 × 1.90 m | Private dining daylight; can use frosted lower panel |
| W-07 | East wall, Private Dining | X 25.00, Z 9.50–11.50 | 2.00 × 1.90 m | Private dining daylight |
| W-08 | South wall, Reception (optional branding glazing) | X 9.20–10.80, Z 0.00 | 1.60 × 1.90 m | Optional; can be solid branding wall if preferred |

All windows are design placeholders; glazing type, thermal, safety, and egress requirements NOT TESTED.

## 7. Circulation Verification

### 7.1 Guest Circulation (independent)
**Primary route (continuous):**
1. Exterior south approach → **D-ENT-01** (2.00m) → Reception (G).
2. Reception (G) → **D-INT-01** (3.00m opening) → Main Dining (A).
3. Reception/Waiting (G/H) → **D-INT-03** (2.40m) → Main Dining (A).
4. Waiting (H) → **D-INT-02** (2.80m) → Window Dining (F).
5. Main Dining (A) → **D-INT-04** (3.00m screened opening) → Private Dining (E).

**Clear-width checks (nominal, after wall assumptions):**
| Route segment | Nominal width | Clear width after walls/opening | Check |
|---|---:|---:|---|
| Main entrance D-ENT-01 | 2.00 m | ~1.90 m clear (frame allowance TBD) | PASS (planning) |
| Reception internal circulation zone | 5.88 m clear room width | >= 1.80 m kept clear around counter | PASS (planning) |
| Reception → Main Dining (D-INT-01) | 3.00 m | 3.00 m opening | PASS |
| Waiting → Main Dining (D-INT-03) | 2.40 m | 2.40 m | PASS |
| Waiting → Window Dining (D-INT-02) | 2.80 m | 2.80 m | PASS |
| Main Dining central aisle | planned 1.60 m | 1.60 m (between table rows) | PASS (planning target) |
| Main Dining east aisle to Private | planned 1.80 m | >= 1.50 m clear | PASS (planning target) |
| Private Dining entry (D-INT-04) | 3.00 m | 3.00 m (screen panels must maintain clear path) | PARTIAL (screen detail TBD) |

**Door swing conflict check (guest):**
- D-ENT-01 swings inward into Reception: swing arc occupies ~2.0m depth but Reception is 4.74m deep clear; main circulation can pass beside swing. PASS (planning).
- D-INT-10/11 swing into restroom vestibule: does not swing into guest dining/reception corridor. PASS.
- No guest door swings into main dining aisle. PASS.

### 7.2 Staff / Service Circulation (independent)
**Route (continuous):**
1. Kitchen (B) → **D-INT-05** (1.00m) → Main Dining (A) for food service.
2. Kitchen (B) → **D-INT-06** pass (2.00m) → Main Dining (A) for plating/pass.
3. Kitchen (B) → **D-INT-07** (0.90m) → Service/Utility (C).
4. Service (C) → **D-INT-08** (0.90m) → Storage/Office (D).
5. Storage (D) → **D-INT-09** (0.90m) → BOH Corridor (J).
6. BOH Corridor (J) → **D-EXT-02** (1.00m) → Exterior (rear service/emergency exit).
7. Kitchen (B) → **D-EXT-03** (1.00m) → Exterior north (delivery).

**Checks:**
- Staff route does not cross guest waiting/reception queue. PASS.
- Kitchen has direct service access to dining and to back-of-house chain. PASS.
- BOH Corridor connects Storage/Office to rear exit; also provides buffer behind Private Dining. PASS.
- D-INT-05 swings into Kitchen, not into dining service lane. PASS.
- D-INT-07/08/09 swing into east-side rooms/corridor, leaving BOH path workable; door swing management required in detailed design. PARTIAL.

### 7.3 Reception / Waiting / Main Dining / Window Dining Relationship
- Reception is directly at main entry (south, center-west) — first point of contact. PASS.
- Waiting is adjacent east of Reception, visible from entrance, with direct access to Window Dining and Main Dining. PASS.
- Main Dining is directly north of Reception/Waiting with two openings (D-INT-01, D-INT-03) for distribution. PASS.
- Window Dining is south-east corner, connected to Waiting by D-INT-02 and visually open; natural daylight from south/east windows. PASS.
- No guest is forced through Kitchen/BOH to reach any dining zone. PASS.

### 7.4 Table Chair-Access Validation (planning-level)
All 12 tables preserved. Indicative placement only (no detailed furniture geometry).

| Table | Zone | Seats | Nominal table size (planning) | Indicative position (center X,Z) | Chair/pullback clearance check |
|---|---|---:|---:|---:|---|
| T01 | Main Dining | 2 | 0.80 × 0.80 m | (2.00, 7.20) | >=0.90m to west wall zone after clearance; >=1.20m to T03; aisle south/north >=1.20m. PASS (planning) |
| T02 | Main Dining | 2 | 0.80 × 0.80 m | (2.00, 10.80) | >=0.90m to west wall; >=1.20m to T06; clear of service pass area. PASS (planning) |
| T03 | Main Dining | 4 | 1.20 × 0.80 m | (4.60, 7.20) | 1.40m to T01; 1.20m to T04; aisle clearances >=0.90m. PASS (planning) |
| T04 | Main Dining | 4 | 1.20 × 0.80 m | (7.20, 7.20) | 1.40m to T03; 1.20m to T05; clear of D-INT-01 approach. PASS (planning) |
| T05 | Main Dining | 4 | 1.20 × 0.80 m | (9.80, 7.20) | 1.40m to T04; east side open toward aisle. PASS (planning) |
| T06 | Main Dining | 4 | 1.20 × 0.80 m | (4.60, 10.80) | 1.40m to T02; 1.20m to T07; >=1.20m from kitchen partition north. PASS (planning) |
| T07 | Main Dining | 4 | 1.20 × 0.80 m | (7.20, 10.80) | 1.40m to T06/T08; clear of D-INT-05 service door swing zone (door swings into kitchen). PASS (planning) |
| T08 | Main Dining | 4 | 1.20 × 0.80 m | (9.80, 10.80) | 1.40m to T07; >=1.50m east aisle to private dining. PASS (planning) |
| T09 | Window Dining | 4 | 1.20 × 0.80 m | (17.80, 2.60) | >=0.90m from south window wall (bench/chair zone); >=1.60m north circulation; >=1.40m to T10. PASS (planning) |
| T10 | Window Dining | 4 | 1.20 × 0.80 m | (21.40, 2.60) | >=1.40m to T09; >=1.20m to east wall/window zone; north circulation clear. PASS (planning) |
| T11 | Private Dining | 6 | 1.80 × 0.90 m | (20.60, 7.60) | >=1.00m chair pullback all sides; >=1.60m west circulation to D-INT-04; >=1.20m to T12. PASS (planning) |
| T12 | Private Dining | 6 | 1.80 × 0.90 m | (20.60, 10.80) | >=1.00m chair pullback; >=1.20m from north partition; >=1.20m to T11. PASS (planning) |

**Assumptions:** 0.75m chair depth + 0.15m pullback minimum = 0.90m clear from table edge; 1.20m preferred where circulation passes behind seated diner. Final verification required in Stage 2 with actual chair models.

## 8. Restroom Internal Arrangement (Planning Layout)

**Zone:** I, X 0–5, Z 0–5 (nominal 5.0 × 5.0 m; clear ~4.74 × 4.74 m).

### 8.1 Layout
- **North vestibule / access zone (Z 3.90–4.74, full width):** entry from public circulation via D-INT-10 and D-INT-11. Provides privacy offset (no direct sightline from dining into compartments).
- **Central washbasin area (Z 2.40–3.90, X 1.10–3.90):** two wall-mounted basins on south wall of vestibule / north face of partition, mirror above, 0.90m circulation in front.
- **WC-1 (West compartment, accessible-candidate):** X 0.20–2.45, Z 0.20–3.90 (approx 2.25 × 3.70 m clear internal = 8.33 m²). Includes WC, grab-bar blocking zones (indicative), side transfer space, and basin. Door D-INT-12.
- **WC-2 (East compartment):** X 2.55–4.74, Z 0.20–3.90 (approx 2.19 × 3.70 m clear internal = 8.10 m²). Includes WC and basin. Door D-INT-13.
- **Partition walls:** 0.10 m internal restroom partitions (non-structural planning assumption).

### 8.2 Fixtures (indicative)
| Fixture | WC-1 | WC-2 | Notes |
|---|---|---|---|
| Wall-hung WC | Yes | Yes | Centerline shown in plan |
| Washbasin | Yes (accessible-height candidate) | Yes | Wall-mounted |
| Mirror | Yes | Yes | Above basin |
| Grab bars | Indicative positions | Optional | **NOT TESTED** against local code |
| Door | D-INT-12, 0.90m | D-INT-13, 0.90m | Outward/sliding recommended |

### 8.3 Accessibility / Turning Clearance Check (planning only)
- WC-1 includes a **1500 mm diameter turning circle** (shown in plan) as a common design target reference.
- Door clear width target 0.90 m nominal; actual clear opening depends on hardware/frame (NOT VERIFIED).
- WC-1 transfer/approach zones shown indicatively; **not verified** against ADA, EN 17210, local building code, or any specific jurisdiction.
- WC-2 is a standard compartment; not claimed accessible.
- Thresholds, drain slopes, fixture heights, grab bar positions, signage, and emergency alarm are **NOT TESTED**.

**Conclusion:** Restroom arrangement is a feasible planning layout for the 5×5 m zone. **Accessibility compliance is NOT CLAIMED.** Professional/local-code review required before construction or permit use.

## 9. Emergency and Service Access

| Element | Design status | Check | Compliance claim |
|---|---|---|---|
| D-EXT-02 East rear exit (Zone J) | Retained as proposed design element | Approach path from Kitchen/Storage/BOH is continuous (>=0.90m doors, 3.88m+ corridor width). Exit discharges to exterior east side. | **NOT fire/building-code compliant by claim**. Egress distance, occupant load, exit width, panic hardware, signage, emergency lighting, and discharge path require professional review. |
| D-EXT-03 North kitchen delivery door | Retained as proposed optional design element | Direct kitchen access to north exterior; 1.00m door; keep delivery path clear of cook line. | **NOT code-verified**. Threshold, landing, and delivery access requirements require review. |
| D-ENT-01 Main south entrance | Primary entry/exit | 2.00m wide, direct to reception/exterior. | **NOT code-verified**. |
| Guest egress path | Main Dining/Private/Window can reach D-ENT-01 via public circulation | Continuous route exists in plan. Travel distances not formally calculated against code limits. | **NOT TESTED**. |
| BOH egress path | Kitchen/Service/Storage can reach D-EXT-02 via BOH chain | Continuous route exists. | **NOT TESTED**. |
| Fire separation / rated doors / alarms / extinguishers / sprinklers | Not designed in Stage 1 | N/A | **NOT TESTED — professional review required**. |

**Unverified regulatory requirements (professional review needed):**
- Local building code occupancy classification and occupant load calculation.
- Required number/width/separation of exits for calculated occupant load.
- Maximum travel distance to exit and common path of travel.
- Fire-rated construction, doors, and compartmentation (kitchen especially).
- Accessible means of egress and refuge requirements.
- Emergency lighting, exit signage, fire alarm, suppression/sprinklers.
- Kitchen ventilation/hood/suppression requirements.
- Accessibility code requirements (local equivalent of ADA/EN 17210/etc.) for entrance, counters, restrooms, seating, and routes.
- Plumbing/drainage/ventilation requirements for restrooms and kitchen.
- Delivery/loading area requirements.

## 10. Architectural Geometry Validation

| Check | Result | Evidence / note |
|---|---|---|
| External footprint preserved | PASS | 25.0 × 18.0 m (X0–25, Z0–18). |
| All 9 specified zones present | PASS | A–I all present with specified nominal dimensions. |
| Zone J approved and integrated | PASS | X17–25, Z13–18, 8×5m, 40m², labeled BOH Corridor/Staff Support. |
| Wall thickness assumptions documented | PASS | Exterior 0.20m, interior 0.12m, see Section 3. |
| Opening positions documented | PASS | Doors/windows listed with nominal positions and sizes (Section 6). |
| No overlapping wall segments in zoning plan | PASS (planning) | Partitions centered on boundaries; openings placed within wall runs. Final BIM/Blender boolean checks required. |
| All rooms have practical access | PASS (planning) | Every room has >=1 door/opening per Section 6/7. |
| BOH corridor connects intended staff-support areas | PASS | D-INT-09 connects Storage/Office to J; J connects to D-EXT-02; chain reaches Kitchen via C/D. |
| Kitchen has service access | PASS | D-INT-05 + D-INT-06 to dining; D-INT-07 to service chain. |
| Restrooms have public access | PASS | D-INT-10/11 from front circulation/vestibule. |
| Private dining screen does not block egress | PARTIAL | 3.0m opening retained; screen must maintain operable/clear egress path (Stage 3 detail). |
| Door swings do not obstruct circulation | PARTIAL | Planning swings assigned; detailed swing/clearance check required in Blender blockout. |
| Table chair access practical | PASS (planning) | All 12 tables placed with >=0.90m pullback and aisle targets; see Section 7.4. |
| 12 tables / capacities preserved | PASS | T01-T02 2p, T03-T08 4p, T09-T10 4p, T11-T12 6p = 48 seats. |

## 11. Validation Matrix (PASS / FAIL / PARTIAL / NOT TESTED)

| # | Item | Status | Notes |
|---:|---|---|---|
| V-01 | External footprint exactly 25×18m | **PASS** | Fixed in all docs/calcs. |
| V-02 | All 9 specified zones present with correct nominal dimensions | **PASS** | A–I match spec. |
| V-03 | Zone J approved and documented (8×5m) | **PASS** | Approved by user; integrated. |
| V-04 | Total area = 450 m² | **PASS** | Arithmetic verified. |
| V-05 | Wall thickness assumptions documented | **PASS** | 0.20m ext / 0.12m int. |
| V-06 | Clear internal dimensions calculated after wall thickness | **PASS** | Section 5; planning-level. |
| V-07 | Door/opening positions documented | **PASS** | Section 6.1. |
| V-08 | Window positions documented | **PASS** | Section 6.2. |
| V-09 | Main entrance south-facing and accessible (planning) | **PASS** | D-ENT-01, 2.0m, Z=0. |
| V-10 | Continuous guest circulation from entrance to all dining zones | **PASS** | Section 7.1. |
| V-11 | Guest/staff circulation separated | **PASS** | Independent routes; no forced BOH crossing. |
| V-12 | Reception/waiting/main/window relationship validated | **PASS** | Section 7.3. |
| V-13 | Kitchen service access to dining | **PASS** | D-INT-05 door + D-INT-06 pass. |
| V-14 | BOH corridor connects intended staff-support areas | **PASS** | Kitchen→Service→Storage→BOH→exit. |
| V-15 | Restrooms connected to public circulation | **PASS** | D-INT-10/11 via vestibule. |
| V-16 | Restroom internal arrangement shown (fixtures/partitions/doors) | **PASS** | Section 8 + plan drawing. |
| V-17 | Restroom accessible turning circle shown (1500mm target) | **PARTIAL** | Shown as design target only; not verified against local code. |
| V-18 | Restroom accessibility compliance | **NOT TESTED** | Requires professional/local-code review (ADA/EN/local). |
| V-19 | Door swing conflicts checked (planning) | **PARTIAL** | Swings assigned; Blender/detail verification required. |
| V-20 | All dining tables have practical chair access (planning) | **PASS** | Section 7.4; indicative placement only. |
| V-21 | 12 tables preserved with correct capacities | **PASS** | 48 seats total. |
| V-22 | East exit and north delivery door retained | **PASS** | D-EXT-02, D-EXT-03 retained. |
| V-23 | East/north exits accessible and unobstructed (planning) | **PARTIAL** | Routes exist; thresholds/landing/discharge not detailed. |
| V-24 | Fire/building-code compliance | **NOT TESTED** | No compliance claim. Professional review required. |
| V-25 | Emergency egress distances/occupant load/signage/lighting | **NOT TESTED** | Requires code consultant. |
| V-26 | Structural/MEP/plumbing/ventilation compliance | **NOT TESTED** | Outside Stage 1 scope. |
| V-27 | Overlapping wall segments resolved in final 3D geometry | **NOT TESTED** | Planning has no overlaps; Blender boolean/mesh check pending Stage 2. |
| V-28 | D-INT-04 screen maintains egress/clear path | **PARTIAL** | Opening preserved; screen detail TBD in Stage 3. |
| V-29 | Blender blockout/model created | **NOT TESTED** | Stage 2 (awaiting approval). |
| V-30 | GLB export / web integration | **NOT TESTED** | Stage 4/5 (awaiting approval). |

## 12. Stage 1.1 Review Outcome
**Ready for review:** Yes.  
**Ready for Stage 2 start:** No — awaiting explicit user approval.

**Requested approval items:**
1. Confirm revised door/window positions (especially D-INT-01 reduced to 3.0m, D-INT-10/11 restroom entries, D-EXT-02/03 retained).
2. Confirm restroom layout (2 compartments + vestibule/washbasin, WC-1 as accessible-candidate).
3. Confirm indicative table placement/clearance assumptions.
4. Confirm Zone J use as BOH Corridor / Staff Support (already approved, included).
5. Explicitly approve proceeding to **Stage 2** (Blender structural blockout + furniture/table placement planning/execution as scoped).
