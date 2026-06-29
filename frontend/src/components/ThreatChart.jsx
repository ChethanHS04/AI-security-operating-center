// ThreatChart Component
import React, { useState, useEffect } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, BarChart, Bar } from 'recharts';

const ThreatChart = ({ type = 'line' }) => {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Sample data for demonstration
    const sampleData = [
      { time: '00:00', threats: 12, blocked: 5, anomalies: 3 },
      { time: '04:00', threats: 19, blocked: 8, anomalies: 5 },
      { time: '08:00', threats: 45, blocked: 22, anomalies: 12 },
      { time: '12:00', threats: 38, blocked: 18, anomalies: 8 },
      { time: '16:00', threats: 52, blocked: 31, anomalies: 15 },
      { time: '20:00', threats: 67, blocked: 42, anomalies: 20 },
      { time: '23:59', threats: 48, blocked: 28, anomalies: 14 },
    ];
    setData(sampleData);
    setLoading(false);
  }, []);

  if (loading) return <div className="text-center text-gray-400">Loading chart...</div>;

  return (
    <div className="bg-gray-800 rounded-lg p-4 border border-gray-700">
      <h3 className="text-xl font-bold text-white mb-4">📊 Threat Activity Timeline</h3>
      <ResponsiveContainer width="100%" height={300}>
        {type === 'line' ? (
          <LineChart data={data}>
            <CartesianGrid stroke="#444" />
            <XAxis stroke="#999" dataKey="time" />
            <YAxis stroke="#999" />
            <Tooltip contentStyle={{ backgroundColor: '#1a1a1a', border: '1px solid #444' }} />
            <Legend />
            <Line type="monotone" dataKey="threats" stroke="#ef4444" name="Total Threats" />
            <Line type="monotone" dataKey="blocked" stroke="#10b981" name="Blocked" />
            <Line type="monotone" dataKey="anomalies" stroke="#f59e0b" name="Anomalies" />
          </LineChart>
        ) : (
          <BarChart data={data}>
            <CartesianGrid stroke="#444" />
            <XAxis stroke="#999" dataKey="time" />
            <YAxis stroke="#999" />
            <Tooltip contentStyle={{ backgroundColor: '#1a1a1a', border: '1px solid #444' }} />
            <Legend />
            <Bar dataKey="threats" fill="#ef4444" name="Threats" />
            <Bar dataKey="blocked" fill="#10b981" name="Blocked" />
            <Bar dataKey="anomalies" fill="#f59e0b" name="Anomalies" />
          </BarChart>
        )}
      </ResponsiveContainer>
    </div>
  );
};

export default ThreatChart;
