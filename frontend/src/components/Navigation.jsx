import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import './Navigation.css';

export default function Navigation() {
  const navigate = useNavigate();
  const { user, logout } = useAuth();

  const handleLogout = async () => {
    await logout();
    navigate('/login');
  };

  return (
    <nav className="navigation">
      <div className="nav-container">
        <div className="nav-brand">
          <h2 onClick={() => navigate('/')}>📋 Task Manager</h2>
        </div>

        <div className="nav-links">
          <button onClick={() => navigate('/')} className="nav-link">
            Dashboard
          </button>
          <button onClick={() => navigate('/projects')} className="nav-link">
            Projects
          </button>
        </div>

        <div className="nav-user">
          <span className="user-name">{user?.name}</span>
          <button onClick={handleLogout} className="btn-logout">
            Logout
          </button>
        </div>
      </div>
    </nav>
  );
}
