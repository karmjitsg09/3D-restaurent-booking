import { useEffect, useState } from 'react';
import { api, getToken } from '../api.js';

export default function MyBookings({ token }) {
  const [reservations, setReservations] = useState([]);
  useEffect(() => {
    api('/api/bookings/mine', { token: getToken() }).then((r) => setReservations(r.json?.reservations || []));
  }, []);
  return (
    <div className="page">
      <h2>My Bookings</h2>
      {reservations.length === 0 && <p>No bookings yet.</p>}
      <ul>
        {reservations.map((r) => (
          <li key={r.id}>
            {r.date} {r.time_slot} table #{r.table_id} guests {r.guests} status {r.status}{' '}
            {r.status === 'confirmed' && (
              <button
                onClick={async () => {
                  const res = await api(`/api/bookings/${r.id}`, { method: 'DELETE', token: getToken() });
                  if (res.status === 200) window.location.reload();
                }}
              >
                Cancel
              </button>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}
