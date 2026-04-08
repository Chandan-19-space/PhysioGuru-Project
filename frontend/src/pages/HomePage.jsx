import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { Link } from 'react-router-dom';
import Card from '../components/common/Card';
import api from '../services/api';

const HomePage = () => {
  const { user } = useAuth();
  const [latest, setLatest] = useState(null);
  const [loadingLatest, setLoadingLatest] = useState(true);

  const fetchLatestSession = async () => {
    setLoadingLatest(true);
    try {
      const res = await api.get('/sessions/latest');
      setLatest(res.data);
    } catch (err) {
      console.error("Error fetching session:", err);
    } finally {
      setLoadingLatest(false);
    }
  };

  useEffect(() => {
    fetchLatestSession();
  }, []);

  // Helper to pick color based on accuracy score
  const getProgressColor = (score) => {
    if (score >= 90) return 'text-primary bg-primary';
    if (score >= 75) return 'text-emerald-400 bg-emerald-400';
    if (score > 0) return 'text-amber-400 bg-amber-400';
    return 'text-gray-500 bg-gray-600'; // Color for 0% or no data
  };

  return (
    <div className="space-y-8 animate-fade-in">
      {/* Header */}
      <div className="flex flex-col gap-2">
        <h1 className="text-3xl md:text-4xl font-black text-white">Hello, {user?.full_name?.split(' ')[0]}!</h1>
        <p className="text-gray-400">Here's a summary of your recent activity and progress.</p>
        <div>
          <button
            onClick={fetchLatestSession}
            className="mt-2 inline-flex items-center gap-2 rounded-lg border border-white/10 bg-white/5 px-3 py-2 text-xs font-bold text-white/80 hover:bg-white/10"
          >
            <span className={`material-symbols-outlined text-base ${loadingLatest ? 'animate-spin' : ''}`}>refresh</span>
            Refresh latest session
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        
        {/* 1. Last Session Exercises Summary (UPDATED & FIXED) */}
        <Card className="lg:col-span-2">
          <h2 className="text-[22px] font-bold text-white mb-4">Your Last Session Summary</h2>
          
          {latest && latest.exercise_log && latest.exercise_log.length > 0 ? (
            <div className="space-y-2">
              {latest.exercise_log.slice(0, 3).map((ex, index) => {
                
                // --- FIX STARTS HERE ---
                // 1. Attempt to grab the value from different potential keys
                let rawVal = ex.avg_accuracy ?? ex.accuracy ?? ex.score ?? 0;

                // 2. Handle decimals (e.g., convert 0.85 to 85)
                // If value is between 0 and 1, assume it's a decimal percentage
                if (rawVal > 0 && rawVal <= 1) {
                  rawVal = rawVal * 100;
                }

                // 3. Round to a clean integer
                const accuracy = Math.round(rawVal);
                // --- FIX ENDS HERE ---

                const colorClass = getProgressColor(accuracy);
                const icons = ["fitness_center", "airline_stops", "directions_run"];
                const icon = icons[index % icons.length];

                return (
                  <div key={index} className="flex items-center gap-4 px-4 py-3 rounded-lg hover:bg-white/5 transition-colors border border-transparent hover:border-white/5">
                    {/* Icon Box */}
                    <div className="flex items-center justify-center rounded-lg bg-white/10 shrink-0 size-12 text-white">
                      <span className="material-symbols-outlined">{icon}</span>
                    </div>
                    
                    {/* Text Details */}
                    <div className="flex flex-col justify-center flex-grow">
                      <p className="text-base font-medium text-white line-clamp-1">{ex.exercise}</p>
                      <p className="text-sm text-gray-400">Reps: {ex.reps}</p>
                    </div>
                    
                    {/* Progress Bar & Score */}
                    <div className="shrink-0 flex flex-col items-end gap-1">
                      <div className="flex items-center gap-3">
                        {/* Bar */}
                        <div className="w-24 overflow-hidden rounded-full bg-[#10221e] h-2 hidden sm:block border border-white/5">
                          <div 
                            className={`h-full rounded-full transition-all duration-500 ${colorClass.split(' ')[1]}`} 
                            style={{ width: `${accuracy}%` }}
                          ></div>
                        </div>
                        {/* Text Percentage */}
                        <p className={`text-sm font-bold w-10 text-right ${colorClass.split(' ')[0]}`}>
                          {accuracy}%
                        </p>
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          ) : (
            // Empty State
            <div className="text-center py-10 flex flex-col items-center">
              <div className="p-4 bg-white/5 rounded-full mb-4">
                <span className="material-symbols-outlined text-gray-500 text-3xl">history_toggle_off</span>
              </div>
              <p className="text-gray-400 mb-6">No exercise history found yet.</p>
              <Link to="/plan">
                <button className="bg-primary text-[#10221e] px-6 py-2.5 rounded-lg font-bold hover:bg-[#00c492] transition-colors">
                  Start First Session
                </button>
              </Link>
            </div>
          )}
        </Card>

        {/* 2. Weekly KPI Stats */}
        <Card className="lg:col-span-1">
          <h2 className="text-[22px] font-bold text-white mb-4">Quick Stats</h2>
          <div className="space-y-4">
            <KPIItem 
              icon="percent" 
              // Apply same logic to the overall stats if needed
              value={latest ? `${Math.round((latest.avg_accuracy > 0 && latest.avg_accuracy <= 1) ? latest.avg_accuracy * 100 : latest.avg_accuracy)}%` : "0%"} 
              label="Session Accuracy" 
              color="text-emerald-400" 
              bg="bg-emerald-400/20" 
            />
            <KPIItem 
              icon="repeat" 
              value={latest ? latest.total_reps : "0"} 
              label="Total Reps" 
              color="text-primary" 
              bg="bg-primary/20" 
            />
            <KPIItem 
              icon="local_fire_department" 
              value={latest ? `${latest.calories_burned} kcal` : "0 kcal"} 
              label="Calories Burned" 
              color="text-amber-400" 
              bg="bg-amber-400/20" 
            />
          </div>
        </Card>

        {/* 3. Nutrition Suggestions */}
        <Card className="lg:col-span-3">
          <div className="flex flex-wrap justify-between items-center mb-6 gap-4">
            <h2 className="text-[22px] font-bold text-white">Nutrition Suggestions</h2>
            <Link to="/assistant" className="flex items-center gap-2 px-4 py-2 rounded-lg bg-white/5 border border-white/10 text-primary text-sm font-bold hover:bg-white/10 transition-colors">
              <span className="material-symbols-outlined text-base">chat</span> Chat with Dietician
            </Link>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <NutriCard icon="restaurant" title="Post-Workout Meal" desc="Baked Salmon with Brown Rice and Aspargus." />
            <NutriCard icon="water_drop" title="Hydration" desc="Aim to drink at least 8 glasses of water today for joint lubrication." />
            <NutriCard icon="spa" title="Recovery Foods" desc="Incorporate berries and leafy greens to help reduce inflammation." />
          </div>
        </Card>
      </div>
    </div>
  );
};

// Sub-components
const KPIItem = ({ icon, value, label, color, bg }) => (
  <div className="flex items-center gap-4 p-4 bg-[#10221e] rounded-xl border border-white/5">
    <div className={`flex items-center justify-center size-12 rounded-full ${bg} ${color}`}>
      <span className="material-symbols-outlined text-2xl">{icon}</span>
    </div>
    <div>
      <p className={`text-2xl font-bold ${color}`}>{value}</p>
      <p className="text-sm text-gray-400">{label}</p>
    </div>
  </div>
);

const NutriCard = ({ icon, title, desc }) => (
  <div className="flex flex-col gap-3 p-5 rounded-xl bg-[#10221e] border border-white/5 hover:border-primary/20 transition-colors">
    <div className="flex items-center gap-2">
      <span className="material-symbols-outlined text-primary text-xl">{icon}</span>
      <h3 className="font-bold text-white">{title}</h3>
    </div>
    <p className="text-sm text-gray-400 leading-relaxed">{desc}</p>
  </div>
);

export default HomePage;