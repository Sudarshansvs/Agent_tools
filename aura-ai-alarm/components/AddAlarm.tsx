import React, { useState, useEffect } from 'react';
import { X, Sparkles, Target, ChevronUp, ChevronDown } from 'lucide-react';
import { Alarm } from '../types';

interface AddAlarmProps {
  onSave: (alarm: Omit<Alarm, 'id'>) => void;
  onCancel: () => void;
  editingAlarm?: Alarm | null;
}

export const AddAlarm: React.FC<AddAlarmProps> = ({ onSave, onCancel, editingAlarm }) => {
  console.log('➕ AddAlarm component rendered:', { editing: !!editingAlarm, editingAlarm });

  const [hour, setHour] = useState(6);
  const [minute, setMinute] = useState(30);
  const [period, setPeriod] = useState<'AM' | 'PM'>('AM');
  const [isAIMode, setIsAIMode] = useState(true);
  const [goal, setGoal] = useState('');
  const [context, setContext] = useState('');

  useEffect(() => {
    if (editingAlarm) {
      console.log('🔄 AddAlarm: Pre-populating form for editing:', editingAlarm.label);
      setHour(editingAlarm.hour);
      setMinute(editingAlarm.minute);
      setPeriod(editingAlarm.period);
      setIsAIMode(editingAlarm.isAIMode);
      setGoal(editingAlarm.goal || '');
      setContext(editingAlarm.context || '');
    } else {
      console.log('🆕 AddAlarm: Setting up for new alarm creation');
    }
  }, [editingAlarm]);

  const handleSave = () => {
    console.log('💾 AddAlarm: Saving alarm with data:', { hour, minute, period, isAIMode, goal, context });
    onSave({
      hour,
      minute,
      period,
      label: goal || 'Alarm',
      days: ['M', 'T', 'W', 'T', 'F'],
      isActive: true,
      isAIMode,
      goal,
      context
    });
  };

  const incrementHour = () => setHour(h => (h === 12 ? 1 : h + 1));
  const decrementHour = () => setHour(h => (h === 1 ? 12 : h - 1));
  const incrementMin = () => setMinute(m => (m === 59 ? 0 : m + 1));
  const decrementMin = () => setMinute(m => (m === 0 ? 59 : m - 1));

  return (
    <div className="flex flex-col h-full bg-slate-900">
      <header className="px-6 py-6 flex justify-between items-center">
        <button 
          onClick={onCancel}
          className="w-10 h-10 flex items-center justify-center rounded-full bg-slate-800 text-slate-400"
        >
          <X size={20} />
        </button>
        <h1 className="text-lg font-bold text-white">{editingAlarm ? 'Edit Alarm' : 'Add Alarm'}</h1>
        <div className="w-10" />
      </header>

      <main className="flex-1 px-6 overflow-y-auto no-scrollbar pb-32">
        {/* Time Picker */}
        <div className="bg-slate-800/50 rounded-3xl p-8 mb-6 border border-slate-700/50">
          <div className="flex justify-center items-center gap-6">
            <div className="flex flex-col items-center gap-2">
              <button onClick={incrementHour} className="p-2 text-slate-500 hover:text-white"><ChevronUp /></button>
              <span className="text-6xl font-light font-mono text-white">{hour.toString().padStart(2, '0')}</span>
              <button onClick={decrementHour} className="p-2 text-slate-500 hover:text-white"><ChevronDown /></button>
            </div>
            <span className="text-4xl text-slate-600 mb-2">:</span>
            <div className="flex flex-col items-center gap-2">
              <button onClick={incrementMin} className="p-2 text-slate-500 hover:text-white"><ChevronUp /></button>
              <span className="text-6xl font-light font-mono text-white">{minute.toString().padStart(2, '0')}</span>
              <button onClick={decrementMin} className="p-2 text-slate-500 hover:text-white"><ChevronDown /></button>
            </div>
            <div className="flex flex-col gap-2 ml-2">
              <button 
                onClick={() => setPeriod('AM')}
                className={`px-3 py-1 rounded-lg text-sm font-bold transition-colors ${period === 'AM' ? 'bg-indigo-500 text-white' : 'bg-slate-700 text-slate-400'}`}
              >
                AM
              </button>
              <button 
                onClick={() => setPeriod('PM')}
                className={`px-3 py-1 rounded-lg text-sm font-bold transition-colors ${period === 'PM' ? 'bg-indigo-500 text-white' : 'bg-slate-700 text-slate-400'}`}
              >
                PM
              </button>
            </div>
          </div>
        </div>

        {/* AI Mode Toggle */}
        <div className="bg-gradient-to-r from-slate-800 to-slate-800/50 p-4 rounded-2xl mb-6 flex items-center justify-between border border-slate-700">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-full bg-violet-500/20 flex items-center justify-center">
              <Sparkles size={20} className="text-violet-400" />
            </div>
            <div>
              <p className="font-semibold text-white">AI Mode</p>
              <p className="text-xs text-slate-400">Smart wake up & motivation</p>
            </div>
          </div>
          <button 
            onClick={() => setIsAIMode(!isAIMode)}
            className={`w-12 h-7 rounded-full transition-colors relative ${isAIMode ? 'bg-violet-500' : 'bg-slate-600'}`}
          >
            <div className={`absolute top-1 w-5 h-5 bg-white rounded-full transition-transform shadow-sm ${isAIMode ? 'left-6' : 'left-1'}`} />
          </button>
        </div>

        {/* Inputs */}
        <div className="space-y-5">
          <div>
            <label className="block text-sm font-medium text-slate-400 mb-2 ml-1">Targeted Goal</label>
            <div className="relative">
              <Target className="absolute left-4 top-4 text-slate-500" size={20} />
              <input 
                type="text"
                value={goal}
                onChange={(e) => setGoal(e.target.value)}
                placeholder="e.g. Morning 5k Run"
                className="w-full pl-12 pr-4 py-4 rounded-2xl bg-slate-800/50 border border-slate-700 text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 transition-all"
              />
            </div>
          </div>

          <div>
            <div className="flex justify-between items-center mb-2 ml-1">
              <label className="block text-sm font-medium text-slate-400">Tell AI context</label>
              <span className="text-[10px] uppercase font-bold text-slate-500 bg-slate-800 px-2 py-0.5 rounded">Optional</span>
            </div>
            <textarea 
              rows={4}
              value={context}
              onChange={(e) => setContext(e.target.value)}
              placeholder="I'm training for a marathon next month and need to stay consistent..."
              className="w-full p-4 rounded-2xl bg-slate-800/50 border border-slate-700 text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 transition-all resize-none"
            />
          </div>
        </div>
      </main>

      {/* Save Button */}
      <div className="absolute bottom-6 left-0 right-0 px-6">
        <button 
          onClick={handleSave}
          className="w-full h-16 bg-indigo-500 hover:bg-indigo-600 text-white rounded-2xl shadow-lg shadow-indigo-500/20 font-bold text-lg flex items-center justify-center gap-2 transition-transform active:scale-95"
        >
          Set Alarm
        </button>
      </div>
    </div>
  );
};