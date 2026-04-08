import React from 'react';

const Card = ({ children, className = '', onClick }) => {
  // Styles extracted from "KPI Dashboard Card" in dashboard page.html
  const baseStyle = "rounded-xl border border-gray-200/10 dark:border-white/10 bg-white/5 dark:bg-[#1a2c28]/50 p-6 shadow-sm";
  const hoverStyle = onClick ? "cursor-pointer transition-colors hover:bg-white/10 dark:hover:bg-[#1a2c28]/80" : "";

  return (
    <div onClick={onClick} className={`${baseStyle} ${hoverStyle} ${className}`}>
      {children}
    </div>
  );
};

export default Card;