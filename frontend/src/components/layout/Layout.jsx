import React from 'react';
import { Outlet } from 'react-router-dom';
import Navbar from './Navbar';

const Layout = () => {
  return (
    <div className="relative flex min-h-screen w-full flex-col bg-background-dark font-display text-white overflow-x-hidden">
      {/* Top Navigation */}
      <Navbar />

      {/* Main Layout Container */}
      <div className="layout-container flex h-full grow flex-col">
        {/* Content Wrapper - matches padding from templates */}
        <main className="px-4 sm:px-6 md:px-8 lg:px-20 py-5 flex flex-1 justify-center">
          <div className="layout-content-container flex flex-col w-full max-w-[1280px] flex-1">
            <Outlet />
          </div>
        </main>
      </div>
    </div>
  );
};

export default Layout;