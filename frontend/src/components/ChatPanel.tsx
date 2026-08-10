import { useState, useEffect, useRef } from 'react';
import { motion } from 'framer-motion';
import { Send } from 'lucide-react';

export default function ChatPanel() {
  const [messages, setMessages] = useState<{role: 'user' | 'aura', content: string}[]>([]);
  const [input, setInput] = useState('');
  const [ws, setWs] = useState<WebSocket | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Note: in a real app, URL should be configurable via env
    const hostname = window.location.hostname;
    const socket = new WebSocket(`ws://${hostname}:8000/ws/chat`);
    
    socket.onopen = () => console.log('Connected to AURA Chat');
    
    let currentMessage = '';
    
    socket.onmessage = (event) => {
      const data = JSON.parse(event.data);
      if (data.type === 'chunk') {
        currentMessage += data.text;
        setMessages(prev => {
          const newMsgs = [...prev];
          if (newMsgs.length > 0 && newMsgs[newMsgs.length - 1].role === 'aura' && !newMsgs[newMsgs.length - 1].content.endsWith('▌')) {
             // If last msg is aura but doesn't have cursor, append cursor
             newMsgs[newMsgs.length - 1].content = currentMessage + '▌';
          } else if (newMsgs.length > 0 && newMsgs[newMsgs.length - 1].role === 'aura') {
             // update existing aura message
             newMsgs[newMsgs.length - 1].content = currentMessage + '▌';
          } else {
             // new aura message
             newMsgs.push({ role: 'aura', content: currentMessage + '▌' });
          }
          return newMsgs;
        });
      } else if (data.type === 'end') {
        setMessages(prev => {
          const newMsgs = [...prev];
          if (newMsgs.length > 0 && newMsgs[newMsgs.length - 1].role === 'aura') {
            newMsgs[newMsgs.length - 1].content = currentMessage; // remove cursor
          }
          return newMsgs;
        });
        currentMessage = ''; // reset for next response
      }
    };
    
    setWs(socket);
    return () => socket.close();
  }, []);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSend = () => {
    if (!input.trim() || !ws) return;
    
    setMessages(prev => [...prev, { role: 'user', content: input }]);
    ws.send(JSON.stringify({ message: input }));
    setInput('');
  };

  return (
    <div className="glass-panel glow-border flex flex-col h-[500px] w-full p-4 relative">
      <h2 className="heading-font text-accent-primary mb-4 border-b border-accent-primary/20 pb-2">AURA // COMMS</h2>
      
      <div className="flex-1 overflow-y-auto space-y-4 mb-4 pr-2 scrollbar-thin scrollbar-thumb-accent-primary/20">
        {messages.map((msg, i) => (
          <motion.div 
            initial={{ opacity: 0, x: msg.role === 'user' ? 20 : -20 }}
            animate={{ opacity: 1, x: 0 }}
            key={i} 
            className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div className={`max-w-[80%] rounded-lg p-3 ${
              msg.role === 'user' 
                ? 'bg-accent-primary/10 border border-accent-primary/30 text-text-primary' 
                : 'bg-void/50 border border-text-dim/20 text-text-primary/90'
            }`}>
              {/* Very simple markdown handling, ideally use react-markdown */}
              <div className="text-sm leading-relaxed whitespace-pre-wrap">{msg.content}</div>
            </div>
          </motion.div>
        ))}
        <div ref={messagesEndRef} />
      </div>

      <div className="relative">
        <input 
          type="text" 
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleSend()}
          placeholder="Command override..."
          className="w-full bg-void/50 border border-accent-primary/30 rounded px-4 py-3 text-sm focus:outline-none focus:border-accent-primary transition-colors text-text-primary placeholder:text-text-dim"
        />
        <button 
          onClick={handleSend}
          className="absolute right-2 top-1/2 -translate-y-1/2 p-2 text-accent-primary hover:text-accent-secondary transition-colors"
        >
          <Send size={18} />
        </button>
      </div>
    </div>
  );
}
