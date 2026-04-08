import React from 'react';
import { Navigate, Outlet, useLocation } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import Loader from '../common/Loader'; 

const ProtectedRoute = () => {
  const { user, loading } = useAuth();
  const location = useLocation();

  // 1. Show a loading spinner while checking if the token is valid
  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-background-dark">
        <Loader />
      </div>
    );
  }

  // 2. If no user is found (not logged in), redirect to Sign In
  if (!user) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  // 3. If authenticated, render the child routes
  return <Outlet />;
};

export default ProtectedRoute;