import { useEffect, useRef, useState } from 'react';
import { Canvas } from '@react-three/fiber';
import { OrbitControls, useGLTF } from '@react-three/drei';
import { api, getToken } from '../api.js';

const SLOTS = [];
for (let h = 11; h < 21; h++) SLOTS.push(`${String(h).padStart(2, '0')}:00-${String(h + 1).padStart(2, '0')}:00`);

const origEmissive = new WeakMap();

function setTableHighlight(mats, isSel, isHover) {
  mats.forEach((mat) => {
    if (!mat || !mat.emissive) return;
    if (!origEmissive.has(mat)) origEmissive.set(mat, mat.emissive.clone());
    const base = origEmissive.get(mat);
    if (isSel) {
      mat.emissive.copy(base).setRGB(1, 0.6, 0.25);
    } else if (isHover) {
      const c = base.clone();
      c.setRGB(0.45, 0.25, 0.12);
      mat.emissive.copy(c);
    } else {
      mat.emissive.copy(base);
    }
  });
}

function Model({ hovered, selected, onHover, onSelect }) {
  const { gltf } = useGLTF({ path: '/models/restaurant.glb' });
  const meshByName = useRef({});

  useEffect(() => {
    if (!gltf) return;
    gltf.scene.traverse((obj) => {
      if (!obj.isMesh) return;
      let n = obj.name || '';
      if (!n) {
        let p = obj.parent;
        while (p && !p.name) p = p.parent;
        n = (p && p.name) || '';
      }
      const m = /^table_T(\d+)$/.exec(n);
      if (!m) return;
      const name = 'T' + m[1];
      obj.userData.tableName = name;
      meshByName.current[name] = obj;
      obj.onPointerOver = (e) => { e.stopPropagation(); onHover(name); };
      obj.onClick = (e) => { e.stopPropagation(); onSelect(name); };
    });
  }, [gltf, onHover, onSelect]);

  useEffect(() => {
    if (!gltf) return;
    Object.values(meshByName.current).forEach((obj) => {
      const mats = Array.isArray(obj.material) ? obj.material : (obj.material ? [obj.material] : []);
      setTableHighlight(mats, obj.userData.tableName === selected, obj.userData.tableName === hovered);
    });
  }, [hovered, selected, gltf]);

  if (!gltf) return null;
  return <primitive object={gltf.scene} />;
}

export default function Book({ go, token }) {
  const [date, setDate] = useState('2030-01-01');
  const [slot, setSlot] = useState(SLOTS[0]);
  const [guests, setGuests] = useState(2);
  const [selected, setSelected] = useState(null);
  const [hovered, setHovered] = useState(null);
  const [tables, setTables] = useState([]);
  const [available, setAvailable] = useState([]);
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');

  useEffect(() => {
    api('/api/tables').then((r) => setTables(r.json.tables));
    api(`/api/availability?date=${date}&timeSlot=${encodeURIComponent(slot)}`).then((r) => setAvailable(r.json.available || []));
  }, [date, slot]);

  const onHover = (name) => setHovered(name);
  const onSelect = (name) => setSelected(name);

  const capacityOf = (name) => tables.find((t) => t.name === name)?.capacity ?? null;

  return (
    <div className="book">
      <div className="viewport">
        <Canvas camera={{ position: [12.5, 16, 18] }} dpr={[1, 2]}>
          <color attach="background" args={['#0d0f12']} />
          <ambientLight intensity={0.4} />
          <pointLight position={[10, 10, 10]} intensity={1.2} decay={2} />
          <pointLight position={[-10, 5, 10]} intensity={0.8} decay={2} />
          <hemisphereLight intensity={0.3} groundColor="#1a1a2e" skyColor="#4a4a6a" />
          <Model hovered={hovered} selected={selected} onHover={onHover} onSelect={onSelect} />
          <OrbitControls />
        </Canvas>
        <p>Hover or click a table mesh (names table_T01..table_T12) to select it.</p>
      </div>
      <div className="panel">
        <h3>Booking</h3>
        <label>date <input type="date" value={date} onChange={(e) => setDate(e.target.value)} /></label>
        <label>time slot
          <select value={slot} onChange={(e) => setSlot(e.target.value)}>{SLOTS.map((s) => <option key={s}>{s}</option>)}</select>
        </label>
        <label>guests <input type="number" min={1} max={12} value={guests} onChange={(e) => setGuests(Number(e.target.value))} /></label>
        <h4>Available tables (date {date}, {slot})</h4>
        <ul>
          {available.map((t) => (
            <li key={t.id} onClick={() => onSelect(t.name)}>
              {t.name} (cap {t.capacity})
            </li>
          ))}
        </ul>
        {hovered && <p>Hover: {hovered}</p>}
        {selected && (
          <p>Selected: {selected} — capacity {capacityOf(selected) ?? '?'}</p>
        )}
        {message && <p>{message}</p>}
        {error && <p className="error">{error}</p>}
        <button
          onClick={async () => {
            setError('');
            setMessage('');
            if (!selected) return setError('Select a table first');
            const t = tables.find((t) => t.name === selected);
            if (!t) return setError('Unknown table');
            if (guests > t.capacity) return setError('Too many guests for table');
            if (!available.some((a) => a.id === t.id)) return setError('Table not available for the selected slot');
            const r = await api('/api/bookings', { method: 'POST', token: getToken(), body: { date, timeSlot: slot, tableId: t.id, guests } });
            if (r.status === 201) setMessage('Booked ' + selected + ' for ' + guests + ' guests on ' + date + ' ' + slot);
            else setError(r.json?.error || 'booking failed');
          }}
        >
          Confirm booking
        </button>
      </div>
    </div>
  );
}
