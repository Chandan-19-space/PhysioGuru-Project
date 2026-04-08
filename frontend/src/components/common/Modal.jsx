import React from 'react';
import Button from './Button';

const Modal = ({ isOpen, title, children, onClose, onConfirm, confirmText = "Confirm" }) => {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-[#10221e]/80 backdrop-blur-sm p-4">
      <div className="bg-[#1a2c28] rounded-xl border border-white/10 shadow-2xl w-full max-w-md p-6 transform transition-all scale-100">
        
        {/* Header */}
        <div className="flex justify-between items-center mb-4 border-b border-white/10 pb-4">
          <h3 className="text-xl font-bold text-white leading-tight">{title}</h3>
          <button onClick={onClose} className="text-gray-400 hover:text-white transition-colors">
            <span className="material-symbols-outlined">close</span>
          </button>
        </div>

        {/* Body */}
        <div className="mb-8 text-gray-300">
          {children}
        </div>

        {/* Footer */}
        <div className="flex justify-end gap-3">
          <Button variant="secondary" onClick={onClose} className="w-auto h-10 px-4">
            Cancel
          </Button>
          {onConfirm && (
            <Button onClick={onConfirm} variant="primary" className="w-auto h-10 px-4">
              {confirmText}
            </Button>
          )}
        </div>
      </div>
    </div>
  );
};

export default Modal;