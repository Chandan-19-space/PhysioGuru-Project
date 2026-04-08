import React from 'react';
import { useNavigate } from 'react-router-dom';
import ExerciseCard from '../components/session/ExerciseCard';
import { EXERCISE_LIST } from '../utils/constants';

const PlanSession = () => {
  const navigate = useNavigate();

  const handleStartSession = (exerciseName, reps, sets) => {
    navigate('/live', { state: { exerciseName, targetReps: reps, targetSets: sets } });
  };

  return (
    <div className="flex flex-col gap-8 animate-fade-in">
      <div className="flex justify-between items-baseline">
        <h1 className="text-4xl font-black text-white tracking-tight">Plan Your Session</h1>
      </div>

      <div className="grid grid-cols-1 gap-8 lg:grid-cols-3">
        {/* Main Grid */}
        <div className="lg:col-span-3">
          <div className="rounded-xl border border-white/10 bg-white/5 p-1">
            <h2 className="text-[22px] font-bold text-white px-4 pb-3 pt-5">Select Exercises</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 p-4">
              {EXERCISE_LIST.map((ex, index) => (
                <ExerciseCard 
                  key={index}
                  name={ex.name}
                  imageName={ex.image}
                  onStart={handleStartSession}
                />
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PlanSession;