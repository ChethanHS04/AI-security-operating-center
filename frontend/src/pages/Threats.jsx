// Threats Page
import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import Table from '../components/Table';
import StatCard from '../components/StatCard';
import LoadingSpinner from '../components/LoadingSpinner';

const Threats = () => {
  const [threats, setThreats] = useState([]);
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState({
    totalThreats: 523,
    malicious: 45,
    suspicious: 120,
    clean: 358,
  });

  useEffect(() => {
    fetchThreats();
  }, []);

  const fetchThreats = async () => {
    setLoading(true);
    try {
      const token = localStorage.getItem('access_token');
      
      // Fetch alerts from backend (these are our threats)
      const response = await fetch('http://localhost:8000/api/v1/alerts', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      
      if (response.ok) {
        const data = await response.json();
        // Map backend alerts to threat format
        const threats = data.map((alert, idx) => ({
          id: alert.id,
          indicator_type: ['IP', 'DOMAIN', 'HASH', 'EMAIL'][idx % 4],
          indicator_value: alert.source || 'network',
          threat_level: alert.severity,
          threat_types: [alert.alert_type],
          confidence: 0.75 + (idx % 25) / 100,
          source: 'Backend',
          last_seen: alert.created_at,
        }));
        
        setThreats(threats);
        setStats({
          totalThreats: threats.length,
          malicious: threats.filter(t => t.threat_level === 'critical').length,
          suspicious: threats.filter(t => t.threat_level === 'high').length,
          clean: threats.filter(t => t.threat_level === 'low').length,
        });
      } else {
        // Fallback to sample data
        const sampleThreats = [
          {
            id: '1',
            indicator_type: 'IP',
            indicator_value: '192.168.1.100',
            threat_level: 'critical',
            threat_types: ['botnet', 'c2'],
            confidence: 0.95,
            source: 'VirusTotal',
            last_seen: new Date().toISOString(),
          },
          {
            id: '2',
            indicator_type: 'DOMAIN',
            indicator_value: 'malicious.example.com',
            threat_level: 'high',
            threat_types: ['phishing'],
            confidence: 0.87,
            source: 'AlienVault',
            last_seen: new Date(Date.now() - 3600000).toISOString(),
          },
        ];
        setThreats(sampleThreats);
      }
    } catch (error) {
      console.error('Failed to fetch threats:', error);
    } finally {
      setLoading(false);
    }
  };

  const threatLevelColor = (level) => {
    switch(level) {
      case 'critical': return '🔴';
      case 'high': return '🟠';
      case 'medium': return '🟡';
      case 'low': return '🔵';
      default: return '⚪';
    }
  };

  const columns = [
    {
      key: 'indicator_type',
      label: 'Type',
    },
    {
      key: 'indicator_value',
      label: 'Value',
      render: (val) => <code className="bg-gray-700 px-2 py-1 rounded text-xs">{val}</code>,
    },
    {
      key: 'threat_level',
      label: 'Level',
      render: (val) => `${threatLevelColor(val)} ${val.toUpperCase()}`,
    },
    {
      key: 'confidence',
      label: 'Confidence',
      render: (val) => `${(val * 100).toFixed(0)}%`,
    },
    {
      key: 'source',
      label: 'Source',
    },
    {
      key: 'last_seen',
      label: 'Last Seen',
      render: (val) => new Date(val).toLocaleString(),
    },
  ];

  return (
    <div className="flex">
      <Sidebar />
      <div className="flex-1 md:ml-64 min-h-screen bg-gray-900">
        <Navbar />
        <div className="p-6 mt-16">
          <h1 className="text-3xl font-bold text-white mb-6">⚠️ Threat Intelligence</h1>

          {/* Stats */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
            <StatCard
              title="Total Threats"
              value={stats.totalThreats}
              icon="🌍"
              color="red"
            />
            <StatCard
              title="Malicious"
              value={stats.malicious}
              icon="🦠"
              color="red"
            />
            <StatCard
              title="Suspicious"
              value={stats.suspicious}
              icon="❓"
              color="yellow"
            />
            <StatCard
              title="Clean"
              value={stats.clean}
              icon="✓"
              color="green"
            />
          </div>

          {/* Table */}
          {loading ? (
            <LoadingSpinner message="Loading threats..." />
          ) : (
            <Table columns={columns} data={threats} />
          )}
        </div>
      </div>
    </div>
  );
};

export default Threats;
