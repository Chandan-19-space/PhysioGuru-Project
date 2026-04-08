import React, { useState } from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import AuthLayout from '../components/auth/AuthLayout';
import Input from '../components/common/Input';
import Button from '../components/common/Button';

const SignIn = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const { login } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const from = location.state?.from?.pathname || "/home";

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setError('');
    
    const result = await login(email, password);
    if (result.success) {
      navigate(from, { replace: true });
    } else {
      setError(result.error);
    }
    setIsLoading(false);
  };

  return (
    <AuthLayout title="Welcome Back">
      <form className="space-y-6" onSubmit={handleSubmit}>
        <Input 
          label="Email Address" 
          type="email" 
          value={email} 
          onChange={(e) => setEmail(e.target.value)} 
          placeholder="Enter your email" 
          required 
        />
        
        <div>
          <Input 
            label="Password" 
            type="password" 
            value={password} 
            onChange={(e) => setPassword(e.target.value)} 
            placeholder="Enter your password" 
            required 
          />
          <div className="flex justify-end mt-2">
            <Link to="/forgot-password" className="text-primary text-sm font-normal underline hover:text-white transition-colors">
              Forgot Password?
            </Link>
          </div>
        </div>

        {error && (
          <div className="bg-red-500/10 border border-red-500/50 text-red-400 text-sm p-3 rounded-lg flex items-center gap-2">
            <span className="material-symbols-outlined text-lg">error</span>
            {error}
          </div>
        )}

        <div className="pt-2">
          <Button type="submit" isLoading={isLoading} className="w-full h-14 text-lg">
            Sign In
          </Button>
        </div>

        <p className="text-gray-500 dark:text-gray-400 text-sm font-normal text-center pt-2">
          Don't have an account? <Link to="/signup" className="font-bold text-primary underline hover:text-white transition-colors">Sign Up</Link>
        </p>
      </form>
    </AuthLayout>
  );
};

export default SignIn;