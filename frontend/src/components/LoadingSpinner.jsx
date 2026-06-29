// LoadingSpinner Component
import React from 'react';

const LoadingSpinner = ({ message = 'Loading...' }) => {
  return (
    <div className="flex flex-col items-center justify-center py-12">
      <div className="animate-spin">
        <div className="w-12 h-12 border-4 border-gray-700 border-t-red-500 rounded-full"></div>
      </div>
      <p className="text-gray-400 mt-4">{message}</p>
    </div>
  );
};

export default LoadingSpinner;
