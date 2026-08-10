import { useState, useEffect } from 'react';
import { Play, Square } from 'lucide-react';

export default function FocusTimerPanel({ onFocusChange }: { onFocusChange: (isFocused: boolean) => void }) {
  const [timeLeft, setTimeLeft] = useState(25 * 60);
  const [isActive, setIsActive] = useState(false);

  useEffect(() => {
    let interval: ReturnType<typeof setInterval>;
    if (isActive && timeLeft > 0) {
      interval = setInterval(() => {
        setTimeLeft((prev) => prev - 1);
      }, 1000);
    } else if (timeLeft === 0) {
      setIsActive(false);
      onFocusChange(false);
    }
    return () => clearInterval(interval);
  }, [isActive, timeLeft, onFocusChange]);

  const toggleTimer = () => {
    const newState = !isActive;
    setIsActive(newState);
    onFocusChange(newState);
  };

  const resetTimer = () => {
    setIsActive(false);
    onFocusChange(false);
    setTimeLeft(25 * 60);
  };

  const minutes = Math.floor(timeLeft / 60);
  const seconds = timeLeft % 60;

  return (
    <div className={`glass-panel glow-border flex flex-col h-[200px] w-full p-4 transition-colors duration-500 ${isActive ? 'border-red-500/50 shadow-[0_0_15px_rgba(239,68,68,0.2)]' : ''}`}>
      <div className="flex justify-between items-center mb-2 border-b border-accent-primary/20 pb-2">
        <h2 className={`heading-font ${isActive ? 'text-red-400' : 'text-accent-primary'}`}>DEEP WORK // PROTOCOL</h2>
      </div>
      
      <div className="flex-1 flex flex-col items-center justify-center">
        <div className={`text-5xl font-mono tracking-widest ${isActive ? 'text-red-400 animate-pulse' : 'text-text-primary'}`}>
          {minutes.toString().padStart(2, '0')}:{seconds.toString().padStart(2, '0')}
        </div>
        
        <div className="flex gap-4 mt-6">
          <button 
            onClick={toggleTimer}
            className={`p-2 rounded-full ${isActive ? 'bg-red-500/20 text-red-400 hover:bg-red-500/30' : 'bg-accent-primary/20 text-accent-primary hover:bg-accent-primary/30'} transition-colors`}
          >
            {isActive ? <Square size={20} /> : <Play size={20} />}
          </button>
        </div>
      </div>
    </div>
  );
}
