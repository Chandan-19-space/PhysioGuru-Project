import React from 'react';
import { Link } from 'react-router-dom';
import Button from '../components/common/Button';

const LandingPage = () => {
  return (
    <div className="relative min-h-screen w-full bg-[#10221e] overflow-hidden text-white font-display">
      {/* Background Video */}
      <div className="absolute inset-0 h-full w-full overflow-hidden">
        <video 
          autoPlay 
          muted 
          loop 
          playsInline 
          className="h-full w-full object-cover opacity-60"
        >
          <source src="https://assets.mixkit.co/videos/preview/mixkit-woman-doing-a-stretching-exercise-in-a-park-4654-large.mp4" type="video/mp4" />
        </video>
        <div className="absolute inset-0 bg-[#10221e]/80"></div>
      </div>

      <div className="relative z-10 flex h-full min-h-screen flex-col">
        {/* Header */}
        <header className="container mx-auto flex items-center justify-between border-b border-white/10 px-6 py-6">
          <div className="flex items-center gap-3">
            <span className="material-symbols-outlined text-primary text-3xl">hub</span>
            <h2 className="text-xl font-bold tracking-tight">PhysioGuru</h2>
          </div>
          <div className="flex items-center gap-4">
            <Link to="/login" className="text-sm font-bold text-white/80 hover:text-white transition-colors">
              Sign In
            </Link>
            <Link to="/signup">
              <Button variant="primary" className="h-10 px-6">Get Started</Button>
            </Link>
          </div>
        </header>

        {/* Hero Section */}
        <main className="flex flex-1 flex-col items-center justify-center px-6 py-16 text-center lg:py-24">
          <div className="flex max-w-4xl flex-col items-center gap-8 animate-fade-in">
            <div className="flex flex-col gap-4">
              <h1 className="text-5xl font-black leading-tight tracking-tighter sm:text-6xl md:text-7xl">
                PhysioGuru
              </h1>
              <h2 className="text-xl font-medium text-primary sm:text-2xl">
                Your AI-Powered Virtual Physiotherapy Partner
              </h2>
              <p className="text-lg text-white/70 max-w-2xl mx-auto">
                Recover faster with real-time form correction, personalized adaptive plans, and 24/7 AI guidance.
              </p>
            </div>
            <Link to="/signup">
              <Button variant="primary" className="h-14 px-10 text-lg hover:scale-105 transition-transform shadow-[0_0_20px_rgba(15,240,184,0.3)]">
                Start Your Recovery
              </Button>
            </Link>
          </div>

          {/* Features Grid */}
          <div className="mt-20 w-full max-w-6xl">
            <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
              <FeatureCard 
                icon="accessibility_new" 
                title="Real-time Pose Detection" 
                desc="Our AI tracks your movements to ensure proper form." 
              />
              <FeatureCard 
                icon="task_alt" 
                title="Live Feedback & Counting" 
                desc="Get instant guidance and stay on track with auto-reps." 
              />
              <FeatureCard 
                icon="insights" 
                title="Adaptive Plans" 
                desc="Exercises adapt based on your progress and feedback." 
              />
              <FeatureCard 
                icon="support_agent" 
                title="24/7 AI Chatbot" 
                desc="Ask questions about pain, recovery, or nutrition anytime." 
              />
            </div>
          </div>
        </main>
      </div>
    </div>
  );
};

const FeatureCard = ({ icon, title, desc }) => (
  <div className="flex flex-col gap-4 rounded-xl border border-white/10 bg-white/5 p-6 backdrop-blur-md hover:bg-white/10 transition-colors">
    <span className="material-symbols-outlined text-primary text-4xl">{icon}</span>
    <div className="flex flex-col gap-2 text-left">
      <h3 className="text-lg font-bold leading-tight">{title}</h3>
      <p className="text-sm text-white/70 leading-relaxed">{desc}</p>
    </div>
  </div>
);

export default LandingPage;