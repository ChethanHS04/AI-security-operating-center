import React, { useState, useEffect } from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';

// Pages
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import Incidents from './pages/Incidents';
import CreateIncident from './pages/CreateIncident';
import Threats from './pages/Threats';
import BlockedIPs from './pages/BlockedIPs';
import Logs from './pages/Logs';
import Settings from './pages/Settings';
import LoadingSpinner from './components/LoadingSpinner';

// Protected Route Component
const ProtectedRoute = ({ element, isAuthenticated, isLoading }) => {
  if (isLoading) {
    return <LoadingSpinner message="Loading..." />;
  }
  return isAuthenticated ? element : <Navigate to="/login" replace />;
};

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Check if user has valid token
    const token = localStorage.getItem('access_token');
    setIsAuthenticated(!!token);
    setIsLoading(false);
  }, []);

  const handleLogin = () => {
    setIsAuthenticated(true);
  };

  const handleLogout = () => {
    setIsAuthenticated(false);
    localStorage.removeItem('access_token');
    localStorage.removeItem('user');
  };

  return (
    <div className="App min-h-screen bg-gray-900">
      <Routes>
        <Route 
          path="/login" 
          element={<Login onLogin={handleLogin} />} 
        />
        <Route 
          path="/dashboard" 
          element={<ProtectedRoute element={<Dashboard onLogout={handleLogout} />} isAuthenticated={isAuthenticated} isLoading={isLoading} />} 
        />
        <Route 
          path="/incidents" 
          element={<ProtectedRoute element={<Incidents onLogout={handleLogout} />} isAuthenticated={isAuthenticated} isLoading={isLoading} />} 
        />
        <Route 
          path="/incidents/create" 
          element={<ProtectedRoute element={<CreateIncident onLogout={handleLogout} />} isAuthenticated={isAuthenticated} isLoading={isLoading} />} 
        />
        <Route 
          path="/incidents/:id" 
          element={<ProtectedRoute element={<Incidents onLogout={handleLogout} />} isAuthenticated={isAuthenticated} isLoading={isLoading} />} 
        />
        <Route 
          path="/threats" 
          element={<ProtectedRoute element={<Threats onLogout={handleLogout} />} isAuthenticated={isAuthenticated} isLoading={isLoading} />} 
        />
        <Route 
          path="/blocked-ips" 
          element={<ProtectedRoute element={<BlockedIPs onLogout={handleLogout} />} isAuthenticated={isAuthenticated} isLoading={isLoading} />} 
        />
        <Route 
          path="/logs" 
          element={<ProtectedRoute element={<Logs onLogout={handleLogout} />} isAuthenticated={isAuthenticated} isLoading={isLoading} />} 
        />
        <Route 
          path="/settings" 
          element={<ProtectedRoute element={<Settings onLogout={handleLogout} />} isAuthenticated={isAuthenticated} isLoading={isLoading} />} 
        />
        <Route path="/" element={<Navigate to={isAuthenticated ? "/dashboard" : "/login"} replace />} />
        <Route path="*" element={<Navigate to={isAuthenticated ? "/dashboard" : "/login"} replace />} />
      </Routes>
    </div>
  );
}

export default App;
