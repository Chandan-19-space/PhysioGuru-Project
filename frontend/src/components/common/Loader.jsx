import React from 'react';

const Loader = ({ size = 'medium' }) => {
  const dimensions = size === 'small' ? 'h-5 w-5' : size === 'large' ? 'h-16 w-16' : 'h-10 w-10';
  
  return (
    <div className="flex justify-center items-center">
      <div className={`animate-spin rounded-full border-t-2 border-b-2 border-primary ${dimensions}`}></div>
    </div>
  );
};

export default Loader;