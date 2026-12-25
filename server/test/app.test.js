import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import app from '../app.js';

let server;
let base;

before(async () => {
  server = app.listen(0);
  await new Promise(r => server.on('listening', r));
  base = `http://127.0.0.1:${server.address().port}`;
});
after(() => server.close());

async function api(method, path, { token, body } = {}) {
  const res = await fetch(base + path, {
    method,
    headers: {
      'Content-Type': 'application/json',
      ...(token ? { Authorization: 'Bearer ' + token } : {})
    },
    body: body ? JSON.stringify(body) : undefined
  });
  return { status: res.status, json: await res.json().catch(() => null) };
}

async function login(email, password) {
  const r = await api('POST', '/api/auth/login', { body: { email, password } });
  if (r.status !== 200) throw new Error('login failed: ' + JSON.stringify(r.json));
  return r.json.token;
}

test('seeded admin and customer accounts', async () => {
  const r = await api('POST', '/api/auth/login', { body: { email: 'admin@restaurant.local', password: 'admin123' } });
  assert.equal(r.status, 200);
  const r2 = await api('POST', '/api/auth/login', { body: { email: 'customer@restaurant.local', password: 'customer123' } });
  assert.equal(r2.status, 200);
});

test('tables seeded (12)', async () => {
  const r = await api('GET', '/api/tables');
  assert.equal(r.status, 200);
  assert.equal(r.json.tables.length, 12);
});

test('booking validation and double-booking prevention', async () => {
  const token = await login('customer@restaurant.local', 'customer123');
  const date = '2030-01-01';
  const slot = '11:00-12:00';
  let r = await api('GET', '/api/tables');
  const t01 = r.json.tables.find(t => t.name === 'T01');
  const t02 = r.json.tables.find(t => t.name === 'T02');
  r = await api('POST', '/api/bookings', { token, body: { date: '2026/12/30', timeSlot: slot, tableId: t01.id, guests: 2 } });
  assert.equal(r.status, 400);
  r = await api('POST', '/api/bookings', { token, body: { date, timeSlot: 'bad', tableId: t01.id, guests: 2 } });
  assert.equal(r.status, 400);
  r = await api('POST', '/api/bookings', { token, body: { date, timeSlot: slot, tableId: t01.id, guests: 5 } });
  assert.equal(r.status, 400);
  r = await api('POST', '/api/bookings', { token, body: { date, timeSlot: slot, tableId: 9999, guests: 2 } });
  assert.equal(r.status, 400);
  r = await api('POST', '/api/bookings', { token, body: { date, timeSlot: slot, tableId: t01.id, guests: 2 } });
  assert.equal(r.status, 201);
  r = await api('POST', '/api/bookings', { token, body: { date, timeSlot: slot, tableId: t01.id, guests: 2 } });
  assert.equal(r.status, 400);
  r = await api('POST', '/api/bookings', { token, body: { date, timeSlot: slot, tableId: t02.id, guests: 2 } });
  assert.equal(r.status, 201);
});

test('availability endpoint', async () => {
  const date = '2030-01-01';
  const slot = '11:00-12:00';
  const r = await api('GET', `/api/availability?date=${date}&timeSlot=${encodeURIComponent(slot)}`);
  assert.equal(r.status, 200);
  assert.equal(r.json.available.length, 10);
});

test('cancel rules', async () => {
  const token = await login('customer@restaurant.local', 'customer123');
  let r = await api('GET', '/api/bookings/mine', { token });
  assert.equal(r.status, 200);
  assert.equal(r.json.reservations.length, 2);
  const id = r.json.reservations[0].id;
  const reg = await api('POST', '/api/auth/register', { body: { email: 'other@restaurant.local', password: 'password123' } });
  const otherToken = reg.json.token;
  let r2 = await api('DELETE', `/api/bookings/${id}`, { token: otherToken });
  assert.equal(r2.status, 403);
  r = await api('DELETE', `/api/bookings/${id}`, { token });
  assert.equal(r.status, 200);
  r = await api('DELETE', `/api/bookings/${id}`, { token });
  assert.equal(r.status, 400);
});

test('admin authorization', async () => {
  const cust = await login('customer@restaurant.local', 'customer123');
  let r = await api('GET', '/api/admin/stats', { token: cust });
  assert.equal(r.status, 403);
  const adm = await login('admin@restaurant.local', 'admin123');
  r = await api('GET', '/api/admin/stats', { token: adm });
  assert.equal(r.status, 200);
  r = await api('GET', '/api/admin/stats');
  assert.equal(r.status, 401);
});
