import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';

// Layouts & Guards
import Layout from './components/layout/Layout';
import ProtectedRoute from './components/auth/ProtectedRoute';

// Public Pages
import LandingPage from './pages/LandingPage';
import SignIn from './pages/SignIn';
import SignUp from './pages/SignUp';
import ForgotPassword from './pages/ForgotPassword';

// Protected Pages
import HomePage from './pages/HomePage';
import PlanSession from './pages/PlanSession';
import LiveWorkout from './pages/LiveWorkout';
import Dashboard from './pages/Dashboard';
import AiAssistant from './pages/AiAssistant';
import MyProfile from './pages/MyProfile';

const App = () => {
  return (
    <AuthProvider>
      <Router>
        <Routes>
          {/* --- Public Routes --- */}
          <Route path="/" element={<LandingPage />} />
          <Route path="/login" element={<SignIn />} />
          <Route path="/signup" element={<SignUp />} />
          <Route path="/forgot-password" element={<ForgotPassword />} />

          {/* --- Protected Routes (Require Login) --- */}
          <Route element={<ProtectedRoute />}>
            {/* The Layout component adds the Navbar and consistent padding */}
            <Route element={<Layout />}>
              <Route path="/home" element={<HomePage />} />
              <Route path="/plan" element={<PlanSession />} />
              <Route path="/live" element={<LiveWorkout />} />
              <Route path="/dashboard" element={<Dashboard />} />
              <Route path="/assistant" element={<AiAssistant />} />
              <Route path="/profile" element={<MyProfile />} />
            </Route>
          </Route>

          {/* Catch-all: Redirect unknown paths to Landing */}
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </Router>
    </AuthProvider>
  );
};

export default App;