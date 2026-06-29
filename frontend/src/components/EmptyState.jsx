// EmptyState Component
import React from 'react';

const EmptyState = ({ icon = '📭', title, description, action = null }) => {
  return (
    <div className="flex flex-col items-center justify-center py-12">
      <div className="text-6xl mb-4">{icon}</div>
      <h3 className="text-xl font-bold text-white mb-2">{title}</h3>
      <p className="text-gray-400 text-center max-w-sm mb-6">{description}</p>
      {action && <div className="flex space-x-3">{action}</div>}
    </div>
  );
};

export default EmptyState;
