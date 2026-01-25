import React, { useEffect, useState } from 'react';
import { Alarm } from '../types';
import { generateMotivationalMessage } from '../services/geminiService';
import { Sparkles, Bell, ArrowRight, Volume2 } from 'lucide-react';

interface AlarmRingingProps {
  alarm: Alarm;
  onDismiss: () => void;
  onSnooze: () => void;
}

export const AlarmRinging: React.FC<AlarmRingingProps> = ({ alarm, onDismiss, onSnooze }) => {
  console.log('🚨 AlarmRinging component rendered for:', alarm.label, { aiMode: alarm.isAIMode });

  const [motivation, setMotivation] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(true);

  const speakMessage = (text: string) => {
    console.log('🔊 Speaking message:', text.substring(0, 50) + '...');
    if ('speechSynthesis' in window && text) {
      const utterance = new SpeechSynthesisUtterance(text);
      utterance.rate = 0.9; // Slightly slower for clarity
      utterance.pitch = 1;
      utterance.volume = 0.8;

      // Try to use a female voice if available
      const voices = speechSynthesis.getVoices();
      const femaleVoice = voices.find(voice => voice.name.toLowerCase().includes('female') || voice.name.toLowerCase().includes('karen') || voice.name.toLowerCase().includes('samantha'));
      if (femaleVoice) {
        console.log('🎤 Using voice:', femaleVoice.name);
        utterance.voice = femaleVoice;
      }

      speechSynthesis.speak(utterance);
    } else {
      console.warn('🔇 Speech synthesis not available');
    }
  };

  useEffect(() => {
    console.log('🎯 AlarmRinging: Starting motivation fetch');
    let mounted = true;

    const fetchMotivation = async () => {
      if (alarm.isAIMode) {
        console.log('🤖 Fetching AI motivation for goal:', alarm.goal);
        const message = await generateMotivationalMessage(
          alarm.goal || '',
          alarm.context || '',
          `${alarm.hour}:${alarm.minute} ${alarm.period}`
        );
        if (mounted) {
          console.log('✅ AI message received:', message.substring(0, 50) + '...');
          setMotivation(message);
          setLoading(false);
          // Speak the message after a short delay
          setTimeout(() => speakMessage(message), 500);
        }
      } else {
        console.log('📝 Using default message (AI mode disabled)');
        const defaultMessage = "Wake up! It's time to start your day.";
        if (mounted) {
          setMotivation(defaultMessage);
          setLoading(false);
          // Speak the default message
          setTimeout(() => speakMessage(defaultMessage), 500);
        }
      }
    };

    fetchMotivation();

    return () => {
      console.log('🧹 AlarmRinging: Cleaning up');
      mounted = false;
    };
  }, [alarm]);

  return (
    <div className="fixed inset-0 bg-slate-950 z-50 flex flex-col items-center justify-center p-6 overflow-hidden">
      
      {/* Background Animated Blobs */}
      <div className="absolute top-1/4 left-1/4 w-72 h-72 bg-violet-600/30 rounded-full blur-[100px] animate-blob mix-blend-screen" />
      <div className="absolute bottom-1/4 right-1/4 w-72 h-72 bg-indigo-600/30 rounded-full blur-[100px] animate-blob animation-delay-2000 mix-blend-screen" />

      {/* Central Content */}
      <div className="relative z-10 flex flex-col items-center w-full max-w-md">
        
        {/* Time Display */}
        <div className="text-center mb-12">
          <h2 className="text-sm font-medium text-slate-400 tracking-[0.2em] uppercase mb-4">Current Time</h2>
          <h1 className="text-8xl font-mono font-bold text-white tracking-tighter">
            {alarm.hour.toString().padStart(2, '0')}:{alarm.minute.toString().padStart(2, '0')}
          </h1>
          <p className="text-violet-400 font-bold mt-2 text-lg">{alarm.period}</p>
        </div>

        {/* Pulsing Orb */}
        <div className="relative mb-12">
          <div className="absolute inset-0 bg-violet-500 rounded-full animate-ping opacity-20 duration-[2000ms]" />
          <div className="relative w-48 h-48 rounded-full bg-gradient-to-br from-indigo-500 to-violet-600 flex items-center justify-center shadow-[0_0_60px_-15px_rgba(139,92,246,0.5)] animate-pulse-slow">
            <div className="absolute inset-0 rounded-full bg-white/10 backdrop-blur-sm" />
            <div className="relative z-10 flex flex-col items-center">
                <Bell size={40} className="text-white mb-2 fill-white/20" />
                <span className="text-white font-bold tracking-widest text-sm">WAKE UP</span>
            </div>
          </div>
        </div>

        {/* AI Message Card */}
        <div className="w-full bg-white/5 backdrop-blur-xl border border-white/10 rounded-3xl p-6 mb-8 transform transition-all duration-700 translate-y-0">
            <div className="flex items-center justify-between mb-3">
                <div className="flex items-center gap-2">
                    <Sparkles size={16} className="text-amber-400 fill-amber-400" />
                    <span className="text-xs font-bold text-amber-400 uppercase tracking-wider">
                        {loading ? 'AI Generating...' : 'Aura AI Motivation'}
                    </span>
                </div>
                {!loading && (
                    <button 
                        onClick={() => speakMessage(motivation)}
                        className="p-2 rounded-full bg-amber-400/20 hover:bg-amber-400/30 transition-colors"
                        title="Listen to message"
                    >
                        <Volume2 size={16} className="text-amber-400" />
                    </button>
                )}
            </div>
            
            {loading ? (
                <div className="space-y-2 animate-pulse">
                    <div className="h-4 bg-white/10 rounded w-3/4"></div>
                    <div className="h-4 bg-white/10 rounded w-1/2"></div>
                </div>
            ) : (
                <p className="text-lg text-slate-100 font-medium leading-relaxed italic">
                    "{motivation}"
                </p>
            )}
        </div>

        {/* Actions */}
        <div className="w-full grid grid-cols-2 gap-4">
            <button 
                onClick={onSnooze}
                className="py-4 rounded-2xl bg-slate-800 text-white font-bold active:scale-95 transition-transform"
            >
                Snooze
            </button>
            <button 
                onClick={onDismiss}
                className="py-4 rounded-2xl bg-white text-slate-900 font-bold flex items-center justify-center gap-2 shadow-lg shadow-white/10 active:scale-95 transition-transform"
            >
                Dismiss <ArrowRight size={20} />
            </button>
        </div>

      </div>
    </div>
  );
};