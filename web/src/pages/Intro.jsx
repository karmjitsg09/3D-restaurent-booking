export default function Intro({ go }) {
  return (
    <div className="page">
      <h1>Customer Journey</h1>
      <ol>
        <li>Landing — choose your experience.</li>
        <li>Introduction — the blockout, zones and table plan are described here.</li>
        <li>3D Restaurant — pick date, time slot and number of guests, then select a table in the scene.</li>
        <li>Booking details — review the selection and confirm.</li>
        <li>Confirmation — the reservation is created.</li>
        <li>History — view and cancel your bookings.</li>
      </ol>
      <p>Sign in to continue: admin@restaurant.local / admin123, customer@restaurant.local / customer123.</p>
      <button onClick={() => go('book')}>Enter 3D Restaurant</button>
    </div>
  );
}
