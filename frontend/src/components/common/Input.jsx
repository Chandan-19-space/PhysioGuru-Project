import React from 'react';

const Input = ({ 
  label, 
  type = 'text', 
  name, 
  value, 
  onChange, 
  placeholder, 
  error,
  disabled = false,
  required = false,
  className = ''
}) => {
  return (
    <label className={`flex flex-col w-full ${className}`}>
      {label && (
        <p className="text-gray-900 dark:text-white text-base font-medium leading-normal pb-2">
          {label} {required && <span className="text-primary">*</span>}
        </p>
      )}
      <div className="flex w-full flex-1 items-stretch">
        <input
          type={type}
          id={name}
          name={name}
          value={value}
          onChange={onChange}
          disabled={disabled}
          placeholder={placeholder}
          className={`form-input flex w-full min-w-0 flex-1 resize-none overflow-hidden rounded-lg text-gray-900 dark:text-white focus:outline-0 focus:ring-2 focus:ring-primary/50 border border-gray-300 dark:border-white/20 bg-background-light dark:bg-white/5 focus:border-primary h-14 placeholder:text-gray-400 dark:placeholder:text-white/50 p-[15px] text-base font-normal leading-normal transition-all ${disabled ? 'opacity-60 cursor-not-allowed' : ''} ${error ? 'border-red-500 focus:ring-red-500/50' : ''}`}
        />
      </div>
      {error && <p className="text-red-400 text-sm mt-1 flex items-center gap-1"><span className="material-symbols-outlined text-sm">error</span> {error}</p>}
    </label>
  );
};

export default Input;