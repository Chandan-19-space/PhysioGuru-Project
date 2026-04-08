import React from 'react';
import Card from '../common/Card';

const KPICard = ({ 
  title, 
  value, 
  unit, 
  change = "Last 7 Days", 
  changeText = "" 
}) => {
  return (
    <Card className="flex flex-col justify-between gap-2 min-w-[158px] h-full min-h-[140px]">
      {/* Title */}
      <p className="text-black dark:text-white text-base font-medium leading-normal">
        {title}
      </p>
      
      {/* Value & Unit */}
      <div className="flex items-baseline gap-1 mt-1">
        <p className="text-black dark:text-white tracking-light text-3xl font-bold leading-tight truncate">
          {value}
        </p>
        {unit && (
          <span className="text-black/60 dark:text-white/60 text-lg font-medium">
            {unit}
          </span>
        )}
      </div>

      {/* Change / Subtext */}
      <div className="flex items-center gap-1 mt-auto pt-2">
        {/* Logic: If change starts with '+', make it green. Otherwise neutral. */}
        <p className={`text-sm font-medium leading-normal ${
          change && change.toString().startsWith('+') 
            ? 'text-green-500 dark:text-[#0bda49]' 
            : 'text-black/60 dark:text-[#9cbab2]'
        }`}>
          {change}
        </p>
        
        {changeText && (
          <p className="text-black/60 dark:text-[#9cbab2] text-sm font-normal leading-normal">
            {changeText}
          </p>
        )}
      </div>
    </Card>
  );
};

export default KPICard;