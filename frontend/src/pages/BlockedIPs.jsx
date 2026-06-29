// Blocked IPs Page
import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import Table from '../components/Table';
import Button from '../components/Button';
import LoadingSpinner from '../components/LoadingSpinner';
import EmptyState from '../components/EmptyState';

const BlockedIPs = () => {
  const [blockedIPs, setBlockedIPs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showBlockForm, setShowBlockForm] = useState(false);
  const [newIP, setNewIP] = useState('');
  const [blockReason, setBlockReason] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  useEffect(() => {
    // Load blocked IPs from localStorage (simulated firewall rules)
    const stored = localStorage.getItem('blocked_ips');
    const ips = stored ? JSON.parse(stored) : getDefaultBlockedIPs();
    setBlockedIPs(ips);
    setLoading(false);
  }, []);

  const getDefaultBlockedIPs = () => {
    return [
      {
        id: '1',
        ip_address: '203.0.113.45',
        reason: 'SSH Brute Force Attack',
        severity: 'critical',
        blocked_date: new Date(Date.now() - 86400000).toISOString(),
        blocked_by: 'Automated Detection',
        threat_indicators: ['Multiple SSH failures', 'Known malware C2'],
        attempts: 247,
        status: 'active',
      },
      {
        id: '2',
        ip_address: '198.51.100.23',
        reason: 'Malware C2 Communication',
        severity: 'critical',
        blocked_date: new Date(Date.now() - 172800000).toISOString(),
        blocked_by: 'Threat Intelligence',
        threat_indicators: ['Emotet C2', 'Lateral movement'],
        attempts: 89,
        status: 'active',
      },
      {
        id: '3',
        ip_address: '192.0.2.100',
        reason: 'DDoS Attack Source',
        severity: 'high',
        blocked_date: new Date(Date.now() - 259200000).toISOString(),
        blocked_by: 'Rate Limiting',
        threat_indicators: ['HTTP Flood', 'SYN Flood'],
        attempts: 1256,
        status: 'active',
      },
      {
        id: '4',
        ip_address: '198.51.100.50',
        reason: 'Phishing Campaign',
        severity: 'high',
        blocked_date: new Date(Date.now() - 604800000).toISOString(),
        blocked_by: 'Email Security',
        threat_indicators: ['Phishing emails', 'Credential harvesting'],
        attempts: 45,
        status: 'active',
      },
      {
        id: '5',
        ip_address: '203.0.113.200',
        reason: 'Port Scanning Activity',
        severity: 'medium',
        blocked_date: new Date(Date.now() - 1209600000).toISOString(),
        blocked_by: 'Intrusion Detection',
        threat_indicators: ['Nmap scan', 'Vulnerability probing'],
        attempts: 523,
        status: 'active',
      },
    ];
  };

  const handleBlockIP = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');
    setSubmitting(true);

    // Validate IP format
    const ipRegex = /^(\d{1,3}\.){3}\d{1,3}$/;
    if (!ipRegex.test(newIP)) {
      setError('Invalid IP address format (e.g., 192.168.1.1)');
      setSubmitting(false);
      return;
    }

    // Check if already blocked
    if (blockedIPs.some((ip) => ip.ip_address === newIP)) {
      setError('This IP is already blocked');
      setSubmitting(false);
      return;
    }

    try {
      // Create new blocked IP entry
      const newBlockedIP = {
        id: String(Date.now()),
        ip_address: newIP,
        reason: blockReason || 'Manual Block',
        severity: 'high',
        blocked_date: new Date().toISOString(),
        blocked_by: 'Admin',
        threat_indicators: ['Manual block'],
        attempts: 0,
        status: 'active',
      };

      // Update state and persist
      const updated = [...blockedIPs, newBlockedIP];
      setBlockedIPs(updated);
      localStorage.setItem('blocked_ips', JSON.stringify(updated));

      setSuccess(`✅ IP ${newIP} has been blocked successfully`);
      setNewIP('');
      setBlockReason('');
      setShowBlockForm(false);

      // Clear success message after 3 seconds
      setTimeout(() => setSuccess(''), 3000);
    } catch (error) {
      setError(`Failed to block IP: ${error.message}`);
    } finally {
      setSubmitting(false);
    }
  };

  const handleUnblockIP = (id, ipAddress) => {
    if (window.confirm(`Are you sure you want to unblock ${ipAddress}?`)) {
      const updated = blockedIPs.filter((ip) => ip.id !== id);
      setBlockedIPs(updated);
      localStorage.setItem('blocked_ips', JSON.stringify(updated));
      setSuccess(`✅ IP ${ipAddress} has been unblocked`);
      setTimeout(() => setSuccess(''), 3000);
    }
  };

  const severityColor = (severity) => {
    switch (severity) {
      case 'critical':
        return 'text-red-400';
      case 'high':
        return 'text-orange-400';
      case 'medium':
        return 'text-yellow-400';
      case 'low':
        return 'text-blue-400';
      default:
        return 'text-gray-400';
    }
  };

  const columns = [
    {
      key: 'ip_address',
      label: 'IP Address',
      render: (val) => <code className="bg-gray-700 px-2 py-1 rounded text-sm font-mono">{val}</code>,
    },
    {
      key: 'reason',
      label: 'Reason',
      render: (val) => <span className="max-w-xs truncate">{val}</span>,
    },
    {
      key: 'severity',
      label: 'Severity',
      render: (val) => {
        const colors = {
          critical: '🔴',
          high: '🟠',
          medium: '🟡',
          low: '🔵',
        };
        return `${colors[val] || '⚪'} ${val.toUpperCase()}`;
      },
    },
    {
      key: 'blocked_date',
      label: 'Blocked Date',
      render: (val) => new Date(val).toLocaleDateString(),
    },
    {
      key: 'blocked_by',
      label: 'Blocked By',
    },
    {
      key: 'attempts',
      label: 'Attempts',
      render: (val) => <span className="font-mono text-sm">{val}</span>,
    },
    {
      key: 'id',
      label: 'Actions',
      render: (val, row) => (
        <button
          onClick={() => handleUnblockIP(val, row.ip_address)}
          className="bg-red-600 hover:bg-red-700 text-white px-3 py-1 rounded text-sm transition"
        >
          🗑️ Unblock
        </button>
      ),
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
              <h1 className="text-3xl font-bold text-white">🚫 Blocked IPs</h1>
              <Button
                variant="primary"
                onClick={() => setShowBlockForm(!showBlockForm)}
              >
                {showBlockForm ? '✖️ Cancel' : '➕ Block IP'}
              </Button>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="bg-red-900 rounded-lg p-4 border border-red-700">
                <div className="text-gray-300 text-sm">Critical Blocks</div>
                <div className="text-3xl font-bold text-white">
                  {blockedIPs.filter((ip) => ip.severity === 'critical').length}
                </div>
              </div>
              <div className="bg-orange-900 rounded-lg p-4 border border-orange-700">
                <div className="text-gray-300 text-sm">High Severity</div>
                <div className="text-3xl font-bold text-white">
                  {blockedIPs.filter((ip) => ip.severity === 'high').length}
                </div>
              </div>
              <div className="bg-blue-900 rounded-lg p-4 border border-blue-700">
                <div className="text-gray-300 text-sm">Total Blocked</div>
                <div className="text-3xl font-bold text-white">{blockedIPs.length}</div>
              </div>
            </div>
          </div>

          {/* Block Form */}
          {showBlockForm && (
            <div className="bg-gray-800 rounded-lg p-6 mb-6 border border-gray-700">
              <h3 className="text-xl font-bold text-white mb-4">🔒 Block New IP Address</h3>

              {error && (
                <div className="bg-red-900 border border-red-700 text-red-100 px-4 py-3 rounded mb-4">
                  {error}
                </div>
              )}

              <form onSubmit={handleBlockIP} className="space-y-4">
                <div>
                  <label className="block text-white font-medium mb-2">
                    IP Address <span className="text-red-500">*</span>
                  </label>
                  <input
                    type="text"
                    value={newIP}
                    onChange={(e) => setNewIP(e.target.value)}
                    placeholder="e.g., 203.0.113.45"
                    className="w-full px-4 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
                    required
                  />
                </div>

                <div>
                  <label className="block text-white font-medium mb-2">
                    Reason (Optional)
                  </label>
                  <input
                    type="text"
                    value={blockReason}
                    onChange={(e) => setBlockReason(e.target.value)}
                    placeholder="e.g., SSH Brute Force Attack"
                    className="w-full px-4 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
                  />
                </div>

                <div className="flex space-x-4">
                  <button
                    type="submit"
                    disabled={submitting}
                    className="flex-1 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white font-medium py-2 px-4 rounded transition"
                  >
                    {submitting ? '⏳ Blocking...' : '✅ Block IP'}
                  </button>
                  <button
                    type="button"
                    onClick={() => setShowBlockForm(false)}
                    className="flex-1 bg-gray-700 hover:bg-gray-600 text-white font-medium py-2 px-4 rounded transition"
                  >
                    Cancel
                  </button>
                </div>
              </form>
            </div>
          )}

          {/* Success Message */}
          {success && (
            <div className="bg-green-900 border border-green-700 text-green-100 px-4 py-3 rounded mb-6">
              {success}
            </div>
          )}

          {/* Table */}
          {loading ? (
            <LoadingSpinner message="Loading blocked IPs..." />
          ) : blockedIPs.length === 0 ? (
            <EmptyState
              icon="🟢"
              title="No Blocked IPs"
              description="No IPs are currently blocked. All systems are accessible."
            />
          ) : (
            <div className="bg-gray-800 rounded-lg overflow-hidden border border-gray-700">
              <Table columns={columns} data={blockedIPs} />
            </div>
          )}

          {/* Info Box */}
          <div className="bg-blue-900 border border-blue-700 text-blue-100 px-4 py-3 rounded mt-6">
            <p className="font-medium mb-2">ℹ️ How IP Blocking Works:</p>
            <ul className="list-disc list-inside space-y-1 text-sm">
              <li>
                <strong>Firewall Rules:</strong> Blocked IPs are added to firewall rules that deny all incoming connections
              </li>
              <li>
                <strong>Automatic Detection:</strong> IPs showing suspicious behavior (brute force, malware) are auto-blocked
              </li>
              <li>
                <strong>WAF Integration:</strong> Cloudflare and AWS WAF rules are updated in real-time
              </li>
              <li>
                <strong>Manual Blocking:</strong> Admins can manually block IPs for specific threats
              </li>
              <li>
                <strong>Whitelist:</strong> Critical IPs can be whitelisted to prevent false positives
              </li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default BlockedIPs;
