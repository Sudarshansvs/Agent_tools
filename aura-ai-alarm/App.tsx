import React, { useState, useEffect } from 'react';
import { Home } from './components/Home';
import { AddAlarm } from './components/AddAlarm';
import { AlarmRinging } from './components/AlarmRinging';
import { Alarm, ViewState, DAYS_OF_WEEK } from './types';

// Mock Initial Data
const INITIAL_ALARMS: Alarm[] = [
  {
    id: '1',
    hour: 6,
    minute: 45,
    period: 'AM',
    label: 'Six-Pack Gym Workout',
    days: ['M', 'T', 'W', 'T', 'F'],
    isActive: true,
    isAIMode: true,
    goal: 'Get six pack abs',
    context: 'I need to look good for my beach vacation in July.'
  },
  {
    id: '2',
    hour: 8,
    minute: 30,
    period: 'AM',
    label: 'Morning Deep Work',
    days: ['M', 'T', 'W', 'T', 'F'],
    isActive: false,
    isAIMode: false,
    goal: 'Finish coding project',
  }
];

export default function App() {
  console.log('🚀 App component rendered');

  const [view, setView] = useState<ViewState>('HOME');
  const [alarms, setAlarms] = useState<Alarm[]>(INITIAL_ALARMS);
  const [ringingAlarm, setRingingAlarm] = useState<Alarm | null>(null);
  const [editingAlarm, setEditingAlarm] = useState<Alarm | null>(null);

  console.log('📊 App state:', { view, alarmsCount: alarms.length, ringingAlarm, editingAlarm });

  // Automatic alarm checking
  useEffect(() => {
    console.log('⏰ Setting up alarm checking interval');

    const checkAlarms = () => {
      console.log('🔍 Checking alarms...');
      if (view === 'RINGING') {
        console.log('⏸️ Skipping alarm check - already ringing');
        return;
      }

      const now = new Date();
      const currentHour = now.getHours();
      const currentMinute = now.getMinutes();
      const currentDay = DAYS_OF_WEEK[now.getDay()];

      console.log('📅 Current time:', { currentHour, currentMinute, currentDay, fullTime: now.toLocaleTimeString() });

      alarms.forEach(alarm => {
        console.log('🔔 Checking alarm:', alarm.label, { active: alarm.isActive, time: `${alarm.hour}:${alarm.minute} ${alarm.period}`, days: alarm.days });

        if (!alarm.isActive) {
          console.log('🚫 Alarm inactive, skipping');
          return;
        }

        // Convert alarm time to 24-hour format
        let alarmHour24 = alarm.hour;
        if (alarm.period === 'PM' && alarm.hour !== 12) {
          alarmHour24 += 12;
        } else if (alarm.period === 'AM' && alarm.hour === 12) {
          alarmHour24 = 0;
        }

        console.log('⏰ Alarm time (24h):', alarmHour24, alarm.minute, 'vs current:', currentHour, currentMinute);

        // Check if current time matches alarm time and day
        if (currentHour === alarmHour24 &&
            currentMinute === alarm.minute &&
            alarm.days.includes(currentDay)) {

          console.log('🎯 ALARM MATCH! Time and day match for:', alarm.label);

          // Check if we haven't already triggered this alarm recently (prevent multiple triggers)
          const lastTriggered = localStorage.getItem(`alarm_${alarm.id}_last_triggered`);
          const nowTime = now.getTime();

          if (!lastTriggered || (nowTime - parseInt(lastTriggered)) > 60000) { // 1 minute cooldown
            console.log('🚨 TRIGGERING ALARM:', alarm.label);
            localStorage.setItem(`alarm_${alarm.id}_last_triggered`, nowTime.toString());
            triggerAlarm(alarm);
          } else {
            console.log('⏳ Alarm recently triggered, skipping (cooldown active)');
          }
        } else {
          console.log('❌ No match for alarm:', alarm.label);
        }
      });
    };

    // Check immediately and then every 30 seconds
    checkAlarms();
    const interval = setInterval(checkAlarms, 30000);

    return () => clearInterval(interval);
  }, [alarms, view]);

  const handleEditAlarm = (alarm: Alarm) => {
    console.log('✏️ Editing alarm:', alarm.label);
    setEditingAlarm(alarm);
    setView('ADD_ALARM');
  };

  const handleAddAlarm = (newAlarmData: Omit<Alarm, 'id'>) => {
    console.log('➕ Adding/updating alarm:', newAlarmData);

    if (editingAlarm) {
      console.log('🔄 Updating existing alarm:', editingAlarm.label);
      // Update existing alarm
      setAlarms(alarms.map(alarm => 
        alarm.id === editingAlarm.id 
          ? { ...alarm, ...newAlarmData }
          : alarm
      ));
      setEditingAlarm(null);
    } else {
      console.log('🆕 Creating new alarm');
      // Add new alarm
      const newAlarm: Alarm = {
        ...newAlarmData,
        id: Math.random().toString(36).substr(2, 9),
      };
      setAlarms([...alarms, newAlarm]);
    }
    setView('HOME');
  };

  const toggleAlarm = (id: string) => {
    console.log('🔄 Toggling alarm:', id);
    setAlarms(alarms.map(alarm => 
      alarm.id === id ? { ...alarm, isActive: !alarm.isActive } : alarm
    ));
  };

  const triggerAlarm = (alarm: Alarm) => {
    console.log('🚨 TRIGGERING ALARM:', alarm.label, alarm);
    setRingingAlarm(alarm);
    setView('RINGING');

    // Remove snooze alarms after triggering
    if (alarm.id.startsWith('snooze_')) {
      console.log('🗑️ Removing snooze alarm:', alarm.id);
      setAlarms(alarms.filter(a => a.id !== alarm.id));
    }
  };

  const dismissAlarm = () => {
    console.log('✅ Dismissing alarm');
    setRingingAlarm(null);
    setView('HOME');
  };

  const snoozeAlarm = () => {
    console.log('😴 Snoozing alarm');
    if (ringingAlarm) {
      // Create a snooze alarm 9 minutes from now
      const now = new Date();
      now.setMinutes(now.getMinutes() + 9);

      const snoozeAlarm: Alarm = {
        ...ringingAlarm,
        id: `snooze_${Date.now()}`,
        hour: now.getHours() % 12 || 12,
        minute: now.getMinutes(),
        period: now.getHours() >= 12 ? 'PM' : 'AM',
        label: `${ringingAlarm.label} (Snoozed)`,
        days: DAYS_OF_WEEK, // Snooze works for any day
        isActive: true,
      };

      console.log('⏰ Created snooze alarm:', snoozeAlarm);
      setAlarms([...alarms, snoozeAlarm]);
    }
    setRingingAlarm(null);
    setView('HOME');
  };

  return (
    <div className="w-full min-h-screen bg-slate-950 text-slate-100 font-sans flex justify-center">
      {/* Mobile Container Limitation for desktop viewing */}
      <div className="w-full max-w-md min-h-screen bg-slate-950 shadow-2xl overflow-hidden relative border-x border-slate-900">
        
        {view === 'HOME' && (
          <Home 
            alarms={alarms} 
            onNavigateToAdd={() => {
              setEditingAlarm(null);
              setView('ADD_ALARM');
            }} 
            onToggleAlarm={toggleAlarm}
            onTriggerAlarm={triggerAlarm}
            onEditAlarm={handleEditAlarm}
          />
        )}

        {view === 'ADD_ALARM' && (
          <AddAlarm 
            onSave={handleAddAlarm} 
            onCancel={() => {
              setEditingAlarm(null);
              setView('HOME');
            }}
            editingAlarm={editingAlarm}
          />
        )}

        {view === 'RINGING' && ringingAlarm && (
          <AlarmRinging 
            alarm={ringingAlarm} 
            onDismiss={dismissAlarm}
            onSnooze={snoozeAlarm}
          />
        )}

      </div>
    </div>
  );
}