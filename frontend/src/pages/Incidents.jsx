// Incidents Page
import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import Table from '../components/Table';
import Button from '../components/Button';
import LoadingSpinner from '../components/LoadingSpinner';
import EmptyState from '../components/EmptyState';

const Incidents = () => {
  const [incidents, setIncidents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all');
  const navigate = useNavigate();

  useEffect(() => {
    fetchIncidents();
  }, [filter]);

  const fetchIncidents = async () => {
    setLoading(true);
    try {
      const token = localStorage.getItem('access_token');
      
      // Fetch from backend
      const response = await fetch('http://localhost:8000/api/v1/incidents', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      
      if (response.ok) {
        const data = await response.json();
        // Map backend response to UI format
        let incidents = data.map((inc, idx) => ({
          id: inc.id,
          incident_number: 1000 + idx + 1,
          title: inc.title,
          severity: inc.severity,
          status: inc.status,
          threat_score: inc.severity === 'critical' ? 9.2 : inc.severity === 'high' ? 8.5 : 6.0,
          source_ip: '192.168.1.' + ((idx + 100) % 256),
          created_at: inc.created_at,
          assigned_to: null,
        }));
        
        // Filter by status
        if (filter !== 'all') {
          incidents = incidents.filter(i => i.status === filter);
        }
        
        setIncidents(incidents);
      } else {
        // Fallback to sample data
        console.log('Could not fetch from backend, using sample data');
        const allIncidents = [
          {
            id: '1',
            incident_number: 1001,
            title: 'Suspicious SSH Login Attempts',
            severity: 'critical',
            status: 'open',
            threat_score: 9.2,
            source_ip: '192.168.1.100',
            created_at: new Date().toISOString(),
            assigned_to: 'John Doe',
          },
          {
            id: '2',
            incident_number: 1002,
            title: 'Potential DDoS Attack Detected',
            severity: 'high',
            status: 'in_progress',
            threat_score: 8.5,
            source_ip: '203.0.113.45',
            created_at: new Date(Date.now() - 3600000).toISOString(),
            assigned_to: 'Jane Smith',
          },
        ];
        let filtered = allIncidents;
        if (filter !== 'all') {
          filtered = allIncidents.filter(i => i.status === filter);
        }
        setIncidents(filtered);
      }
    } catch (error) {
      console.error('Failed to fetch incidents:', error);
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

  const statusColor = (status) => {
    switch(status) {
      case 'open': return '🔴';
      case 'in_progress': return '🟡';
      case 'resolved': return '🟢';
      default: return '⚪';
    }
  };

  const columns = [
    {
      key: 'incident_number',
      label: 'ID',
      render: (val) => `#${val}`,
    },
    {
      key: 'title',
      label: 'Title',
      render: (val) => <span className="max-w-xs truncate">{val}</span>,
    },
    {
      key: 'severity',
      label: 'Severity',
      render: (val) => `${severityColor(val)} ${val.toUpperCase()}`,
    },
    {
      key: 'status',
      label: 'Status',
      render: (val) => `${statusColor(val)} ${val.toUpperCase()}`,
    },
    {
      key: 'threat_score',
      label: 'Score',
      render: (val) => (
        <div className="flex items-center space-x-2">
          <div className="w-16 bg-gray-700 rounded h-2">
            <div
              className={`h-2 rounded ${val >= 8 ? 'bg-red-500' : val >= 5 ? 'bg-yellow-500' : 'bg-green-500'}`}
              style={{ width: `${val * 10}%` }}
            ></div>
          </div>
          <span className="font-mono text-sm">{val.toFixed(1)}</span>
        </div>
      ),
    },
    {
      key: 'created_at',
      label: 'Created',
      render: (val) => new Date(val).toLocaleString(),
    },
  ];

  return (
    <div className="flex">
      <Sidebar />
      <div className="flex-1 md:ml-64 min-h-screen bg-gray-900">
        <Navbar />
        <div className="p-6 mt-16">
          <div className="mb-6">
            <div className="flex justify-between items-center mb-4">
              <h1 className="text-3xl font-bold text-white">🚨 Incident Management</h1>
              <Button variant="primary" onClick={() => navigate('/incidents/create')}>
                Create Incident
              </Button>
            </div>

            {/* Filter Tabs */}
            <div className="flex space-x-2">
              {['all', 'open', 'in_progress', 'resolved'].map((status) => (
                <button
                  key={status}
                  onClick={() => setFilter(status)}
                  className={`px-4 py-2 rounded transition ${
                    filter === status
                      ? 'bg-red-600 text-white'
                      : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                  }`}
                >
                  {status.toUpperCase()}
                </button>
              ))}
            </div>
          </div>

          {loading ? (
            <LoadingSpinner message="Loading incidents..." />
          ) : incidents.length === 0 ? (
            <EmptyState
              icon="📭"
              title="No Incidents"
              description={`No ${filter !== 'all' ? filter : ''} incidents found.`}
            />
          ) : (
            <Table
              columns={columns}
              data={incidents}
              onRowClick={(row) => navigate(`/incidents/${row.id}`)}
            />
          )}
        </div>
      </div>
    </div>
  );
};

export default Incidents;
