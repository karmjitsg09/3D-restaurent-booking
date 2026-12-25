export default function Landing({ go }) {
  return (
    <div className="page">
      <h1>Industrial Urban Restaurant</h1>
      <p>25 m × 18 m blockout with 12 tables, 48 chairs, kitchen, restroom, reception and D-INT-04 screen.</p>
      <button onClick={() => go('intro')}>Enter</button>
    </div>
  );
}
