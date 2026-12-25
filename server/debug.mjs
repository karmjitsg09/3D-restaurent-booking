import app from './app.js';

const server = app.listen(0, async () => {
  const port = server.address().port;
  const base = `http://127.0.0.1:${port}`;
  try {
    // login
    let r = await fetch(base + '/api/auth/login', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email: 'customer@restaurant.local', password: 'customer123' })
    });
    const login = await r.json();
    const token = login.token;
    // get tables
    r = await fetch(base + '/api/tables');
    const tables = await r.json();
    const t01 = tables.tables.find((t) => t.name === 'T01');
    // create booking
    r = await fetch(base + '/api/bookings', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + token },
      body: JSON.stringify({ date: '2031-05-05', timeSlot: '14:00-15:00', tableId: t01.id, guests: 2 })
    });
    console.log('booking status', r.status, await r.text());
    // duplicate
    r = await fetch(base + '/api/bookings', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + token },
      body: JSON.stringify({ date: '2031-05-05', timeSlot: '14:00-15:00', tableId: t01.id, guests: 2 })
    });
    console.log('duplicate status', r.status, await r.text());
    // admin stats with admin token
    r = await fetch(base + '/api/auth/login', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email: 'admin@restaurant.local', password: 'admin123' })
    });
    const adm = await r.json();
    r = await fetch(base + '/api/admin/stats', { headers: { Authorization: 'Bearer ' + adm.token } });
    console.log('admin stats', r.status, await r.text());
  } catch (e) {
    console.log('ERR', e.message);
  }
  server.close();
  process.exit(0);
});
