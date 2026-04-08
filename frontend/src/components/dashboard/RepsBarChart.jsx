import React from 'react';
import { BarChart, Bar, ResponsiveContainer, Cell, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts';
import Card from '../common/Card';

const RepsBarChart = ({ data, totalReps }) => {
  return (
    <Card className="flex flex-col gap-4">
      <div className="flex flex-col gap-1">
        <p className="text-white text-base font-medium leading-normal">
          Weekly Reps by Category
        </p>
        <p className="text-white tracking-light text-[32px] font-bold leading-tight truncate">
          {totalReps} <span className="text-lg text-white/50 font-normal">Total Reps</span>
        </p>
        <div className="flex gap-1">
          <p className="text-[#9cbab2] text-base font-normal leading-normal">
            Last 7 Days
          </p>
          <p className="text-[#0bda49] text-base font-medium leading-normal">
             (Aggregated)
          </p>
        </div>
      </div>

      {/* Fixed Height Container */}
      <div className="w-full h-[250px]">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data} margin={{ top: 10, right: 0, left: -20, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#ffffff10" />
            
            <XAxis 
              dataKey="name" 
              axisLine={false} 
              tickLine={false} 
              tick={{ fill: '#9cbab2', fontSize: 12, fontWeight: 500 }}
              dy={10} 
            />
            
            <YAxis 
              axisLine={false} 
              tickLine={false} 
              tick={{ fill: '#9cbab2', fontSize: 12 }} 
            />

            <Tooltip 
              cursor={{ fill: '#ffffff05' }} 
              contentStyle={{ 
                backgroundColor: '#1a2c28', 
                borderColor: '#0ff0b8', 
                color: '#fff', 
                borderRadius: '8px' 
              }}
              itemStyle={{ color: '#0ff0b8', fontWeight: 'bold' }}
            />

            <Bar 
              dataKey="reps" 
              radius={[4, 4, 0, 0]} 
              barSize={50}
            >
              {data.map((entry, index) => (
                <Cell key={`cell-${index}`} fill="#0ff0b8" />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </Card>
  );
};

export default RepsBarChart;