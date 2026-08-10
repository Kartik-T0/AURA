import { useState } from 'react';
import { Save } from 'lucide-react';

export default function NoteEditorPanel() {
  const [content, setContent] = useState('# New Note\n\nWrite your thoughts here. Link to others using [[WikiLinks]].');

  return (
    <div className="glass-panel glow-border flex flex-col h-[400px] w-full p-4">
      <div className="flex justify-between items-center mb-4 border-b border-accent-primary/20 pb-2">
        <h2 className="heading-font text-accent-primary">MEMORY // CAPTURE</h2>
        <button className="text-accent-primary hover:text-accent-secondary transition-colors p-1">
          <Save size={18} />
        </button>
      </div>
      
      <div className="flex-1 flex gap-4">
        {/* Editor */}
        <textarea 
          value={content}
          onChange={(e) => setContent(e.target.value)}
          className="flex-1 bg-void/30 border border-accent-primary/20 rounded p-3 text-sm text-text-primary focus:outline-none focus:border-accent-primary/60 transition-colors font-mono resize-none"
        />
        
        {/* Backlinks panel (dummy for now) */}
        <div className="w-1/3 border-l border-accent-primary/20 pl-4 flex flex-col">
          <h3 className="text-xs text-text-dim mb-3 uppercase tracking-wider">Backlinks</h3>
          <div className="flex-1 space-y-2 overflow-y-auto">
            <div className="bg-void/40 p-2 rounded border border-accent-primary/10 text-xs text-text-primary/80">
              [[Physics Concepts]]
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
