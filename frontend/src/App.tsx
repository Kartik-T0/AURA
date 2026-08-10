import { useState } from 'react';
import CoreWidget from './components/CoreWidget';
import ChatPanel from './components/ChatPanel';
import TasksPanel from './components/TasksPanel';
import MemoryGraphPanel from './components/MemoryGraphPanel';
import NoteEditorPanel from './components/NoteEditorPanel';
import FlashcardPanel from './components/FlashcardPanel';
import FocusTimerPanel from './components/FocusTimerPanel';
import FinancePanel from './components/FinancePanel';

function App() {
  const [coreStatus, setCoreStatus] = useState<'idle' | 'listening' | 'thinking' | 'speaking'>('idle');
  const [isFocused, setIsFocused] = useState(false);

  return (
    <div className={`min-h-screen p-6 transition-colors duration-1000 ${isFocused ? 'bg-red-950/20' : 'bg-transparent'}`}>
      {/* HUD Header */}
      <header className={`flex justify-between items-center mb-8 border-b pb-4 transition-colors duration-1000 ${isFocused ? 'border-red-500/20' : 'border-accent-primary/20'}`}>
        <div className="flex items-center gap-4">
          <div className={`w-12 h-12 border-2 rounded-full flex items-center justify-center transition-colors duration-1000 ${isFocused ? 'bg-red-500/10 border-red-500' : 'bg-accent-primary/10 border-accent-primary'}`}>
            <div className={`w-6 h-6 rounded-full blur-sm transition-colors duration-1000 ${isFocused ? 'bg-red-500' : 'bg-accent-primary'}`} />
          </div>
          <div>
            <h1 className="heading-font text-2xl text-text-primary tracking-widest uppercase">AURA</h1>
            <div className={`text-xs tracking-widest uppercase transition-colors duration-1000 ${isFocused ? 'text-red-400' : 'text-accent-primary'}`}>
              System Online // {isFocused ? 'Focus Mode' : 'Nominal'}
            </div>
          </div>
        </div>
        
        <div className="text-right text-xs heading-font text-text-dim uppercase tracking-widest">
          <div>User // Admin</div>
          <div>Phase 3 // Modules Active</div>
        </div>
      </header>

      {/* Main HUD Layout */}
      <main className="max-w-7xl mx-auto space-y-6">
        <CoreWidget status={coreStatus} />
        
        {/* Row 1: Core Interaction & Focus */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="md:col-span-2">
            <ChatPanel />
          </div>
          <div className="flex flex-col gap-6">
            <FocusTimerPanel onFocusChange={setIsFocused} />
            <FinancePanel />
          </div>
        </div>
        
        {/* Row 2: Study & Memory */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <MemoryGraphPanel />
          <NoteEditorPanel />
          <FlashcardPanel />
        </div>
        
        {/* Row 3: Management */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <TasksPanel />
        </div>
      </main>
    </div>
  );
}

export default App;
