import { useState, useCallback } from 'react';

/**
 * Custom hook for making API calls
 * Handles loading state, error handling, and token injection
 */
export const useApi = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  /**
   * Make API request with automatic error handling
   */
  const request = useCallback(async (url, options = {}) => {
    setLoading(true);
    setError(null);

    try {
      const token = localStorage.getItem('access_token');
      
      const headers = {
        'Content-Type': 'application/json',
        ...options.headers,
      };

      if (token) {
        headers['Authorization'] = `Bearer ${token}`;
      }

      const response = await fetch(url, {
        ...options,
        headers,
      });

      // Handle 401 Unauthorized
      if (response.status === 401) {
        localStorage.removeItem('access_token');
        localStorage.removeItem('user');
        window.location.href = '/login';
        throw new Error('Session expired, please login again');
      }

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.message || `API Error: ${response.status}`);
      }

      const data = await response.json();
      return { success: true, data };
    } catch (err) {
      const errorMsg = err.message || 'API request failed';
      setError(errorMsg);
      return { success: false, error: errorMsg };
    } finally {
      setLoading(false);
    }
  }, []);

  /**
   * GET request
   */
  const get = useCallback((url) => {
    return request(url, { method: 'GET' });
  }, [request]);

  /**
   * POST request
   */
  const post = useCallback((url, body) => {
    return request(url, { 
      method: 'POST',
      body: JSON.stringify(body),
    });
  }, [request]);

  /**
   * PUT request
   */
  const put = useCallback((url, body) => {
    return request(url, { 
      method: 'PUT',
      body: JSON.stringify(body),
    });
  }, [request]);

  /**
   * DELETE request
   */
  const del = useCallback((url) => {
    return request(url, { method: 'DELETE' });
  }, [request]);

  /**
   * PATCH request
   */
  const patch = useCallback((url, body) => {
    return request(url, { 
      method: 'PATCH',
      body: JSON.stringify(body),
    });
  }, [request]);

  return {
    loading,
    error,
    request,
    get,
    post,
    put,
    del,
    patch,
  };
};
