import React from 'react';

const Select = ({ 
  label, 
  name, 
  value, 
  onChange, 
  options = [], 
  error, 
  disabled = false,
  required = false,
  placeholder = "Select an option"
}) => {
  return (
    <label className="flex flex-col w-full">
      {label && (
        <p className="text-gray-900 dark:text-white text-base font-medium leading-normal pb-2">
          {label} {required && <span className="text-primary">*</span>}
        </p>
      )}
      <div className="relative">
        <select
          id={name}
          name={name}
          value={value}
          onChange={onChange}
          disabled={disabled}
          className={`form-select flex w-full min-w-0 flex-1 resize-none overflow-hidden rounded-lg text-gray-900 dark:text-white focus:outline-0 focus:ring-2 focus:ring-primary/50 border border-gray-300 dark:border-white/20 bg-background-light dark:bg-white/5 focus:border-primary h-14 p-[15px] text-base font-normal leading-normal appearance-none cursor-pointer ${disabled ? 'opacity-60 cursor-not-allowed' : ''} ${error ? 'border-red-500' : ''}`}
        >
          <option value="" disabled className="text-gray-500 bg-background-dark">{placeholder}</option>
          {options.map((opt) => (
            <option key={opt.value} value={opt.value} className="bg-background-light dark:bg-[#1a2c28] text-gray-900 dark:text-white">
              {opt.label}
            </option>
          ))}
        </select>
        {/* Arrow Icon */}
        <div className="pointer-events-none absolute inset-y-0 right-0 flex items-center px-4 text-gray-500 dark:text-white/60">
          <span className="material-symbols-outlined">expand_more</span>
        </div>
      </div>
      {error && <p className="text-red-400 text-sm mt-1">{error}</p>}
    </label>
  );
};

export default Select;