import React, { useEffect, useState } from 'react';
import { useLocation } from 'react-router-dom';
import api from '../services/api';
import KPICard from '../components/dashboard/KPICard';
import AccuracyChart from '../components/dashboard/AccuracyChart';
import MusclePieChart from '../components/dashboard/MusclePieChart';
import RepsBarChart from '../components/dashboard/RepsBarChart';
import Button from '../components/common/Button';

const Dashboard = () => {
  const location = useLocation();
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const fetchStats = async (silent = false) => {
    if (!silent) setLoading(true);
    setRefreshing(true);
    try {
      const res = await api.get('/sessions/weekly-stats');
      setStats(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    fetchStats();
  }, [location.state?.refreshAt]);

  const handleExport = async () => {
    try {
      const response = await api.get('/reports/export', { responseType: 'blob' });
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', 'PhysioGuru_Report.pdf');
      document.body.appendChild(link);
      link.click();
    } catch (error) {
      console.error("Export failed", error);
    }
  };

  if (loading) return <div className="text-white text-center mt-20 font-display">Loading stats...</div>;
  if (!stats) return <div className="text-white text-center mt-20 font-display">No data found.</div>;

  // Prepare Chart Data
  const barData = Object.keys(stats.muscle_focus).map(k => ({ name: k, reps: stats.muscle_focus[k] }));
  const avgAcc = stats.accuracy_trend.reduce((a, b) => a + b.accuracy, 0) / (stats.accuracy_trend.length || 1);

  return (
    <div className="flex flex-col gap-6 animate-fade-in font-display">
      {/* Header */}
      <div className="flex flex-wrap justify-between items-center gap-4">
        <div>
          <h1 className="text-white text-4xl font-black tracking-tight">Weekly Progress Dashboard</h1>
          <p className="text-white/60 text-sm mt-1">Overview of your activity for the last 7 days.</p>
        </div>
        <Button onClick={handleExport} variant="primary" className="h-10 text-sm">
          <span className="material-symbols-outlined text-lg mr-2">download</span> Export Weekly Report
        </Button>
        <Button onClick={() => fetchStats(true)} variant="secondary" className="h-10 text-sm">
          <span className={`material-symbols-outlined text-lg mr-2 ${refreshing ? 'animate-spin' : ''}`}>refresh</span>
          Refresh
        </Button>
      </div>

      {/* KPI Cards - Specific Weekly Labels */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <KPICard 
          title="Weekly Total Reps" 
          value={stats.total_reps} 
          change="Last 7 Days" 
          changeText=""
        />
        <KPICard 
          title="Weekly Avg. Accuracy" 
          value={`${Math.round(avgAcc)}%`} 
          change="Last 7 Days" 
          changeText=""
        />
        <KPICard 
          title="Weekly Duration" 
          value={`${Math.round(stats.total_duration / 60)}m`} 
          change="Last 7 Days" 
          changeText=""
        />
        <KPICard 
          title="Weekly Calories" 
          value={stats.total_calories} 
          change="Last 7 Days" 
          changeText=""
        />
      </div>

      {/* Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div className="lg:col-span-2">
          <AccuracyChart data={stats.accuracy_trend} average={Math.round(avgAcc)} />
        </div>
        <div className="lg:col-span-1">
          <MusclePieChart data={stats.muscle_focus} totalDuration={stats.total_duration} />
        </div>
      </div>

      {/* Bar Chart */}
      <RepsBarChart data={barData} totalReps={stats.total_reps} />
    </div>
  );
};

export default Dashboard;