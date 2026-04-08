import React from 'react';
import { AreaChart, Area, ResponsiveContainer, Tooltip, XAxis, YAxis, CartesianGrid } from 'recharts';
import Card from '../common/Card';

const AccuracyChart = ({ data, average }) => {
  return (
    <Card className="flex flex-col gap-4">
      {/* Header */}
      <div className="flex flex-col gap-1">
        <p className="text-white text-base font-medium leading-normal">
          Weekly Accuracy Trend
        </p>
        <p className="text-white tracking-light text-[32px] font-bold leading-tight truncate">
          {average}%
        </p>
        <div className="flex gap-1">
          <p className="text-[#9cbab2] text-base font-normal leading-normal">
            Last 7 Days
          </p>
          <p className="text-[#0bda49] text-base font-medium leading-normal">
             (Avg)
          </p>
        </div>
      </div>

      {/* Chart Container - Fixed Height Added Here */}
      <div className="w-full h-[250px]">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart 
            data={data} 
            margin={{ top: 10, right: 0, left: 0, bottom: 0 }}
          >
            <defs>
              <linearGradient id="accuracyGradient" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#0ff0b8" stopOpacity={0.4}/>
                <stop offset="95%" stopColor="#0ff0b8" stopOpacity={0}/>
              </linearGradient>
            </defs>

            <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#ffffff10" />
            
            {/* Hidden Axes to maintain scale without visual clutter */}
            <XAxis dataKey="day" hide={true} />
            <YAxis domain={[0, 100]} hide={true} />

            <Tooltip 
              cursor={{ stroke: '#0ff0b8', strokeWidth: 1, strokeDasharray: '4 4' }}
              contentStyle={{ 
                backgroundColor: '#1a2c28', 
                borderColor: '#0ff0b8', 
                color: '#fff', 
                borderRadius: '8px'
              }}
              itemStyle={{ color: '#0ff0b8' }}
              formatter={(value) => [`${value}%`, 'Accuracy']}
            />

            <Area 
              type="monotone" 
              dataKey="accuracy" 
              stroke="#0ff0b8" 
              strokeWidth={3}
              fill="url(#accuracyGradient)" 
              animationDuration={1500}
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>
      
      {/* Axis Labels */}
      <div className="flex justify-between px-2 pt-2 border-t border-white/5">
        {data && data.map((item, index) => (
          <div key={index} className="flex flex-col items-center w-full">
            <p className="text-[#9cbab2] text-[11px] font-bold uppercase tracking-wider">
              {item.day ? item.day.substring(0, 3) : ''}
            </p>
          </div>
        ))}
      </div>
    </Card>
  );
};

export default AccuracyChart;