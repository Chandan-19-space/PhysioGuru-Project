import React from 'react';

const StatsPanel = ({ reps, targetReps, sets, targetSets, stage }) => {
  const progress = Math.min((reps / targetReps) * 100, 100);

  return (
    <div className="flex flex-col gap-3">
      {/* Reps Card */}
      <div className="bg-[#10221e]/80 backdrop-blur-md p-4 rounded-xl border border-white/10 min-w-[140px] shadow-lg">
        <div className="flex justify-between items-end mb-1">
          <span className="text-white/60 text-[10px] font-bold uppercase tracking-wider">Reps</span>
          <span className="text-white/40 text-xs">{reps}/{targetReps}</span>
        </div>
        <div className="text-4xl font-bold text-white tracking-tight flex items-baseline gap-1">
          {reps} <span className="text-lg text-white/30 font-medium">/ {targetReps}</span>
        </div>
        {/* Progress Bar */}
        <div className="h-1.5 w-full bg-white/10 rounded-full mt-3 overflow-hidden">
          <div 
            className="h-full bg-primary transition-all duration-500 rounded-full" 
            style={{ width: `${progress}%` }}
          />
        </div>
      </div>

      {/* Sets Card */}
      <div className="bg-[#10221e]/80 backdrop-blur-md p-4 rounded-xl border border-white/10 min-w-[140px] shadow-lg">
        <span className="text-white/60 text-[10px] font-bold uppercase block mb-1 tracking-wider">Sets</span>
        <div className="text-3xl font-bold text-white flex items-baseline gap-1">
          {sets} <span className="text-lg text-white/30 font-medium">/ {targetSets}</span>
        </div>
      </div>

      {/* Stage Pill */}
      <div className={`
        px-4 py-2 rounded-lg text-center text-xs font-bold border backdrop-blur-md shadow-lg tracking-wide uppercase
        ${stage === 'up' 
          ? 'bg-blue-500/20 border-blue-500/40 text-blue-300' 
          : stage === 'down' 
            ? 'bg-amber-500/20 border-amber-500/40 text-amber-300' 
            : 'bg-white/5 border-white/10 text-white/50'}
      `}>
        {stage === 'up' ? 'Extended' : stage === 'down' ? 'Flexed' : 'Start Pos'}
      </div>
    </div>
  );
};

export default StatsPanel;