import { useState, useEffect, useRef } from 'react';
import { motion } from 'framer-motion';
import { Send, Paperclip, X, Loader2 } from 'lucide-react';

export default function ChatPanel() {
  const [messages, setMessages] = useState<{role: 'user' | 'aura' | 'system', content: string}[]>([]);
  const [input, setInput] = useState('');
  const [isConnected, setIsConnected] = useState(false);
  const [isThinking, setIsThinking] = useState(false);
  const wsRef = useRef<WebSocket | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  
  const [selectedFileUri, setSelectedFileUri] = useState<string | null>(null);
  const [selectedFileName, setSelectedFileName] = useState<string | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const fileInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    let socket: WebSocket | null = null;
    let reconnectTimeout: ReturnType<typeof setTimeout> | null = null;
    let isComponentMounted = true;

    const connect = () => {
      if (!isComponentMounted) return;
      const hostname = window.location.hostname;
      socket = new WebSocket(`ws://${hostname}:8000/ws/chat`);
      wsRef.current = socket;
      
      socket.onopen = () => {
        console.log('Connected to AURA Chat');
        setIsConnected(true);
      };
      
      let currentMessage = '';
      
      socket.onmessage = (event) => {
        const data = JSON.parse(event.data);
        if (data.type === 'chunk') {
          setIsThinking(false);
          currentMessage += data.text;
          setMessages(prev => {
            const newMsgs = [...prev];
            if (newMsgs.length > 0 && newMsgs[newMsgs.length - 1].role === 'aura') {
              newMsgs[newMsgs.length - 1] = { role: 'aura', content: currentMessage };
            } else {
              newMsgs.push({ role: 'aura', content: currentMessage });
            }
            return newMsgs;
          });
        } else if (data.type === 'end') {
          setIsThinking(false);
          currentMessage = '';
        }
      };
      
      socket.onclose = () => {
        console.log('AURA Chat disconnected, reconnecting in 2s...');
        setIsConnected(false);
        setIsThinking(false);
        wsRef.current = null;
        if (isComponentMounted) {
          reconnectTimeout = setTimeout(connect, 2000);
        }
      };

      socket.onerror = (err) => {
        console.error('WebSocket Error:', err);
      };
    };

    connect();

    return () => {
      isComponentMounted = false;
      if (socket) socket.close();
      if (reconnectTimeout) clearTimeout(reconnectTimeout);
    };
  }, []);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isThinking]);

  const handleSend = () => {
    const socket = wsRef.current;
    if ((!input.trim() && !selectedFileUri) || !socket || socket.readyState !== WebSocket.OPEN) {
      return;
    }
    
    const displayMsg = input || `[Attached File: ${selectedFileName}]`;
    setMessages(prev => [...prev, { role: 'user', content: displayMsg }]);
    setIsThinking(true);
    
    socket.send(JSON.stringify({ 
      message: input,
      file_uri: selectedFileUri 
    }));
    
    setInput('');
    setSelectedFileUri(null);
    setSelectedFileName(null);
  };

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    setIsUploading(true);
    const formData = new FormData();
    formData.append('file', file);

    try {
      const hostname = window.location.hostname;
      const res = await fetch(`http://${hostname}:8000/upload`, {
        method: 'POST',
        body: formData,
      });
      const data = await res.json();
      setSelectedFileUri(data.file_uri);
      setSelectedFileName(data.filename);
      setMessages(prev => [...prev, { role: 'system', content: `File uploaded to AURA memory: ${data.filename}` }]);
    } catch (err) {
      console.error(err);
      setMessages(prev => [...prev, { role: 'system', content: `File upload failed.` }]);
    } finally {
      setIsUploading(false);
      if (fileInputRef.current) fileInputRef.current.value = '';
    }
  };

  return (
    <div className="glass-panel glow-border flex flex-col h-[500px] w-full p-4 relative">
      <div className="flex justify-between items-center mb-4 border-b border-accent-primary/20 pb-2">
        <h2 className="heading-font text-accent-primary">AURA // COMMS</h2>
        <div className="flex items-center gap-2 text-xs">
          <span className={`w-2 h-2 rounded-full ${isConnected ? 'bg-green-400 animate-pulse' : 'bg-red-400'}`}></span>
          <span className="text-text-dim uppercase tracking-wider">{isConnected ? 'ONLINE' : 'CONNECTING...'}</span>
        </div>
      </div>
      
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
                : msg.role === 'system'
                ? 'bg-transparent border border-text-dim/20 text-text-dim italic text-xs'
                : 'bg-void/50 border border-text-dim/20 text-text-primary/90'
            }`}>
              <div className="text-sm leading-relaxed whitespace-pre-wrap">{msg.content}</div>
            </div>
          </motion.div>
        ))}
        {isThinking && (
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            className="flex justify-start"
          >
            <div className="bg-void/50 border border-accent-primary/30 rounded-lg p-3 flex items-center gap-2 text-xs text-accent-primary">
              <Loader2 size={14} className="animate-spin" />
              <span className="tracking-widest uppercase animate-pulse">AURA is computing response...</span>
            </div>
          </motion.div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <div className="flex flex-col gap-2">
        {/* File Indicator Pill */}
        {selectedFileName && (
          <div className="flex items-center gap-2 self-start bg-accent-secondary/20 text-accent-secondary border border-accent-secondary/40 px-3 py-1 rounded-full text-xs">
            <Paperclip size={12} />
            <span className="truncate max-w-[200px]">{selectedFileName}</span>
            <button onClick={() => { setSelectedFileName(null); setSelectedFileUri(null); }} className="hover:text-red-400">
              <X size={12} />
            </button>
          </div>
        )}
        
        <div className="relative flex items-center gap-2">
          {/* Hidden File Input */}
          <input 
            type="file" 
            ref={fileInputRef} 
            onChange={handleFileUpload} 
            className="hidden" 
          />
          
          <button 
            onClick={() => fileInputRef.current?.click()}
            disabled={isUploading}
            className={`p-2 rounded hover:bg-void/50 transition-colors ${isUploading ? 'text-text-dim' : 'text-accent-secondary'}`}
          >
            {isUploading ? <Loader2 size={18} className="animate-spin" /> : <Paperclip size={18} />}
          </button>

          <div className="relative flex-1">
            <input 
              type="text" 
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSend()}
              placeholder="Command override..."
              className="w-full bg-void/50 border border-accent-primary/30 rounded px-4 py-3 pr-10 text-sm focus:outline-none focus:border-accent-primary transition-colors text-text-primary placeholder:text-text-dim"
            />
            <button 
              onClick={handleSend}
              className="absolute right-2 top-1/2 -translate-y-1/2 p-2 text-accent-primary hover:text-accent-secondary transition-colors"
            >
              <Send size={18} />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
