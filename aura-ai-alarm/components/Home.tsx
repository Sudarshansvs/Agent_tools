import React, { useState, useEffect } from 'react';
import { Plus, User, MoreVertical } from 'lucide-react';
import { Alarm } from '../types';
import { AlarmCard } from './AlarmCard';

interface HomeProps {
  alarms: Alarm[];
  onNavigateToAdd: () => void;
  onToggleAlarm: (id: string) => void;
  onTriggerAlarm: (alarm: Alarm) => void;
  onEditAlarm: (alarm: Alarm) => void;
}

export const Home: React.FC<HomeProps> = ({ alarms, onNavigateToAdd, onToggleAlarm, onTriggerAlarm, onEditAlarm }) => {
  console.log('🏠 Home component rendered with:', { alarmsCount: alarms.length, alarms });

  const [currentTime, setCurrentTime] = useState(new Date());

  useEffect(() => {
    console.log('⏱️ Home: Setting up time update interval');
    const timer = setInterval(() => {
      const newTime = new Date();
      setCurrentTime(newTime);
      console.log('🕐 Time updated:', newTime.toLocaleTimeString());
    }, 1000);
    return () => {
      console.log('⏱️ Home: Cleaning up time interval');
      clearInterval(timer);
    };
  }, []);

  const formattedTime = currentTime.toLocaleTimeString('en-US', {
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
    hour12: false,
  });
  
  const period = currentTime.getHours() >= 12 ? 'PM' : 'AM';

  return (
    <div className="flex flex-col h-full relative">
      {/* Header */}
      <header className="px-6 py-6 flex justify-between items-center">
        <div>
          <h2 className="text-xs font-semibold text-slate-400 tracking-widest uppercase mb-1">Current Time</h2>
          <div className="flex items-baseline gap-2">
            <h1 className="text-5xl font-mono font-bold text-white tracking-tight">
              {formattedTime.split(' ')[0]}
            </h1>
            <span className="text-xl font-bold text-indigo-500">{period}</span>
          </div>
        </div>
        <button className="w-10 h-10 rounded-full bg-slate-800 flex items-center justify-center text-slate-400">
          <User size={20} />
        </button>
      </header>

      {/* Alarm List Section */}
      <section className="flex-1 px-4 pb-24 overflow-y-auto no-scrollbar">
        <div className="flex justify-between items-center mb-6 px-2">
          <h3 className="text-lg font-bold text-white">Upcoming Alarms</h3>
          <button className="p-2 text-slate-400">
            <MoreVertical size={20} />
          </button>
        </div>

        <div className="space-y-2">
          {alarms.map(alarm => (
            <AlarmCard 
              key={alarm.id} 
              alarm={alarm} 
              onToggle={onToggleAlarm} 
              onTestRing={onTriggerAlarm}
              onEdit={onEditAlarm}
            />
          ))}
          
          {alarms.length === 0 && (
            <div className="text-center py-20 text-slate-500">
              <p>No alarms set.</p>
              <p className="text-sm">Tap + to add one.</p>
            </div>
          )}
        </div>
      </section>

      {/* Floating Action Button */}
      <div className="absolute bottom-6 left-0 right-0 flex justify-center z-10">
        <button 
          onClick={onNavigateToAdd}
          className="w-16 h-16 bg-gradient-to-tr from-indigo-500 to-violet-500 rounded-2xl shadow-lg shadow-indigo-500/30 flex items-center justify-center text-white transform hover:scale-105 active:scale-95 transition-all"
        >
          <Plus size={32} strokeWidth={2.5} />
        </button>
      </div>
      
      {/* Background Decor */}
      <div className="absolute top-[-10%] right-[-20%] w-[300px] h-[300px] bg-indigo-600/10 rounded-full blur-[80px] pointer-events-none" />
    </div>
  );
};