// Dashboard Page
import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import StatCard from '../components/StatCard';
import AlertPanel from '../components/AlertPanel';
import ThreatChart from '../components/ThreatChart';
import IncidentCard from '../components/IncidentCard';
import LoadingSpinner from '../components/LoadingSpinner';
import { useNavigate } from 'react-router-dom';

const Dashboard = () => {
  const [stats, setStats] = useState({
    activeIncidents: 12,
    alertsToday: 456,
    blockedIps: 34,
    threatLevel: 'HIGH',
    malwareDetected: 5,
    uptime: 99.95,
  });
  const [incidents, setIncidents] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const token = localStorage.getItem('access_token');
    if (!token) {
      navigate('/login');
      return;
    }

    fetchDashboardData();
    const interval = setInterval(fetchDashboardData, 5000); // Update every 5 seconds
    return () => clearInterval(interval);
  }, [navigate]);

  const fetchDashboardData = async () => {
    try {
      const token = localStorage.getItem('access_token');
      
      // Fetch statistics from backend
      try {
        const statsResponse = await fetch('http://localhost:8000/api/v1/stats/overview', {
          headers: { 'Authorization': `Bearer ${token}` }
        });
        if (statsResponse.ok) {
          const statsData = await statsResponse.json();
          setStats({
            activeIncidents: statsData.open_incidents,
            alertsToday: statsData.total_alerts,
            blockedIps: 0,
            threatLevel: statsData.critical_incidents > 0 ? 'CRITICAL' : 'HIGH',
            malwareDetected: statsData.critical_incidents,
            uptime: 99.95,
          });
        }
      } catch (error) {
        console.log('Could not fetch backend stats');
      }
      
      // Fetch incidents from backend
      try {
        const incidentsResponse = await fetch('http://localhost:8000/api/v1/incidents', {
          headers: { 'Authorization': `Bearer ${token}` }
        });
        if (incidentsResponse.ok) {
          const incidentsData = await incidentsResponse.json();
          // Map backend response to dashboard format
          const formattedIncidents = incidentsData.map((inc, idx) => ({
            id: inc.id,
            incident_number: 1000 + idx + 1,
            title: inc.title,
            severity: inc.severity,
            status: inc.status,
            threat_score: inc.severity === 'critical' ? 9.2 : inc.severity === 'high' ? 8.5 : 6.0,
            source_ip: '192.168.1.' + ((idx + 100) % 256),
            created_at: inc.created_at,
          }));
          setIncidents(formattedIncidents);
        }
      } catch (error) {
        console.log('Could not fetch backend incidents');
      }
      
      // Fetch alerts from backend
      try {
        const alertsResponse = await fetch('http://localhost:8000/api/v1/alerts', {
          headers: { 'Authorization': `Bearer ${token}` }
        });
        if (alertsResponse.ok) {
          const alertsData = await alertsResponse.json();
          setAlerts(alertsData.slice(0, 5)); // Show latest 5 alerts
        }
      } catch (error) {
        console.log('Could not fetch backend alerts');
      }
      
      setLoading(false);
    } catch (error) {
      console.error('Failed to fetch dashboard data:', error);
      setLoading(false);
    }
  };

  const getThreatLevelColor = (level) => {
    switch(level) {
      case 'CRITICAL': return 'red';
      case 'HIGH': return 'red';
      case 'MEDIUM': return 'yellow';
      case 'LOW': return 'green';
      default: return 'blue';
    }
  };

  return (
    <div className="flex">
      <Sidebar />
      <div className="flex-1 md:ml-64 min-h-screen bg-gray-900">
        <Navbar />
        <div className="p-6 mt-16">
          {/* Statistics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-8">
            <StatCard
              title="Active Incidents"
              value={stats.activeIncidents}
              icon="🚨"
              color="red"
              trend={15}
              onClick={() => navigate('/incidents')}
            />
            <StatCard
              title="Alerts Today"
              value={stats.alertsToday.toLocaleString()}
              icon="🔔"
              color="orange"
              trend={8}
            />
            <StatCard
              title="Blocked IPs"
              value={stats.blockedIps}
              icon="🚫"
              color="green"
              trend={-12}
              onClick={() => navigate('/blocked-ips')}
            />
            <StatCard
              title="System Uptime"
              value={`${stats.uptime}%`}
              icon="📈"
              color="blue"
            />
            <StatCard
              title="Malware Detected"
              value={stats.malwareDetected}
              icon="🦠"
              color="purple"
              trend={25}
            />
            <StatCard
              title="Threat Level"
              value={stats.threatLevel}
              icon={stats.threatLevel === 'CRITICAL' ? '🔥' : '⚠️'}
              color={getThreatLevelColor(stats.threatLevel)}
            />
          </div>

          {/* Charts and Alerts */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
            <div className="lg:col-span-2">
              <ThreatChart type="line" />
            </div>
            
            {/* Real-Time Alerts */}
            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <div className="flex justify-between items-center mb-4">
                <h3 className="text-xl font-bold text-white flex items-center">
                  🔔 Real-Time Alerts
                  <span className="ml-2 w-3 h-3 bg-red-500 rounded-full animate-pulse"></span>
                </h3>
                <button
                  onClick={fetchDashboardData}
                  className="px-3 py-1 bg-red-600 hover:bg-red-700 text-white text-sm rounded"
                >
                  🔄 Refresh
                </button>
              </div>
              
              {alerts.length > 0 ? (
                <div className="space-y-3 max-h-96 overflow-y-auto">
                  {alerts.map((alert, idx) => (
                    <div key={alert.id || idx} className="bg-gray-700 p-3 rounded border border-gray-600 hover:border-red-500 transition">
                      <div className="flex items-start justify-between">
                        <div className="flex-1">
                          <div className="font-medium text-white text-sm truncate">
                            {alert.title || alert.alert_type}
                          </div>
                          <div className="text-xs text-gray-400 mt-1">
                            {alert.description || alert.source}
                          </div>
                        </div>
                        <span className={`ml-2 px-2 py-1 rounded text-xs font-bold ${
                          alert.severity === 'critical' ? 'bg-red-900 text-red-200' :
                          alert.severity === 'high' ? 'bg-orange-900 text-orange-200' :
                          alert.severity === 'medium' ? 'bg-yellow-900 text-yellow-200' :
                          'bg-blue-900 text-blue-200'
                        }`}>
                          {alert.severity?.toUpperCase() || 'INFO'}
                        </span>
                      </div>
                      <div className="text-xs text-gray-500 mt-2">
                        {new Date(alert.created_at).toLocaleTimeString()}
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="text-center py-8 text-gray-400">
                  <div className="text-4xl mb-2">✅</div>
                  <div>No active alerts</div>
                </div>
              )}
            </div>
          </div>

          {/* Recent Incidents */}
          <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-2xl font-bold text-white">🎯 Recent Incidents</h2>
              <button
                onClick={() => navigate('/incidents')}
                className="text-sm px-4 py-2 bg-red-600 hover:bg-red-700 rounded text-white"
              >
                View All
              </button>
            </div>

            {loading ? (
              <LoadingSpinner message="Loading incidents..." />
            ) : (
              <div className="space-y-3">
                {incidents.map((incident) => (
                  <IncidentCard key={incident.id} incident={incident} />
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
