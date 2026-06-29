// Sidebar Component
import React from 'react';
import { Link } from 'react-router-dom';

const Sidebar = () => {
  const menuItems = [
    { label: 'Dashboard', icon: '📊', path: '/dashboard' },
    { label: 'Incidents', icon: '🚨', path: '/incidents' },
    { label: 'Threats', icon: '⚠️', path: '/threats' },
    { label: 'Logs', icon: '📝', path: '/logs' },
    { label: 'Blocked IPs', icon: '🚫', path: '/blocked-ips' },
    { label: 'Analytics', icon: '📈', path: '/analytics' },
    { label: 'Settings', icon: '⚙️', path: '/settings' },
  ];

  return (
    <aside className="hidden md:flex flex-col w-64 bg-gray-800 text-white h-screen fixed left-0 top-16">
      <div className="flex-1 overflow-y-auto p-4 space-y-2">
        {menuItems.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className="flex items-center space-x-3 px-4 py-2 rounded hover:bg-gray-700 transition"
          >
            <span className="text-xl">{item.icon}</span>
            <span>{item.label}</span>
          </Link>
        ))}
      </div>
    </aside>
  );
};

export default Sidebar;
