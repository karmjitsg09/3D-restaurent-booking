# Industrial Urban Restaurant — Complete Booking Application

## Stack

- **Backend**: Node.js (built-in `node:sqlite` for the database, Express for HTTP). No external DB driver needed.
- **Frontend**: Vite + React 19 + React Three Fiber + drei (3D model loaded from a GLB export of the Blender scene).
- **Model source**: `blender/restaurant_stage2_blockout.blend` (original preserved in `blender/backups/`).

## Local setup

Backend (port 3001):

```bash
cd server
npm install
npm start        # or: node index.js
```

Frontend (Vite dev server, default port 5173):

```bash
cd web
npm install
npm run dev
```

Open the Vite URL, then:

- Login: `admin@restaurant.local` / `admin123` (admin)
- Customer: `customer@restaurant.local` / `customer123`

The 3D model is served from `web/public/models/restaurant.glb` (exported from the Blender scene).

## Tests

Backend tests (node:test) must be run against a fresh database (delete `server/restaurant.db` first):

```bash
cd server
rm -f restaurant.db
npm test
```
