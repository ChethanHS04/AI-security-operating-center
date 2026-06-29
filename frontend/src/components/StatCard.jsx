// StatCard Component
import React from 'react';

const StatCard = ({ title, value, icon, color = 'red', trend = null, onClick = null }) => {
  const bgColor = {
    red: 'bg-red-900 border-red-700',
    green: 'bg-green-900 border-green-700',
    blue: 'bg-blue-900 border-blue-700',
    yellow: 'bg-yellow-900 border-yellow-700',
    purple: 'bg-purple-900 border-purple-700',
  };

  const textColor = {
    red: 'text-red-200',
    green: 'text-green-200',
    blue: 'text-blue-200',
    yellow: 'text-yellow-200',
    purple: 'text-purple-200',
  };

  return (
    <div
      onClick={onClick}
      className={`${bgColor[color]} border rounded-lg p-6 cursor-pointer hover:opacity-80 transition ${onClick ? 'hover:scale-105' : ''}`}
    >
      <div className="flex justify-between items-start">
        <div>
          <p className="text-gray-300 text-sm">{title}</p>
          <p className={`text-3xl font-bold mt-2 ${textColor[color]}`}>{value}</p>
          {trend && (
            <p className={`text-xs mt-2 ${trend > 0 ? 'text-red-400' : 'text-green-400'}`}>
              {trend > 0 ? '📈' : '📉'} {Math.abs(trend)}% vs last hour
            </p>
          )}
        </div>
        <span className="text-4xl">{icon}</span>
      </div>
    </div>
  );
};

export default StatCard;
