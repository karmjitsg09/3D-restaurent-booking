import { useEffect, useState } from 'react';
import { api, getToken } from '../api.js';

export default function Admin({ token }) {
  const [stats, setStats] = useState(null);
  const [bookings, setBookings] = useState([]);
  const [tables, setTables] = useState([]);
  useEffect(() => {
    api('/api/admin/stats', { token: getToken() }).then((r) => setStats(r.json));
    api('/api/admin/bookings', { token: getToken() }).then((r) => setBookings(r.json?.reservations || []));
    api('/api/tables').then((r) => setTables(r.json.tables));
  }, []);
  return (
    <div className="page">
      <h2>Admin Dashboard</h2>
      {stats && <p>Total: {stats.total}, Upcoming: {stats.upcoming}, Cancelled: {stats.cancelled}, Tables: {stats.tables}</p>}
      <h3>Reservations</h3>
      <table>
        <thead><tr><th>ID</th><th>Date</th><th>Slot</th><th>Table</th><th>Guests</th><th>Status</th></tr></thead>
        <tbody>
          {bookings.map((b) => (
            <tr key={b.id}><td>{b.id}</td><td>{b.date}</td><td>{b.time_slot}</td><td>{b.table_id}</td><td>{b.guests}</td><td>{b.status}</td></tr>
          ))}
        </tbody>
      </table>
      <h3>Tables</h3>
      <ul>
        {tables.map((t) => (
          <li key={t.id}>
            {t.name} (cap {t.capacity}) available={t.is_available === 1 ? 'yes' : 'no'}{' '}
            <button
              onClick={async () => {
                const r = await api(`/api/admin/tables/${t.id}`, { method: 'PUT', token: getToken(), body: { is_available: t.is_available === 1 ? 0 : 1 } });
                if (r.status === 200) window.location.reload();
              }}
            >
              Toggle availability
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}
