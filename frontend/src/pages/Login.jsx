// Login Page
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import Button from '../components/Button';

const Login = ({ onLogin }) => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      // Try to call backend first
      try {
        const response = await fetch('http://localhost:8000/api/v1/auth/login', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ username, password }),
        });

        if (response.ok) {
          const data = await response.json();
          localStorage.setItem('access_token', data.access_token);
          localStorage.setItem('user', JSON.stringify(data.user));
          onLogin && onLogin();
          navigate('/dashboard');
          return;
        }
      } catch (backendErr) {
        // Backend not available, use demo mode
        console.log('Backend not available, using demo mode');
      }

      // Demo mode - allow admin/admin
      if (username === 'admin' && password === 'admin') {
        const demoUser = {
          id: 1,
          username: 'admin',
          email: 'admin@example.com',
          role: 'admin',
        };
        localStorage.setItem('access_token', 'demo_token_' + Date.now());
        localStorage.setItem('user', JSON.stringify(demoUser));
        onLogin && onLogin();
        navigate('/dashboard');
      } else {
        setError('Invalid credentials. Use admin/admin for demo mode.');
      }
    } catch (err) {
      setError('Login failed. Please try again.');
      console.error('Login error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ minHeight: '100vh', backgroundColor: '#111827', display: 'flex', alignItems: 'center', justifyContent: 'center', padding: '1rem' }}>
      <div style={{ width: '100%', maxWidth: '28rem' }}>
        <div style={{ backgroundColor: '#1f2937', border: '1px solid #374151', borderRadius: '0.5rem', padding: '2rem', boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.1)' }}>
          <div style={{ textAlign: 'center', marginBottom: '2rem' }}>
            <h1 style={{ fontSize: '2.25rem', fontWeight: 'bold', color: '#ef4444', marginBottom: '0.5rem' }}>🛡️ AI-SOC</h1>
            <p style={{ color: '#9ca3af' }}>Cloud-Based Incident Response</p>
          </div>

          {error && (
            <div style={{ backgroundColor: '#7f1d1d', border: '1px solid #991b1b', borderRadius: '0.25rem', padding: '0.75rem', marginBottom: '1rem', color: '#fecaca', fontSize: '0.875rem' }}>
              {error}
            </div>
          )}

          <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div>
              <label style={{ display: 'block', color: '#d1d5db', fontSize: '0.875rem', fontWeight: '600', marginBottom: '0.5rem' }}>Username</label>
              <input
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                style={{ width: '100%', padding: '0.5rem 1rem', backgroundColor: '#374151', border: '1px solid #4b5563', borderRadius: '0.25rem', color: '#ffffff', outline: 'none' }}
                placeholder="admin"
                required
              />
            </div>

            <div>
              <label style={{ display: 'block', color: '#d1d5db', fontSize: '0.875rem', fontWeight: '600', marginBottom: '0.5rem' }}>Password</label>
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                style={{ width: '100%', padding: '0.5rem 1rem', backgroundColor: '#374151', border: '1px solid #4b5563', borderRadius: '0.25rem', color: '#ffffff', outline: 'none' }}
                placeholder="••••••••"
                required
              />
            </div>

            <button
              type="submit"
              disabled={loading}
              style={{
                width: '100%',
                backgroundColor: '#dc2626',
                color: 'white',
                fontWeight: '600',
                borderRadius: '0.25rem',
                padding: '0.5rem 1rem',
                border: 'none',
                cursor: loading ? 'not-allowed' : 'pointer',
                opacity: loading ? 0.6 : 1,
              }}
            >
              {loading ? 'Logging in...' : 'Sign In'}
            </button>
          </form>

          <div style={{ marginTop: '1.5rem', paddingTop: '1.5rem', borderTop: '1px solid #4b5563' }}>
            <p style={{ textAlign: 'center', color: '#9ca3af', fontSize: '0.875rem' }}>Demo Credentials:</p>
            <p style={{ textAlign: 'center', color: '#d1d5db', fontSize: '0.875rem', fontWeight: '600', marginTop: '0.5rem' }}>Username: admin</p>
            <p style={{ textAlign: 'center', color: '#d1d5db', fontSize: '0.875rem', fontWeight: '600' }}>Password: admin</p>
            <p style={{ textAlign: 'center', color: '#6b7280', fontSize: '0.75rem', marginTop: '0.75rem' }}>Backend not required - demo mode enabled</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Login;
