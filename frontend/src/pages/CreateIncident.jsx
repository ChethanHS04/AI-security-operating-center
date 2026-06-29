// Create Incident Page
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import Button from '../components/Button';
import LoadingSpinner from '../components/LoadingSpinner';

const CreateIncident = () => {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    severity: 'high',
    status: 'open',
    source_ip: '',
    affected_systems: '',
    threat_indicators: '',
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const token = localStorage.getItem('access_token');

      // Validate form
      if (!formData.title.trim()) {
        setError('Title is required');
        setLoading(false);
        return;
      }

      if (!formData.description.trim()) {
        setError('Description is required');
        setLoading(false);
        return;
      }

      // Submit to backend
      const response = await fetch('http://localhost:8000/api/v1/incidents', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify({
          title: formData.title,
          description: formData.description,
          severity: formData.severity,
          status: formData.status,
        }),
      });

      if (response.ok || response.status === 201) {
        const incident = await response.json();
        console.log('✅ Incident created:', incident);
        
        // Show success and redirect
        alert(`✅ Incident "${formData.title}" created successfully!`);
        navigate('/incidents');
      } else {
        const errorData = await response.json().catch(() => ({}));
        setError(errorData.detail || `Failed to create incident (${response.status})`);
      }
    } catch (error) {
      console.error('Error creating incident:', error);
      setError(error.message || 'Failed to create incident');
    } finally {
      setLoading(false);
    }
  };

  const severityOptions = [
    { value: 'low', label: '🔵 Low' },
    { value: 'medium', label: '🟡 Medium' },
    { value: 'high', label: '🟠 High' },
    { value: 'critical', label: '🔴 Critical' },
  ];

  const statusOptions = [
    { value: 'open', label: '🔴 Open' },
    { value: 'in_progress', label: '🟡 In Progress' },
    { value: 'resolved', label: '🟢 Resolved' },
  ];

  return (
    <div className="flex">
      <Sidebar />
      <div className="flex-1 md:ml-64 min-h-screen bg-gray-900">
        <Navbar />
        <div className="p-6 mt-16">
          <div className="max-w-2xl mx-auto">
            {/* Header */}
            <div className="mb-8">
              <button
                onClick={() => navigate('/incidents')}
                className="text-blue-400 hover:text-blue-300 mb-4 flex items-center"
              >
                ← Back to Incidents
              </button>
              <h1 className="text-3xl font-bold text-white">📋 Create New Incident</h1>
              <p className="text-gray-400 mt-2">
                Fill in the details below to create a new security incident
              </p>
            </div>

            {/* Error Message */}
            {error && (
              <div className="bg-red-900 border border-red-700 text-red-100 px-4 py-3 rounded mb-6">
                {error}
              </div>
            )}

            {/* Form */}
            <form onSubmit={handleSubmit} className="bg-gray-800 rounded-lg p-6 space-y-6">
              {/* Title */}
              <div>
                <label className="block text-white font-medium mb-2">
                  Incident Title <span className="text-red-500">*</span>
                </label>
                <input
                  type="text"
                  name="title"
                  value={formData.title}
                  onChange={handleChange}
                  placeholder="e.g., Suspicious SSH Access Detected"
                  className="w-full px-4 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
                  required
                />
              </div>

              {/* Description */}
              <div>
                <label className="block text-white font-medium mb-2">
                  Description <span className="text-red-500">*</span>
                </label>
                <textarea
                  name="description"
                  value={formData.description}
                  onChange={handleChange}
                  placeholder="Describe the incident in detail..."
                  rows="5"
                  className="w-full px-4 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
                  required
                />
              </div>

              {/* Severity */}
              <div>
                <label className="block text-white font-medium mb-2">
                  Severity Level
                </label>
                <select
                  name="severity"
                  value={formData.severity}
                  onChange={handleChange}
                  className="w-full px-4 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
                >
                  {severityOptions.map((option) => (
                    <option key={option.value} value={option.value}>
                      {option.label}
                    </option>
                  ))}
                </select>
              </div>

              {/* Status */}
              <div>
                <label className="block text-white font-medium mb-2">
                  Initial Status
                </label>
                <select
                  name="status"
                  value={formData.status}
                  onChange={handleChange}
                  className="w-full px-4 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
                >
                  {statusOptions.map((option) => (
                    <option key={option.value} value={option.value}>
                      {option.label}
                    </option>
                  ))}
                </select>
              </div>

              {/* Source IP (Optional) */}
              <div>
                <label className="block text-white font-medium mb-2">
                  Source IP Address (Optional)
                </label>
                <input
                  type="text"
                  name="source_ip"
                  value={formData.source_ip}
                  onChange={handleChange}
                  placeholder="e.g., 203.0.113.45"
                  className="w-full px-4 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
                />
              </div>

              {/* Affected Systems (Optional) */}
              <div>
                <label className="block text-white font-medium mb-2">
                  Affected Systems (Optional)
                </label>
                <input
                  type="text"
                  name="affected_systems"
                  value={formData.affected_systems}
                  onChange={handleChange}
                  placeholder="e.g., prod-db-01, web-server-02"
                  className="w-full px-4 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
                />
              </div>

              {/* Buttons */}
              <div className="flex space-x-4 pt-4">
                <button
                  type="submit"
                  disabled={loading}
                  className="flex-1 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white font-medium py-2 px-4 rounded transition"
                >
                  {loading ? '⏳ Creating...' : '✅ Create Incident'}
                </button>
                <button
                  type="button"
                  onClick={() => navigate('/incidents')}
                  className="flex-1 bg-gray-700 hover:bg-gray-600 text-white font-medium py-2 px-4 rounded transition"
                >
                  Cancel
                </button>
              </div>
            </form>

            {/* Help Text */}
            <div className="bg-blue-900 border border-blue-700 text-blue-100 px-4 py-3 rounded mt-6">
              <p className="font-medium mb-2">💡 Tips for Creating Incidents:</p>
              <ul className="list-disc list-inside space-y-1 text-sm">
                <li>Provide a clear, descriptive title</li>
                <li>Include relevant technical details in the description</li>
                <li>Set appropriate severity based on impact</li>
                <li>Include source IP if available for threat tracking</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CreateIncident;
