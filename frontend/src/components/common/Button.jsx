import React from 'react';

const Button = ({ 
  children, 
  onClick, 
  type = 'button', 
  variant = 'primary', 
  className = '', 
  disabled = false,
  isLoading = false 
}) => {
  
  const baseStyles = "flex min-w-[84px] cursor-pointer items-center justify-center overflow-hidden rounded-lg h-12 px-6 text-base font-bold leading-normal tracking-[0.015em] transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed";
  
  const variants = {
    // Bright Teal background, Dark text (Standard Action)
    primary: "bg-primary text-[#10221e] hover:bg-[#0ddeb0] hover:scale-[1.01]",
    
    // Transparent/Dark background (Secondary Action)
    secondary: "bg-gray-500/10 hover:bg-gray-500/20 text-white",
    
    // Red for destructive actions
    danger: "bg-red-500/10 text-red-500 border border-red-500/50 hover:bg-red-500 hover:text-white",
    
    // Outline for subtle actions
    outline: "bg-transparent border border-white/20 text-white hover:bg-white/5"
  };

  return (
    <button
      type={type}
      onClick={onClick}
      disabled={disabled || isLoading}
      className={`${baseStyles} ${variants[variant]} ${className}`}
    >
      {isLoading ? (
        <span className="material-symbols-outlined animate-spin text-xl mr-2">progress_activity</span>
      ) : null}
      {children}
    </button>
  );
};

export default Button;