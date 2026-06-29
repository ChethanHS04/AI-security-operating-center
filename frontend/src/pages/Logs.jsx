// Logs Page
import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import Table from '../components/Table';
import LoadingSpinner from '../components/LoadingSpinner';

const Logs = () => {
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchLogs();
  }, [filter]);

  const fetchLogs = async () => {
    setLoading(true);
    try {
      const sampleLogs = [
        {
          id: '1',
          log_type: 'firewall',
          severity: 'high',
          source_ip: '192.168.1.100',
          destination_ip: '10.0.0.50',
          message: 'Blocked suspicious connection attempt',
          created_at: new Date().toISOString(),
        },
        {
          id: '2',
          log_type: 'auth',
          severity: 'critical',
          source_ip: '203.0.113.45',
          destination_ip: 'N/A',
          message: 'Multiple failed login attempts detected',
          created_at: new Date(Date.now() - 300000).toISOString(),
        },
        {
          id: '3',
          log_type: 'application',
          severity: 'medium',
          source_ip: '198.51.100.89',
          destination_ip: '10.0.0.1',
          message: 'SQL injection attempt detected',
          created_at: new Date(Date.now() - 600000).toISOString(),
        },
        {
          id: '4',
          log_type: 'network',
          severity: 'low',
          source_ip: '172.16.0.0',
          destination_ip: '8.8.8.8',
          message: 'DNS query to suspicious domain',
          created_at: new Date(Date.now() - 900000).toISOString(),
        },
      ];

      let filtered = sampleLogs;
      if (filter !== 'all') {
        filtered = sampleLogs.filter(l => l.severity === filter);
      }

      setLogs(filtered);
    } catch (error) {
      console.error('Failed to fetch logs:', error);
    } finally {
      setLoading(false);
    }
  };

  const severityColor = (severity) => {
    switch(severity) {
      case 'critical': return '🔴';
      case 'high': return '🟠';
      case 'medium': return '🟡';
      case 'low': return '🔵';
      default: return '⚪';
    }
  };

  const logTypeIcon = (type) => {
    const icons = {
      firewall: '🔥',
      auth: '🔐',
      application: '📱',
      network: '🌐',
      system: '⚙️',
    };
    return icons[type] || '📝';
  };

  const columns = [
    {
      key: 'log_type',
      label: 'Type',
      render: (val) => `${logTypeIcon(val)} ${val.toUpperCase()}`,
    },
    {
      key: 'severity',
      label: 'Severity',
      render: (val) => `${severityColor(val)} ${val.toUpperCase()}`,
    },
    {
      key: 'source_ip',
      label: 'Source IP',
      render: (val) => <code className="bg-gray-700 px-2 py-1 rounded text-xs">{val}</code>,
    },
    {
      key: 'destination_ip',
      label: 'Destination IP',
      render: (val) => <code className="bg-gray-700 px-2 py-1 rounded text-xs">{val}</code>,
    },
    {
      key: 'message',
      label: 'Message',
      render: (val) => <span className="max-w-xs truncate">{val}</span>,
    },
    {
      key: 'created_at',
      label: 'Time',
      render: (val) => new Date(val).toLocaleString(),
    },
  ];

  return (
    <div className="flex">
      <Sidebar />
      <div className="flex-1 md:ml-64 min-h-screen bg-gray-900">
        <Navbar />
        <div className="p-6 mt-16">
          <h1 className="text-3xl font-bold text-white mb-6">📝 System Logs</h1>

          {/* Filter */}
          <div className="mb-6 flex space-x-2">
            {['all', 'critical', 'high', 'medium', 'low'].map((severity) => (
              <button
                key={severity}
                onClick={() => setFilter(severity)}
                className={`px-4 py-2 rounded transition ${
                  filter === severity
                    ? 'bg-red-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                {severity.toUpperCase()}
              </button>
            ))}
          </div>

          {loading ? (
            <LoadingSpinner message="Loading logs..." />
          ) : (
            <Table columns={columns} data={logs} />
          )}
        </div>
      </div>
    </div>
  );
};

export default Logs;
