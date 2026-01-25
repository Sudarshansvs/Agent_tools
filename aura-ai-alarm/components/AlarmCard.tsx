import React from 'react';
import { Alarm, DAYS_OF_WEEK } from '../types';
import { Power, Sparkles, Play, Edit } from 'lucide-react';

interface AlarmCardProps {
  alarm: Alarm;
  onToggle: (id: string) => void;
  onTestRing: (alarm: Alarm) => void;
  onEdit: (alarm: Alarm) => void;
}

export const AlarmCard: React.FC<AlarmCardProps> = ({ alarm, onToggle, onTestRing, onEdit }) => {
  console.log('🔔 AlarmCard rendered for:', alarm.label, { active: alarm.isActive, aiMode: alarm.isAIMode });

  const handleToggle = () => {
    console.log('🔄 AlarmCard: Toggling alarm:', alarm.label);
    onToggle(alarm.id);
  };

  const handleTestRing = () => {
    console.log('🔔 AlarmCard: Test ringing alarm:', alarm.label);
    onTestRing(alarm);
  };

  const handleEdit = () => {
    console.log('✏️ AlarmCard: Editing alarm:', alarm.label);
    onEdit(alarm);
  };
  return (
    <div className={`relative overflow-hidden rounded-3xl p-5 mb-4 transition-all duration-300 border ${alarm.isActive ? 'bg-slate-800 border-slate-700' : 'bg-slate-900 border-slate-800 opacity-60'}`}>
      
      {/* Background Glow for AI Mode */}
      {alarm.isAIMode && alarm.isActive && (
        <div className="absolute -top-10 -right-10 w-32 h-32 bg-violet-500/20 blur-3xl rounded-full pointer-events-none" />
      )}

      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="flex items-baseline gap-2">
            <span className="text-4xl font-mono font-medium text-white">
              {alarm.hour.toString().padStart(2, '0')}:{alarm.minute.toString().padStart(2, '0')}
            </span>
            <span className="text-lg font-medium text-slate-400">{alarm.period}</span>
          </div>
          <div className="flex items-center gap-2 mt-1">
            {alarm.isAIMode && <Sparkles size={14} className="text-violet-400" />}
            <span className={`text-sm font-medium ${alarm.isAIMode ? 'text-violet-300' : 'text-slate-400'}`}>
              {alarm.label}
            </span>
          </div>
        </div>

        <div className="flex flex-col gap-3">
          {/* Toggle Switch */}
          <button 
            onClick={handleToggle}
            className={`w-12 h-7 rounded-full transition-colors relative ${alarm.isActive ? 'bg-indigo-500' : 'bg-slate-700'}`}
          >
            <div className={`absolute top-1 w-5 h-5 bg-white rounded-full transition-transform shadow-sm ${alarm.isActive ? 'left-6' : 'left-1'}`} />
          </button>
        </div>
      </div>

      <div className="flex justify-between items-end border-t border-white/5 pt-4">
        <div className="flex gap-1.5">
          {DAYS_OF_WEEK.map((day, idx) => (
            <span 
              key={idx} 
              className={`w-6 h-6 flex items-center justify-center text-[10px] rounded-full font-bold
                ${alarm.days.includes(day) && alarm.isActive 
                  ? 'bg-slate-100 text-slate-900' 
                  : 'bg-slate-800 text-slate-600'}`}
            >
              {day}
            </span>
          ))}
        </div>
        
        {/* Test Button (Simulation) */}
        <div className="flex gap-2">
          <button 
            onClick={handleEdit}
            className="p-2 bg-slate-800 hover:bg-slate-700 rounded-full text-slate-400 hover:text-white transition-colors"
            title="Edit Alarm"
          >
            <Edit size={16} />
          </button>
          <button 
            onClick={handleTestRing}
            className="p-2 bg-slate-800 hover:bg-slate-700 rounded-full text-slate-400 hover:text-white transition-colors"
            title="Simulate Alarm"
          >
            <Play size={16} />
          </button>
        </div>
      </div>
    </div>
  );
};