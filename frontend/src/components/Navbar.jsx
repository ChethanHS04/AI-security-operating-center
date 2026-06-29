// Navbar Component
import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';

const Navbar = () => {
  const [isDropdownOpen, setIsDropdownOpen] = useState(false);
  const navigate = useNavigate();
  const user = JSON.parse(localStorage.getItem('user') || '{}');

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user');
    navigate('/login');
  };

  return (
    <nav className="bg-gray-900 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4">
        <div className="flex justify-between items-center h-16">
          <div className="flex items-center space-x-8">
            <Link to="/dashboard" className="text-2xl font-bold text-red-500 hover:text-red-400">
              🛡️ AI-SOC
            </Link>
            <div className="hidden md:flex space-x-6">
              <Link to="/dashboard" className="hover:text-red-400 transition">Dashboard</Link>
              <Link to="/incidents" className="hover:text-red-400 transition">Incidents</Link>
              <Link to="/threats" className="hover:text-red-400 transition">Threats</Link>
              <Link to="/logs" className="hover:text-red-400 transition">Logs</Link>
            </div>
          </div>
          
          <div className="flex items-center space-x-4">
            <span className="text-sm text-gray-400">{user.email}</span>
            <div className="relative">
              <button
                onClick={() => setIsDropdownOpen(!isDropdownOpen)}
                className="w-10 h-10 rounded-full bg-red-500 hover:bg-red-600 flex items-center justify-center"
              >
                {user.username?.[0]?.toUpperCase() || 'U'}
              </button>
              {isDropdownOpen && (
                <div className="absolute right-0 mt-2 w-48 bg-gray-800 rounded shadow-lg z-50">
                  <Link to="/settings" className="block px-4 py-2 hover:bg-gray-700">Settings</Link>
                  <button
                    onClick={handleLogout}
                    className="w-full text-left px-4 py-2 hover:bg-gray-700 text-red-400"
                  >
                    Logout
                  </button>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
