// Settings Page
import React, { useState } from 'react';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import Button from '../components/Button';

const Settings = () => {
  const [settings, setSettings] = useState({
    alertEmail: 'admin@example.com',
    alertThreshold: 7.0,
    anomalyThreshold: 0.75,
    logRetention: 90,
    mfaEnabled: true,
    notificationChannel: 'email',
  });

  const [saved, setSaved] = useState(false);

  const handleChange = (key, value) => {
    setSettings(prev => ({ ...prev, [key]: value }));
    setSaved(false);
  };

  const handleSave = () => {
    setSaved(true);
    setTimeout(() => setSaved(false), 3000);
  };

  return (
    <div className="flex">
      <Sidebar />
      <div className="flex-1 md:ml-64 min-h-screen bg-gray-900">
        <Navbar />
        <div className="p-6 mt-16">
          <h1 className="text-3xl font-bold text-white mb-6">⚙️ Settings</h1>

          {saved && (
            <div className="bg-green-900 border border-green-700 rounded p-4 mb-6 text-green-200">
              ✓ Settings saved successfully!
            </div>
          )}

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {/* Security Settings */}
            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h2 className="text-xl font-bold text-white mb-4">🔐 Security</h2>
              
              <div className="space-y-4">
                <div>
                  <label className="block text-gray-300 text-sm font-semibold mb-2">Alert Email</label>
                  <input
                    type="email"
                    value={settings.alertEmail}
                    onChange={(e) => handleChange('alertEmail', e.target.value)}
                    className="w-full px-4 py-2 bg-gray-700 border border-gray-600 rounded text-white focus:outline-none focus:border-red-500"
                  />
                </div>

                <div>
                  <label className="block text-gray-300 text-sm font-semibold mb-2">
                    MFA Enabled
                  </label>
                  <label className="flex items-center space-x-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={settings.mfaEnabled}
                      onChange={(e) => handleChange('mfaEnabled', e.target.checked)}
                      className="w-4 h-4"
                    />
                    <span className="text-gray-300">Two-Factor Authentication</span>
                  </label>
                </div>
              </div>
            </div>

            {/* Detection Settings */}
            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h2 className="text-xl font-bold text-white mb-4">🎯 Detection</h2>
              
              <div className="space-y-4">
                <div>
                  <label className="block text-gray-300 text-sm font-semibold mb-2">
                    Alert Threshold ({settings.alertThreshold})
                  </label>
                  <input
                    type="range"
                    min="0"
                    max="10"
                    step="0.5"
                    value={settings.alertThreshold}
                    onChange={(e) => handleChange('alertThreshold', parseFloat(e.target.value))}
                    className="w-full"
                  />
                  <p className="text-xs text-gray-400 mt-1">Threat score threshold for alerts</p>
                </div>

                <div>
                  <label className="block text-gray-300 text-sm font-semibold mb-2">
                    Anomaly Threshold ({(settings.anomalyThreshold * 100).toFixed(0)}%)
                  </label>
                  <input
                    type="range"
                    min="0"
                    max="1"
                    step="0.05"
                    value={settings.anomalyThreshold}
                    onChange={(e) => handleChange('anomalyThreshold', parseFloat(e.target.value))}
                    className="w-full"
                  />
                  <p className="text-xs text-gray-400 mt-1">ML model confidence threshold</p>
                </div>
              </div>
            </div>

            {/* Data Settings */}
            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h2 className="text-xl font-bold text-white mb-4">💾 Data</h2>
              
              <div className="space-y-4">
                <div>
                  <label className="block text-gray-300 text-sm font-semibold mb-2">
                    Log Retention (Days)
                  </label>
                  <input
                    type="number"
                    value={settings.logRetention}
                    onChange={(e) => handleChange('logRetention', parseInt(e.target.value))}
                    className="w-full px-4 py-2 bg-gray-700 border border-gray-600 rounded text-white focus:outline-none focus:border-red-500"
                  />
                  <p className="text-xs text-gray-400 mt-1">Days to retain logs</p>
                </div>
              </div>
            </div>

            {/* Notification Settings */}
            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h2 className="text-xl font-bold text-white mb-4">🔔 Notifications</h2>
              
              <div className="space-y-4">
                <div>
                  <label className="block text-gray-300 text-sm font-semibold mb-2">
                    Notification Channel
                  </label>
                  <select
                    value={settings.notificationChannel}
                    onChange={(e) => handleChange('notificationChannel', e.target.value)}
                    className="w-full px-4 py-2 bg-gray-700 border border-gray-600 rounded text-white focus:outline-none focus:border-red-500"
                  >
                    <option value="email">Email</option>
                    <option value="sms">SMS</option>
                    <option value="webhook">Webhook</option>
                    <option value="slack">Slack</option>
                  </select>
                </div>
              </div>
            </div>
          </div>

          <div className="mt-8">
            <Button variant="primary" size="lg" onClick={handleSave}>
              💾 Save Settings
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Settings;
