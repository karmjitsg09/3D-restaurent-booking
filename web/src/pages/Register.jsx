import { useState } from 'react';
import { api } from '../api.js';

export default function Register({ go }) {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const submit = async (e) => {
    e.preventDefault();
    const r = await api('/api/auth/register', { method: 'POST', body: { email, password } });
    if (r.status !== 200) return setError(r.json?.error || 'register failed');
    localStorage.setItem('token', r.json.token);
    window.location.reload();
  };
  return (
    <div className="page">
      <h2>Register</h2>
      <form onSubmit={submit}>
        <input value={email} onChange={(e) => setEmail(e.target.value)} placeholder="email" />
        <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="password (min 6)" />
        <button type="submit">Register</button>
      </form>
      {error && <p>{error}</p>}
      <p>Already registered? <a onClick={() => go('login')}>Login</a></p>
    </div>
  );
}
