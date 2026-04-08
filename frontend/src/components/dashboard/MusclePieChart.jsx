import React from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer } from 'recharts';
import Card from '../common/Card';

const COLORS = ['#0ff0b8', '#10b981', '#f59e0b', '#3b82f6'];

const MusclePieChart = ({ data = {}, totalDuration = 0 }) => {
  const chartData = Object.keys(data).map((key) => ({
    name: key,
    value: data[key] || 0,
  }));

  const segmentTotal = chartData.reduce((acc, curr) => acc + curr.value, 0);
  const isAllZero = segmentTotal === 0;
  const displayData = isAllZero ? [{ name: 'No Data', value: 1 }] : chartData;
  const displayColors = isAllZero ? ['#283935'] : COLORS;

  return (
    <Card className="flex flex-col justify-between gap-4">
      <div className="flex flex-col gap-2">
        <p className="text-white text-base font-medium leading-normal">
          Weekly Focus Area
        </p>
        <p className="text-[#9cbab2] text-sm font-normal leading-normal">
          Time distribution (Last 7 Days)
        </p>
      </div>

      {/* Fixed Height Container */}
      <div className="w-full h-[250px] relative flex justify-center items-center">
        <div className="w-full h-full absolute">
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie
                data={displayData}
                cx="50%"
                cy="50%"
                innerRadius={60}
                outerRadius={80}
                paddingAngle={isAllZero ? 0 : 5}
                dataKey="value"
                stroke="none"
                startAngle={90}
                endAngle={-270}
              >
                {displayData.map((entry, index) => (
                  <Cell 
                    key={`cell-${index}`} 
                    fill={displayColors[index % displayColors.length]} 
                  />
                ))}
              </Pie>
            </PieChart>
          </ResponsiveContainer>
        </div>
        
        {/* Center Text */}
        <div className="flex flex-col items-center justify-center pointer-events-none z-10">
          <span className="text-white text-3xl font-bold">
            {Math.round(totalDuration / 60)}
          </span>
          <span className="text-[#9cbab2] text-sm">
            total mins
          </span>
        </div>
      </div>

      {/* Legend */}
      <div className="flex flex-wrap justify-center gap-x-4 gap-y-2 pb-2">
        {chartData.map((entry, index) => {
          const percentage = segmentTotal > 0 
            ? Math.round((entry.value / segmentTotal) * 100) 
            : 0;

          return (
            <div key={index} className="flex items-center gap-2">
              <div 
                className="w-3 h-3 rounded-full" 
                style={{ backgroundColor: COLORS[index % COLORS.length] }}
              ></div>
              <span className="text-white/80 text-sm">
                {entry.name} ({percentage}%)
              </span>
            </div>
          );
        })}
      </div>
    </Card>
  );
};

export default MusclePieChart;