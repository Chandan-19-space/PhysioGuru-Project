import React from 'react';
import { Link, useLocation } from 'react-router-dom';

const AuthLayout = ({ children, title }) => {
  const location = useLocation();
  const currentPath = location.pathname;

  return (
    <div className="relative flex min-h-screen w-full flex-col group/design-root overflow-hidden font-display bg-background-dark">
      <div className="flex-1">
        <div className="flex flex-col md:flex-row min-h-screen">
          
          {/* --- Left Pane (Branding) --- */}
          <div className="hidden md:flex flex-col justify-between w-full md:w-1/2 lg:w-2/5 p-8 lg:p-12 bg-[#10221e] text-white relative overflow-hidden">
            <div className="z-10">
              <Link to="/" className="flex items-center gap-3 hover:opacity-80 transition-opacity">
                <span className="material-symbols-outlined text-primary text-3xl">hub</span>
                <h2 className="text-2xl font-bold text-white">PhysioGuru</h2>
              </Link>
            </div>

            <div className="z-10 mb-20">
              <h1 className="text-4xl lg:text-5xl font-bold leading-tight text-white mb-4">
                Your Personal Path to Recovery,
              </h1>
              <p className="text-2xl font-medium text-primary">Powered by AI.</p>
            </div>

            {/* Abstract Background Image from Template */}
            <div className="absolute inset-0 z-0">
              <img
                className="absolute inset-0 h-full w-full object-cover opacity-10"
                src="https://lh3.googleusercontent.com/aida-public/AB6AXuBA93mgYgW3SbCdeQAvn2jGYGO5gBxA_WuZqArQLzjch_GwQSPur2bfUpQX5Iz655q1PR_6p3eo9CuXZ9nmIKe60ZvfiAcps9hyXGmKppIZUARKnX4AbswradNvhPMIkUD4DeUNrZGu4dHrh9r7A6TuaXrtHSLLqGPAgUGibM7ggPdvf5__noZuP_cHLqH4kIlJHeS0duIGoI_eJbi6VjdVZ1qXyu89MDeLwd3mn26vQ0cemjxK6T4RHbMFrWpBp6yRF7AXflrzdW0"
                alt="Abstract background"
              />
            </div>
          </div>

          {/* --- Right Pane (Form Content) --- */}
          <div className="w-full md:w-1/2 lg:w-3/5 flex items-center justify-center p-6 sm:p-8 lg:p-12 bg-background-light dark:bg-background-dark">
            <div className="w-full max-w-md mx-auto">
              
              {/* Navigation Tabs (Sign In / Sign Up) */}
              <div className="pb-3 mb-6">
                <div className="flex border-b border-gray-200 dark:border-white/10 gap-8">
                  <Link 
                    to="/login" 
                    className={`flex flex-col items-center justify-center border-b-[3px] pb-[13px] pt-4 transition-colors ${
                      currentPath === '/login' 
                        ? 'border-b-primary' 
                        : 'border-b-transparent hover:border-white/20'
                    }`}
                  >
                    <p className={`text-sm font-bold leading-normal tracking-[0.015em] ${
                      currentPath === '/login' ? 'text-primary' : 'text-gray-500 dark:text-gray-400'
                    }`}>
                      Sign In
                    </p>
                  </Link>
                  <Link 
                    to="/signup" 
                    className={`flex flex-col items-center justify-center border-b-[3px] pb-[13px] pt-4 transition-colors ${
                      currentPath === '/signup' 
                        ? 'border-b-primary' 
                        : 'border-b-transparent hover:border-white/20'
                    }`}
                  >
                    <p className={`text-sm font-bold leading-normal tracking-[0.015em] ${
                      currentPath === '/signup' ? 'text-primary' : 'text-gray-500 dark:text-gray-400'
                    }`}>
                      Sign Up
                    </p>
                  </Link>
                </div>
              </div>

              {/* Page Title */}
              {title && (
                <h1 className="text-gray-900 dark:text-white tracking-light text-[32px] font-bold leading-tight pt-6 pb-3">
                  {title}
                </h1>
              )}

              {/* Form Children */}
              {children}

            </div>
          </div>

        </div>
      </div>
    </div>
  );
};

export default AuthLayout;