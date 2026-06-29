// IncidentCard Component
import React from 'react';
import { Link } from 'react-router-dom';

const IncidentCard = ({ incident }) => {
  const severityColor = {
    critical: 'bg-red-900 text-red-200',
    high: 'bg-orange-900 text-orange-200',
    medium: 'bg-yellow-900 text-yellow-200',
    low: 'bg-blue-900 text-blue-200',
  };

  const statusIcon = {
    open: '🔴',
    in_progress: '🟡',
    resolved: '🟢',
    closed: '⚪',
  };

  return (
    <Link to={`/incidents/${incident.id}`}>
      <div className="bg-gray-800 rounded-lg p-4 hover:bg-gray-700 transition cursor-pointer border-l-4 border-red-500">
        <div className="flex justify-between items-start mb-2">
          <div className="flex-1">
            <h3 className="text-lg font-bold text-white truncate">#{incident.incident_number} - {incident.title}</h3>
            <p className="text-xs text-gray-400 mt-1">{new Date(incident.created_at).toLocaleString()}</p>
          </div>
          <div className="flex items-center space-x-2 ml-2">
            <span className="text-2xl">{statusIcon[incident.status]}</span>
            <span className={`px-2 py-1 rounded text-xs font-bold ${severityColor[incident.severity]}`}>
              {incident.severity.toUpperCase()}
            </span>
          </div>
        </div>
        
        <div className="flex justify-between items-center mt-3">
          <div className="flex items-center space-x-4">
            <span className="text-sm text-gray-300">🎯 Threat Score: <strong>{incident.threat_score}</strong></span>
            <span className="text-sm text-gray-300">📍 IP: <strong className="font-mono">{incident.source_ip}</strong></span>
          </div>
          <span className="text-2xl">{incident.threat_score >= 8 ? '🔥' : incident.threat_score >= 5 ? '⚡' : '✓'}</span>
        </div>
      </div>
    </Link>
  );
};

export default IncidentCard;
