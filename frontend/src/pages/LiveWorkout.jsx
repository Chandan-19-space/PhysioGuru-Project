import React, { useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import WebcamFeed from '../components/live/WebcamFeed';

const LiveWorkout = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const { exerciseName, targetReps, targetSets } = location.state || {};

  useEffect(() => {
    if (!exerciseName) navigate('/plan');
  }, [exerciseName, navigate]);

  if (!exerciseName) return null;

  return (
    <div className="h-full flex flex-col gap-4 animate-fade-in">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-white">Live Session</h1>
        <div className="px-4 py-1 rounded-full bg-white/10 border border-white/10">
          <span className="text-gray-400 text-sm mr-2">Target:</span>
          <span className="text-primary font-bold text-sm">{exerciseName}</span>
        </div>
      </div>

      <div className="flex-1 min-h-[600px]">
        <WebcamFeed 
          exerciseName={exerciseName}
          targetReps={targetReps}
          targetSets={targetSets}
        />
      </div>
    </div>
  );
};

export default LiveWorkout;