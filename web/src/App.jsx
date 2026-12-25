import { useState } from 'react';
import Landing from './pages/Landing.jsx';
import Intro from './pages/Intro.jsx';
import Login from './pages/Login.jsx';
import Register from './pages/Register.jsx';
import Book from './pages/Book.jsx';
import MyBookings from './pages/MyBookings.jsx';
import Admin from './pages/Admin.jsx';
import { getToken, setToken } from './api.js';

export default function App() {
  const [page, setPage] = useState('landing');
  const [token, setTok] = useState(getToken());

  const nav = (p) => {
    if ((p === 'book' || p === 'bookings' || p === 'admin') && !getToken()) {
      setPage('login');
      return;
    }
    setPage(p);
  };

  return (
    <div className="app">
      <header className="topbar">
        <button onClick={() => nav('landing')}>Home</button>
        <button onClick={() => nav('intro')}>Intro</button>
        <button onClick={() => nav('book')}>3D Restaurant</button>
        {token && <button onClick={() => nav('bookings')}>My Bookings</button>}
        {token && <button onClick={() => nav('admin')}>Admin</button>}
        {token ? (
          <button onClick={() => { setToken(null); setTok(null); setPage('landing'); }}>Logout</button>
        ) : (
          <button onClick={() => nav('login')}>Login</button>
        )}
      </header>
      <main>
        {page === 'landing' && <Landing go={nav} />}
        {page === 'intro' && <Intro go={nav} />}
        {page === 'login' && <Login go={nav} />}
        {page === 'register' && <Register go={nav} />}
        {page === 'book' && <Book go={nav} token={token} />}
        {page === 'bookings' && <MyBookings token={token} />}
        {page === 'admin' && <Admin token={token} />}
      </main>
    </div>
  );
}
