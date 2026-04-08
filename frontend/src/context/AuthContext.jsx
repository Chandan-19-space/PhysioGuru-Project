import React, { createContext, useContext, useState, useEffect } from 'react';
import api from '../services/api';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const loadUser = async () => {
      const token = localStorage.getItem('token');
      if (token) {
        try {
          const response = await api.get('/users/me');
          setUser(response.data);
        } catch (err) {
          console.error("Token invalid or expired", err);
          localStorage.removeItem('token');
          setUser(null);
        }
      }
      setLoading(false);
    };
    loadUser();
  }, []);

  const login = async (email, password) => {
    setError(null);
    try {
      const params = new URLSearchParams();
      params.append('username', email); 
      params.append('password', password);

      const response = await api.post('/auth/login', params, {
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
      });
      
      const { access_token } = response.data;
      localStorage.setItem('token', access_token);
      
      const profileResponse = await api.get('/users/me');
      setUser(profileResponse.data);
      return { success: true };
    } catch (err) {
      const msg = err.response?.data?.detail || "Login failed.";
      setError(msg);
      return { success: false, error: msg };
    }
  };

  const signup = async (userData) => {
    setError(null);
    try {
      await api.post('/auth/signup', userData);
      return await login(userData.email, userData.password);
    } catch (err) {
      const msg = err.response?.data?.detail || "Signup failed.";
      setError(msg);
      return { success: false, error: msg };
    }
  };

  const updateProfile = async (updateData) => {
    try {
      const response = await api.put('/users/me', updateData);
      setUser(response.data); // CRITICAL: Updates global state immediately
      return { success: true };
    } catch (err) {
      return { success: false, error: err.response?.data?.detail || "Update failed" };
    }
  };

  const logout = () => {
    localStorage.removeItem('token');
    setUser(null);
  };

  const value = { user, loading, error, login, signup, logout, updateProfile };

  return (
    <AuthContext.Provider value={value}>
      {!loading && children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) throw new Error('useAuth must be used within an AuthProvider');
  return context;
};