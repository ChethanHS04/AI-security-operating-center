import { useState, useCallback } from 'react';

/**
 * Custom hook for toast notifications
 * Manages notification queue with auto-dismiss
 */
export const useNotification = () => {
  const [notifications, setNotifications] = useState([]);

  /**
   * Add notification to queue
   */
  const notify = useCallback((message, type = 'info', duration = 3000) => {
    const id = Date.now();
    const notification = { id, message, type };

    setNotifications((prev) => [...prev, notification]);

    if (duration > 0) {
      setTimeout(() => {
        removeNotification(id);
      }, duration);
    }

    return id;
  }, []);

  /**
   * Convenience methods for different notification types
   */
  const success = useCallback((message, duration) => {
    return notify(message, 'success', duration);
  }, [notify]);

  const error = useCallback((message, duration) => {
    return notify(message, 'error', duration);
  }, [notify]);

  const warning = useCallback((message, duration) => {
    return notify(message, 'warning', duration);
  }, [notify]);

  const info = useCallback((message, duration) => {
    return notify(message, 'info', duration);
  }, [notify]);

  /**
   * Remove notification by ID
   */
  const removeNotification = useCallback((id) => {
    setNotifications((prev) => prev.filter((notif) => notif.id !== id));
  }, []);

  /**
   * Clear all notifications
   */
  const clearAll = useCallback(() => {
    setNotifications([]);
  }, []);

  return {
    notifications,
    notify,
    success,
    error,
    warning,
    info,
    removeNotification,
    clearAll,
  };
};
