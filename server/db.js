import { DatabaseSync } from 'node:sqlite';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { scryptSync, randomBytes } from 'node:crypto';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
export const db = new DatabaseSync(path.join(__dirname, 'restaurant.db'));

export function hashPassword(password) {
  const salt = randomBytes(8).toString('hex');
  const hash = scryptSync(password, salt, 64).toString('hex');
  return { salt, hash };
}

export function verifyPassword(password, salt, hash) {
  const candidate = scryptSync(password, salt, 64).toString('hex');
  return candidate === hash;
}

const SCHEMA = `
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  email TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  salt TEXT NOT NULL,
  role TEXT NOT NULL DEFAULT 'customer',
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS sessions (
  token TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  created_at TEXT NOT NULL,
  expires_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS tables (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL UNIQUE,
  zone TEXT NOT NULL,
  position_x REAL NOT NULL,
  position_z REAL NOT NULL,
  width REAL NOT NULL,
  depth REAL NOT NULL,
  capacity INTEGER NOT NULL,
  is_available INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS reservations (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  table_id INTEGER NOT NULL REFERENCES tables(id),
  date TEXT NOT NULL,
  time_slot TEXT NOT NULL,
  guests INTEGER NOT NULL,
  status TEXT NOT NULL DEFAULT 'confirmed',
  user_id INTEGER REFERENCES users(id),
  created_at TEXT NOT NULL
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_reservation_slot
  ON reservations(table_id, date, time_slot) WHERE status='confirmed';
CREATE TABLE IF NOT EXISTS operating_hours (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  open_time TEXT NOT NULL,
  close_time TEXT NOT NULL
);
`;

function seed() {
  const insUser = db.prepare(
    'INSERT OR IGNORE INTO users (email, password_hash, salt, role, created_at) VALUES (?, ?, ?, ?, ?)'
  );
  const admin = hashPassword('admin123');
  insUser.run('admin@restaurant.local', admin.hash, admin.salt, 'admin', new Date().toISOString());
  const cust = hashPassword('customer123');
  insUser.run('customer@restaurant.local', cust.hash, cust.salt, 'customer', new Date().toISOString());

  const insTable = db.prepare(
    'INSERT OR IGNORE INTO tables (name, zone, position_x, position_z, width, depth, capacity) VALUES (?, ?, ?, ?, ?, ?, ?)'
  );
  const rows = [
    ['T01', 'MainDining', 2.0, 7.2, 0.8, 0.8, 2],
    ['T02', 'MainDining', 2.0, 10.8, 0.8, 0.8, 2],
    ['T03', 'MainDining', 4.6, 7.2, 1.2, 0.8, 4],
    ['T04', 'MainDining', 7.2, 7.2, 1.2, 0.8, 4],
    ['T05', 'MainDining', 9.8, 7.2, 1.2, 0.8, 4],
    ['T06', 'MainDining', 4.6, 10.8, 1.2, 0.8, 4],
    ['T07', 'MainDining', 7.2, 10.8, 1.2, 0.8, 4],
    ['T08', 'MainDining', 9.8, 10.8, 1.2, 0.8, 4],
    ['T09', 'WindowDining', 17.8, 2.6, 1.2, 0.8, 4],
    ['T10', 'WindowDining', 21.4, 2.6, 1.2, 0.8, 4],
    ['T11', 'PrivateDining', 20.6, 7.6, 1.8, 0.9, 6],
    ['T12', 'PrivateDining', 20.6, 10.8, 1.8, 0.9, 6]
  ];
  for (const r of rows) insTable.run(r[0], r[1], r[2], r[3], r[4], r[5], r[6]);

  const insHours = db.prepare(
    'INSERT OR IGNORE INTO operating_hours (open_time, close_time) VALUES (?, ?)'
  );
  insHours.run('11:00', '21:00');
}

export function initDb() {
  db.exec(SCHEMA);
  seed();
  return db;
}
