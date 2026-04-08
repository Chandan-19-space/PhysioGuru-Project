import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import AuthLayout from '../components/auth/AuthLayout';
import Input from '../components/common/Input';
import Button from '../components/common/Button';
import api from '../services/api';

const ForgotPassword = () => {
  const [step, setStep] = useState(1);
  const [email, setEmail] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [message, setMessage] = useState({ text: '', type: '' });
  const [isLoading, setIsLoading] = useState(false);
  const navigate = useNavigate();

  const handleVerify = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    try {
      await api.post('/auth/forgot-password/verify-email', { email });
      setStep(2);
      setMessage({ text: "Email verified. Set new password.", type: "success" });
    } catch (err) {
      setMessage({ text: "Email not found.", type: "error" });
    }
    setIsLoading(false);
  };

  const handleReset = async (e) => {
    e.preventDefault();
    if (newPassword !== confirmPassword) return setMessage({ text: "Passwords match error.", type: "error" });
    
    setIsLoading(true);
    try {
      await api.post('/auth/reset-password', { email, new_password: newPassword });
      setMessage({ text: "Success! Redirecting...", type: "success" });
      setTimeout(() => navigate('/login'), 2000);
    } catch (err) {
      setMessage({ text: "Update failed.", type: "error" });
    }
    setIsLoading(false);
  };

  return (
    <AuthLayout title={step === 1 ? "Reset Password" : "Set New Password"}>
      {message.text && (
        <div className={`p-3 rounded-lg text-sm mb-4 flex items-center gap-2 ${message.type === 'error' ? 'bg-red-500/10 text-red-400' : 'bg-green-500/10 text-green-400'}`}>
          <span className="material-symbols-outlined text-lg">{message.type === 'error' ? 'error' : 'check_circle'}</span>
          {message.text}
        </div>
      )}

      {step === 1 ? (
        <form onSubmit={handleVerify} className="space-y-6">
          <Input label="Email Address" type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
          <Button type="submit" isLoading={isLoading} className="w-full h-14">Verify Email</Button>
        </form>
      ) : (
        <form onSubmit={handleReset} className="space-y-6">
          <Input label="New Password" type="password" value={newPassword} onChange={(e) => setNewPassword(e.target.value)} required />
          <Input label="Confirm New Password" type="password" value={confirmPassword} onChange={(e) => setConfirmPassword(e.target.value)} required />
          <Button type="submit" isLoading={isLoading} className="w-full h-14">Update Password</Button>
        </form>
      )}
      
      <div className="mt-6 text-center">
        <Link to="/login" className="text-gray-400 hover:text-white text-sm">Back to Sign In</Link>
      </div>
    </AuthLayout>
  );
};

export default ForgotPassword;