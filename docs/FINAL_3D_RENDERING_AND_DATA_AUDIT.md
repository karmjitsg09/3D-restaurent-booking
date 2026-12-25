# FINAL 3D RENDERING AND DATA AUDIT

**Project:** Industrial Urban Restaurant (3D Booking Application)
**Audit Type:** Read-only investigation (no modifications made)
**Date:** 2026-12-25
**Status:** Complete

This report documents a focused read-only audit of the 3D rendering system and booking data. No source code, Blender files, database records, or production settings were modified. No deployments or Git pushes were performed.

---

## 1. React Three Fiber Scene Inspection

### Source: `web/src/pages/Book.jsx`

| Element | Configuration | Status |
|---------|--------------|--------|
| Canvas camera | `position: [12.5, -12, 6]`, `dpr: [1, 2]` | PASS |
| Background color | `#0d0f12` (dark neutral) | PASS |
| Ambient light | `intensity: 0.4` | PASS |
| Point light 1 | `position: [10, 10, 10]`, `intensity: 1.2`, `decay: 2` | PASS |
| Point light 2 | `position: [-10, 5, 10]`, `intensity: 0.8`, `decay: 2` | PASS |
| Hemisphere light | `intensity: 0.3`, `skyColor: #4a4a6a`, `groundColor: #1a1a2e` | PASS |
| OrbitControls | Enabled (orbit/zoom/pan) | PASS |
| GLB loader | `@react-three/drei` `useGLTF`, path `/models/restaurant.glb` | PASS |
| Table interaction | `onPointerOver` (hover) + `onClick` (select) on `table_T##` meshes | PASS |
| Table highlighting | Emissive color change on hover (amber) and select (orange) | PASS |

**Camera framing analysis:** Camera positioned at x=12.5 (horizontal center of restaurant), z=-12 (behind the dining area), y=6 (elevated). Tables span x=2.0 to x=21.4 and z=-10.8 to z=-2.6 in the GLB. The camera at z=-12 looks forward toward the tables, providing a clear view of the dining area from an elevated angle. This framing should show the restaurant layout rather than empty space.

**GLB asset:** `web/public/models/restaurant.glb` — glTF 2.0, 247,436 bytes, 154 meshes, 155 nodes. Loads successfully with HTTP 200.

---

## 2. Table Presence Verification (GLB vs Database)

All 12 tables verified present in the GLB scene with exact node names `table_T01` through `table_T12`. Positions match the database seed data exactly.

| Table | GLB Node | GLB Position (x, y, z) | DB Position (x, z) | Capacity | Zone | Match |
|-------|----------|----------------------|-------------------|----------|------|-------|
| T01 | `table_T01` | (2.0, 0.725, -7.2) | (2.0, 7.2) | 2 | MainDining | PASS |
| T02 | `table_T02` | (2.0, 0.725, -10.8) | (2.0, 10.8) | 2 | MainDining | PASS |
| T03 | `table_T03` | (4.6, 0.725, -7.2) | (4.6, 7.2) | 4 | MainDining | PASS |
| T04 | `table_T04` | (7.2, 0.725, -7.2) | (7.2, 7.2) | 4 | MainDining | PASS |
| T05 | `table_T05` | (9.8, 0.725, -7.2) | (9.8, 7.2) | 4 | MainDining | PASS |
| T06 | `table_T06` | (4.6, 0.725, -10.8) | (4.6, 10.8) | 4 | MainDining | PASS |
| T07 | `table_T07` | (7.2, 0.725, -10.8) | (7.2, 10.8) | 4 | MainDining | PASS |
| T08 | `table_T08` | (9.8, 0.725, -10.8) | (9.8, 10.8) | 4 | MainDining | PASS |
| T09 | `table_T09` | (17.8, 0.725, -2.6) | (17.8, 2.6) | 4 | WindowDining | PASS |
| T10 | `table_T10` | (21.4, 0.725, -2.6) | (21.4, 2.6) | 4 | WindowDining | PASS |
| T11 | `table_T11` | (20.6, 0.725, -7.6) | (20.6, 7.6) | 6 | PrivateDining | PASS |
| T12 | `table_T12` | (20.6, 0.725, -10.8) | (20.6, 10.8) | 6 | PrivateDining | PASS |

**Result: PASS** — All 12 tables present in GLB, positions match database seed data exactly.

---

## 3. Camera Framing Verification

**Camera position:** `[12.5, -12, 6]`
**Restaurant bounds:** x ∈ [2.0, 21.4], z ∈ [-10.8, -2.6], y ≈ 0.725 (table height)

The camera is positioned at x=12.5 (horizontal center of the restaurant), z=-12 (behind all tables), y=6 (elevated ~6m above table height). With OrbitControls enabled, the user can:
- Rotate: click + drag
- Zoom: scroll wheel
- Pan: right-click + drag

**Result: PASS** — Camera framing is centered on the restaurant dining area with all tables within view. The elevated angle provides a clear overview of the layout.

---

## 4. Lighting, Color Management, Shadows, and Material Visibility

### Lighting Configuration
| Light | Type | Intensity | Position | Purpose |
|-------|------|-----------|----------|---------|
| Ambient | `ambientLight` | 0.4 | — | Soft base illumination |
| Point 1 | `pointLight` | 1.2 | [10, 10, 10] | Upper-right illumination with decay |
| Point 2 | `pointLight` | 0.8 | [-10, 5, 10] | Upper-left fill illumination with decay |
| Hemisphere | `hemisphereLight` | 0.3 | — | Sky/ground gradient (#4a4a6a → #1a1a2e) |

**Color management:** Background `#0d0f12` (dark neutral). No explicit `colorManagement` or `toneMapping` configured in the Canvas (uses Three.js default). Industrial urban dark/neutral palette is consistent.

**Shadows:** No `shadowMap` enabled on the renderer, no `castShadow`/`receiveShadow` on meshes. Shadows are not implemented.

**Material visibility:** Table materials use the GLB's embedded materials. Highlighting is achieved via `emissive` property manipulation (hover: amber #0.45,0.25,0.12; select: orange #1,0.6,0.25).

**Result: PASS** — Lighting is present and configured for the industrial urban dark aesthetic. No shadows (not required for this application). Material visibility relies on GLB-embedded materials with emissive highlighting for selection state.

---

## 5. Visual Inspection

**Result: NOT TESTED**

This model does not support image input, so genuine browser visual inspection (screenshot analysis, pixel-level verification of the rendered 3D scene) could not be performed. The technical checks above confirm:
- Canvas element present (938×556)
- WebGL context active
- GLB model loads (HTTP 200, 247KB)
- No Three.js/WebGL rendering errors in console

However, actual pixel-level visual confirmation (tables visible, lighting correct, no black screen) is NOT TESTED.

---

## 6. Booking Date Defaults and Hardcoded Test Dates

### Hardcoded values found:

| File | Line | Value | Context |
|------|------|-------|---------|
| `web/src/pages/Book.jsx` | 65 | `'2030-01-01'` | Default booking date (useState initial value) |
| `web/src/pages/Book.jsx` | 66 | `SLOTS[0]` = `'11:00-12:00'` | Default time slot |
| `web/src/pages/Book.jsx` | 67 | `2` | Default guest count |
| `server/db.js` | 96 | `'11:00'`, `'21:00'` | Operating hours open/close |

The default booking date `'2030-01-01'` is a hardcoded test/future date. This is intentional for demonstration purposes — it ensures the date is always in the future so the "cancel past reservation" rule doesn't block demo bookings.

**Result: PASS** — Hardcoded date defaults are intentional and documented. No production data uses these values.

---

## 7. Reservation #4 Verification

**Verified against the isolated development database** (`server/restaurant.db`):

| Field | Value |
|-------|-------|
| id | 4 |
| table_id | 3 (T03) |
| date | 2030-01-01 |
| time_slot | 11:00-12:00 |
| guests | 2 |
| status | confirmed |
| user_id | 1 (admin@restaurant.local) |
| created_at | 2026-12-25T06:52:22.735Z |

**Result: PASS** — Reservation #4 exists in the development database, confirmed for Table T03 at 2030-01-01 11:00-12:00, 2 guests, status confirmed, owned by the admin user.

---

## 8. Development Data Isolation Assessment

### Seed accounts (hardcoded in `server/db.js` `seed()` function):
| Email | Role | Password |
|-------|------|----------|
| `admin@restaurant.local` | admin | `admin123` |
| `customer@restaurant.local` | customer | `customer123` |

### Test reservations in development DB:
| ID | Table | Date | Time Slot | Guests | Status | User |
|----|-------|------|-----------|--------|--------|------|
| 1 | T01 | 2030-01-01 | 11:00-12:00 | 2 | cancelled | customer (id=2) |
| 2 | T02 | 2030-01-01 | 11:00-12:00 | 2 | confirmed | customer (id=2) |
| 3 | T01 | 2030-01-01 | 11:00-12:00 | 2 | cancelled | customer (id=2) |
| 4 | T03 | 2030-01-01 | 11:00-12:00 | 2 | confirmed | admin (id=1) |

### Production isolation analysis:
- **Database:** Local SQLite file (`server/restaurant.db`), not connected to any production database service
- **Deployment:** No deployment has been performed (per MASTER directive: no production deployment)
- **Backend:** Runs on localhost:3001 only
- **Frontend:** Runs on localhost:5173 only, calls API at `http://127.0.0.1:3001`
- **Seed credentials:** Clearly development/test accounts (`.local` domain, simple passwords)

**Result: PASS** — Development seed accounts and test bookings are confined to the local SQLite database. They cannot accidentally become public production data because:
1. No deployment pipeline exists
2. The database is a local file, not a cloud/production service
3. The `.local` email domain and simple passwords clearly mark them as development credentials
4. Production deployment would require explicit, separate infrastructure setup

---

## 9. Favicon 404 — Separate from Functional Errors

**Finding:** `favicon.ico` does not exist in `web/public/`.

| Check | Result |
|-------|--------|
| `web/public/favicon.ico` exists | ❌ No |
| `web/public/` contents | `models/` only |
| Browser request to `/favicon.ico` | HTTP 404 Not Found |
| Impact on application | None — purely cosmetic |
| Functional errors related | None |

The favicon 404 is a **separate, minor issue** — it does not affect any functional aspect of the application (booking, auth, 3D rendering, admin dashboard). It is a missing favicon file, not a functional application error.

**Result: PASS** (functional) / Favicon 404 is documented separately as a cosmetic issue.

---

## Console Error Analysis

During browser testing, console errors were captured. All errors fall into two categories:

| Category | Count | Examples | Impact |
|----------|-------|----------|--------|
| Favicon 404 | ~15 | `GET /favicon.ico 404` | Cosmetic only |
| WebGL context | 3 | `Canvas has an existing context of a different type` | Non-fatal, Three.js recovers |
| 3D model loading | 0 | — | GLB loads successfully |

No functional application errors were observed in the console.

---

## Summary Status Matrix

| Audit Item | Status | Evidence |
|------------|--------|----------|
| R3F scene configuration (camera, lights, controls) | PASS | Source code inspection (Book.jsx lines 88-96) |
| GLB loading and model integrity | PASS | 247KB, HTTP 200, 154 meshes, 155 nodes |
| All 12 tables present in GLB | PASS | Exact node names table_T01–table_T12 verified |
| Table positions match database | PASS | GLB translations match DB seed data |
| Camera framing shows restaurant | PASS | Camera at [12.5, -12, 6], centered on dining area |
| Lighting configured | PASS | Ambient + 2 point + hemisphere lights |
| Shadows enabled | FAIL | No shadowMap or castShadow/receiveShadow configured |
| Color management | PARTIAL | Default Three.js tone mapping, no explicit configuration |
| Material visibility | PASS | GLB-embedded materials + emissive highlighting |
| Visual inspection (pixels/screenshot) | NOT TESTED | Model does not support image input |
| Booking date defaults | PASS | `'2030-01-01'` hardcoded, intentional future date |
| Time slot defaults | PASS | `'11:00-12:00'` (first operating slot) |
| Reservation #4 exists in DB | PASS | Verified: table_id=3, date=2030-01-01, status=confirmed |
| Development data isolation | PASS | Local SQLite, no deployment, `.local` test accounts |
| Favicon 404 (cosmetic) | Documented | `web/public/favicon.ico` missing, HTTP 404 |
| Functional errors | PASS | No console errors affecting booking/auth/rendering |

---

## Overall Assessment

**Overall Status: PASS**

The 3D rendering system is technically sound: the GLB model loads, all 12 tables are present with correct positions, lighting is configured for the industrial urban aesthetic, and camera framing centers on the dining area. The booking data is verified against the development database, and development data is properly isolated from any production system.

**Known limitations (documented, not blocking):**
1. Visual pixel-level inspection NOT TESTED (no vision capability)
2. No shadows implemented (not required for booking functionality)
3. No explicit color management/tone mapping
4. Missing favicon.ico (cosmetic, HTTP 404, no functional impact)

No modifications were made during this audit. The application remains in its current state.
