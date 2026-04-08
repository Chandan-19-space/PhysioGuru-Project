import React, { useState } from 'react';
import Card from '../common/Card';
import Button from '../common/Button';

const ExerciseCard = ({ name, imageName, onStart }) => {
  const [reps, setReps] = useState(10);
  const [sets, setSets] = useState(3);
  const [imageError, setImageError] = useState(false);

  const incrementReps = () => setReps(prev => Math.min(prev + 5, 50));
  const decrementReps = () => setReps(prev => Math.max(prev - 5, 5));
  const incrementSets = () => setSets(prev => Math.min(prev + 1, 10));
  const decrementSets = () => setSets(prev => Math.max(prev - 1, 1));

  const handleStart = () => {
    onStart(name, reps, sets);
  };

  const imageSrc = `/assets/exercises/${imageName}.png`; // Ensure .png

  return (
    <Card className="flex flex-col h-full overflow-hidden p-0 group border border-white/10 hover:border-primary/50 transition-all duration-300">
      
      <div className="relative h-48 bg-[#10221e] overflow-hidden">
        {!imageError ? (
          <img 
            src={imageSrc} 
            alt={name}
            className="w-full h-full object-cover opacity-80 group-hover:opacity-100 group-hover:scale-105 transition-all duration-500"
            onError={() => setImageError(true)}
          />
        ) : (
          <div className="w-full h-full flex items-center justify-center bg-[#1a2c28]">
            <span className="material-symbols-outlined text-6xl text-white/10">fitness_center</span>
          </div>
        )}
        <div className="absolute inset-0 bg-gradient-to-t from-[#1a2c28] via-transparent to-transparent"></div>
        <div className="absolute bottom-3 left-4 right-4">
          <h3 className="text-white font-bold text-lg leading-tight drop-shadow-md">{name}</h3>
        </div>
      </div>

      <div className="p-5 flex-1 flex flex-col gap-4 bg-[#1a2c28]/50">
        {/* Controls */}
        <div className="flex items-center justify-between gap-4 rounded-lg bg-white/5 px-4 py-3 border border-white/5">
          <p className="text-sm font-bold text-white/80 uppercase tracking-wider">Reps</p>
          <div className="flex items-center gap-3">
            <button onClick={decrementReps} className="flex h-7 w-7 items-center justify-center rounded-full bg-white/10 text-white hover:bg-white/20 transition-colors"><span className="material-symbols-outlined text-sm">remove</span></button>
            <span className="w-6 text-center text-base font-bold text-white">{reps}</span>
            <button onClick={incrementReps} className="flex h-7 w-7 items-center justify-center rounded-full bg-white/10 text-white hover:bg-white/20 transition-colors"><span className="material-symbols-outlined text-sm">add</span></button>
          </div>
        </div>

        <div className="flex items-center justify-between gap-4 rounded-lg bg-white/5 px-4 py-3 border border-white/5">
          <p className="text-sm font-bold text-white/80 uppercase tracking-wider">Sets</p>
          <div className="flex items-center gap-3">
            <button onClick={decrementSets} className="flex h-7 w-7 items-center justify-center rounded-full bg-white/10 text-white hover:bg-white/20 transition-colors"><span className="material-symbols-outlined text-sm">remove</span></button>
            <span className="w-6 text-center text-base font-bold text-white">{sets}</span>
            <button onClick={incrementSets} className="flex h-7 w-7 items-center justify-center rounded-full bg-white/10 text-white hover:bg-white/20 transition-colors"><span className="material-symbols-outlined text-sm">add</span></button>
          </div>
        </div>

        <Button onClick={handleStart} variant="primary" className="w-full mt-2">
          <span className="material-symbols-outlined mr-2">play_circle</span> Start Session
        </Button>
      </div>
    </Card>
  );
};

export default ExerciseCard;