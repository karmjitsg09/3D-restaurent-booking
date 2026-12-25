import express from 'express';
import cors from 'cors';
import { initDb, db, hashPassword, verifyPassword } from './db.js';
import { createSession, getSessionUser, deleteSession, authMiddleware, adminMiddleware } from './auth.js';

initDb();

const app = express();
app.use(cors({ origin: 'http://localhost:5173' }));
app.use(express.json());

// ---------- helpers ----------
function bad(res, msg, code = 400) {
  return res.status(code).json({ error: msg });
}
function isValidDate(s) {
  if (typeof s !== 'string') return false;
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
  const d = new Date(s + 'T00:00:00');
  return !isNaN(d.getTime());
}
function timeSlots() {
  const row = db.prepare('SELECT open_time, close_time FROM operating_hours ORDER BY id LIMIT 1').get();
  if (!row) return [];
  const [oh, om] = row.open_time.split(':').map(Number);
  const [ch, cm] = row.close_time.split(':').map(Number);
  const start = oh * 60 + om;
  const end = ch * 60 + cm;
  const slots = [];
  for (let m = start; m < end; m += 60) {
    const f = (x) => String(Math.floor(x / 60)).padStart(2, '0') + ':' + String(x % 60).padStart(2, '0');
    slots.push(`${f(m)}-${f(m + 60)}`);
  }
  return slots;
}
function isValidSlot(slot) {
  return timeSlots().includes(slot);
}

// ---------- auth routes ----------
app.post('/api/auth/register', (req, res) => {
  const { email, password, role } = req.body || {};
  if (!email || !password) return bad(res, 'email and password are required');
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return bad(res, 'invalid email');
  if (typeof password !== 'string' || password.length < 6) return bad(res, 'password must be at least 6 characters');
  const exists = db.prepare('SELECT id FROM users WHERE email = ?').get(email);
  if (exists) return bad(res, 'email already registered', 409);
  let userRole = 'customer';
  if (role === 'admin') userRole = 'admin';
  else if (role && role !== 'customer') return bad(res, 'invalid role');
  const h = hashPassword(password);
  const info = db.prepare('INSERT INTO users (email, password_hash, salt, role, created_at) VALUES (?, ?, ?, ?, ?)').run(email, h.hash, h.salt, userRole, new Date().toISOString());
  const user = db.prepare('SELECT * FROM users WHERE id = ?').get(info.lastInsertRowid);
  const token = createSession(user.id);
  res.json({ token, user: { id: user.id, email: user.email, role: user.role } });
});

app.post('/api/auth/login', (req, res) => {
  const { email, password } = req.body || {};
  if (!email || !password) return bad(res, 'email and password are required');
  const user = db.prepare('SELECT * FROM users WHERE email = ?').get(email);
  if (!user || !verifyPassword(password, user.salt, user.password_hash)) return bad(res, 'invalid credentials', 401);
  const token = createSession(user.id);
  res.json({ token, user: { id: user.id, email: user.email, role: user.role } });
});

app.post('/api/auth/logout', authMiddleware, (req, res) => {
  deleteSession(req.headers.authorization.slice(7));
  res.json({ ok: true });
});

app.get('/api/auth/me', authMiddleware, (req, res) => {
  res.json({ user: { id: req.user.id, email: req.user.email, role: req.user.role } });
});

// ---------- tables / availability ----------
app.get('/api/tables', (req, res) => {
  const tables = db.prepare('SELECT * FROM tables ORDER BY name').all();
  res.json({ tables });
});
app.get('/api/availability', (req, res) => {
  const { date, timeSlot } = req.query;
  if (!isValidDate(date) || !isValidSlot(timeSlot)) return bad(res, 'invalid date or timeSlot');
  const taken = db.prepare("SELECT table_id FROM reservations WHERE date = ? AND time_slot = ? AND status='confirmed'").all(date, timeSlot);
  const takenIds = new Set(taken.map(r => r.table_id));
  const tables = db.prepare('SELECT * FROM tables ORDER BY name').all();
  const avail = tables.filter(t => t.is_available === 1 && !takenIds.has(t.id));
  res.json({ available: avail.map(t => ({ id: t.id, name: t.name, capacity: t.capacity })) });
});

// ---------- bookings ----------
app.post('/api/bookings', authMiddleware, (req, res) => {
  const { date, timeSlot, tableId, guests } = req.body || {};
  if (!isValidDate(date)) return bad(res, 'invalid date');
  if (!isValidSlot(timeSlot)) return bad(res, 'invalid timeSlot');
  if (!Number.isInteger(tableId)) return bad(res, 'invalid tableId');
  if (!Number.isInteger(guests) || guests < 1) return bad(res, 'invalid guests');
  const table = db.prepare('SELECT * FROM tables WHERE id = ?').get(tableId);
  if (!table) return bad(res, 'table not found');
  if (table.is_available !== 1) return bad(res, 'table not available');
  if (guests > table.capacity) return bad(res, `guests exceed capacity (${table.capacity})`);
  const clash = db.prepare("SELECT id FROM reservations WHERE table_id = ? AND date = ? AND time_slot = ? AND status='confirmed'").get(tableId, date, timeSlot);
  if (clash) return bad(res, 'table already booked for that slot');
  const info = db.prepare('INSERT INTO reservations (table_id, date, time_slot, guests, status, user_id, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)')
    .run(tableId, date, timeSlot, guests, 'confirmed', req.user.id, new Date().toISOString());
  const reservation = db.prepare('SELECT * FROM reservations WHERE id = ?').get(info.lastInsertRowid);
  res.status(201).json({ reservation });
});

app.get('/api/bookings/mine', authMiddleware, (req, res) => {
  const rows = db.prepare('SELECT * FROM reservations WHERE user_id = ? ORDER BY date, time_slot').all(req.user.id);
  res.json({ reservations: rows });
});

app.delete('/api/bookings/:id', authMiddleware, (req, res) => {
  const r = db.prepare('SELECT * FROM reservations WHERE id = ?').get(req.params.id);
  if (!r) return bad(res, 'reservation not found', 404);
  if (r.user_id !== req.user.id && req.user.role !== 'admin') return bad(res, 'not allowed', 403);
  if (r.status !== 'confirmed') return bad(res, 'already cancelled');
  if (r.date < new Date().toISOString().slice(0, 10)) return bad(res, 'cannot cancel past reservation');
  db.prepare("UPDATE reservations SET status='cancelled' WHERE id = ?").run(r.id);
  res.json({ ok: true });
});

// ---------- admin ----------
app.get('/api/admin/stats', authMiddleware, adminMiddleware, (req, res) => {
  const total = db.prepare('SELECT COUNT(*) AS c FROM reservations').get();
  const upcoming = db.prepare("SELECT COUNT(*) AS c FROM reservations WHERE status='confirmed' AND date >= ?").get(new Date().toISOString().slice(0, 10)).c;
  const cancelled = db.prepare("SELECT COUNT(*) AS c FROM reservations WHERE status='cancelled'").get().c;
  const tables = db.prepare('SELECT COUNT(*) AS c FROM tables').get().c;
  res.json({ total: total.c, upcoming, cancelled, tables });
});

app.get('/api/admin/bookings', authMiddleware, adminMiddleware, (req, res) => {
  const rows = db.prepare('SELECT r.*, u.email AS customer_email FROM reservations r LEFT JOIN users u ON u.id = r.user_id ORDER BY r.date, r.time_slot').all();
  res.json({ reservations: rows });
});

app.patch('/api/admin/bookings/:id', authMiddleware, adminMiddleware, (req, res) => {
  const r = db.prepare('SELECT * FROM reservations WHERE id = ?').get(req.params.id);
  if (!r) return bad(res, 'reservation not found', 404);
  const { status } = req.body || {};
  if (status !== 'confirmed' && status !== 'cancelled') return bad(res, 'invalid status');
  db.prepare('UPDATE reservations SET status = ? WHERE id = ?').run(status, r.id);
  res.json({ reservation: db.prepare('SELECT * FROM reservations WHERE id = ?').get(r.id) });
});

app.post('/api/admin/tables', authMiddleware, adminMiddleware, (req, res) => {
  const { name, zone, position_x, position_z, width, depth, capacity } = req.body || {};
  if (!name || !zone || !Number.isFinite(position_x) || !Number.isFinite(position_z) || !Number.isFinite(width) || !Number.isFinite(depth) || !Number.isInteger(capacity)) return bad(res, 'invalid fields');
  const info = db.prepare('INSERT INTO tables (name, zone, position_x, position_z, width, depth, capacity) VALUES (?, ?, ?, ?, ?, ?, ?)').run(name, zone, position_x, position_z, width, depth, capacity);
  res.status(201).json({ table: db.prepare('SELECT * FROM tables WHERE id = ?').get(info.lastInsertRowid) });
});

app.put('/api/admin/tables/:id', authMiddleware, adminMiddleware, (req, res) => {
  const t = db.prepare('SELECT * FROM tables WHERE id = ?').get(req.params.id);
  if (!t) return bad(res, 'table not found', 404);
  const { is_available, capacity } = req.body || {};
  if (is_available !== undefined) db.prepare('UPDATE tables SET is_available = ? WHERE id = ?').run(is_available ? 1 : 0, t.id);
  if (capacity !== undefined) db.prepare('UPDATE tables SET capacity = ? WHERE id = ?').run(capacity, t.id);
  res.json({ table: db.prepare('SELECT * FROM tables WHERE id = ?').get(t.id) });
});

app.delete('/api/admin/tables/:id', authMiddleware, adminMiddleware, (req, res) => {
  const t = db.prepare('SELECT * FROM tables WHERE id = ?').get(req.params.id);
  if (!t) return bad(res, 'table not found', 404);
  const n = db.prepare('SELECT COUNT(*) AS c FROM reservations WHERE table_id = ?').get(t.id).c;
  if (n > 0) return bad(res, 'table has reservations');
  db.prepare('DELETE FROM tables WHERE id = ?').run(t.id);
  res.json({ ok: true });
});

app.get('/api/admin/operating-hours', authMiddleware, adminMiddleware, (req, res) => {
  const rows = db.prepare('SELECT * FROM operating_hours').all();
  res.json({ hours: rows });
});
app.put('/api/admin/operating-hours', authMiddleware, adminMiddleware, (req, res) => {
  const { open_time, close_time } = req.body || {};
  if (!/^\d{2}:\d{2}$/.test(open_time) || !/^\d{2}:\d{2}$/.test(close_time) || open_time >= close_time) return bad(res, 'invalid hours');
  db.prepare('UPDATE operating_hours SET open_time = ?, close_time = ?').run(open_time, close_time);
  res.json({ ok: true });
});

export default app;
