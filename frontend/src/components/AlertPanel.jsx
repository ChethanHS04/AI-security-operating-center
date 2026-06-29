// AlertPanel Component
import React, { useState, useEffect } from 'react';

const AlertPanel = ({ maxItems = 5 }) => {
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchAlerts();
    const interval = setInterval(fetchAlerts, 5000); // Refresh every 5 seconds
    return () => clearInterval(interval);
  }, []);

  const fetchAlerts = async () => {
    try {
      setLoading(true);
      const token = localStorage.getItem('access_token');
      const response = await fetch('http://localhost:8000/api/v1/alerts?skip=0&limit=5', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (response.ok) {
        const data = await response.json();
        setAlerts(data.alerts || []);
      }
    } catch (error) {
      console.error('Failed to fetch alerts:', error);
    } finally {
      setLoading(false);
    }
  };

  const alertLevelColor = {
    critical: 'bg-red-900 border-red-500',
    high: 'bg-orange-900 border-orange-500',
    medium: 'bg-yellow-900 border-yellow-500',
    low: 'bg-blue-900 border-blue-500',
  };

  return (
    <div className="bg-gray-800 rounded-lg p-4 border border-gray-700">
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-xl font-bold text-white">🔔 Real-Time Alerts</h2>
        <button
          onClick={fetchAlerts}
          className="text-sm px-3 py-1 bg-red-600 hover:bg-red-700 rounded text-white"
        >
          Refresh
        </button>
      </div>

      {loading && <p className="text-gray-400">Loading alerts...</p>}

      {alerts.length === 0 && !loading && (
        <p className="text-gray-400 text-center py-4">No active alerts</p>
      )}

      <div className="space-y-2 max-h-96 overflow-y-auto">
        {alerts.map((alert) => (
          <div
            key={alert.id}
            className={`p-3 rounded border-l-4 ${alertLevelColor[alert.alert_level] || 'bg-gray-700 border-gray-600'}`}
          >
            <div className="flex justify-between items-start">
              <div className="flex-1">
                <p className="font-semibold text-white text-sm">{alert.alert_type}</p>
                <p className="text-xs text-gray-300 mt-1">{alert.message}</p>
              </div>
              <span className="text-xs text-gray-400 ml-2 whitespace-nowrap">
                {new Date(alert.created_at).toLocaleTimeString()}
              </span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default AlertPanel;
