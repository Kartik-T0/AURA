import { motion } from 'framer-motion';

type Status = 'idle' | 'listening' | 'thinking' | 'speaking';

export default function CoreWidget({ status = 'idle' }: { status?: Status }) {
  const isThinking = status === 'thinking';
  
  return (
    <div className="relative flex items-center justify-center w-48 h-48 mx-auto mt-8 mb-12">
      {/* Outer Ring */}
      <motion.div
        animate={{ rotate: isThinking ? 360 : 0 }}
        transition={{ duration: 4, repeat: Infinity, ease: "linear" }}
        className="absolute inset-0 rounded-full border-2 border-accent-primary opacity-30 border-dashed"
      />
      
      {/* Middle Ring */}
      <motion.div
        animate={{ 
          scale: [1, 1.05, 1],
          opacity: [0.5, 0.8, 0.5]
        }}
        transition={{ duration: 2, repeat: Infinity, ease: "easeInOut" }}
        className="absolute inset-4 rounded-full border-2 border-accent-secondary opacity-50"
      />
      
      {/* Inner Core */}
      <motion.div
        animate={{
          boxShadow: isThinking 
            ? "0 0 40px 10px rgba(62, 214, 255, 0.8)" 
            : "0 0 20px 5px rgba(62, 214, 255, 0.4)"
        }}
        className="w-20 h-20 bg-accent-primary rounded-full opacity-80 backdrop-blur-md"
      />
      
      {/* Label */}
      <div className="absolute -bottom-8 text-xs text-accent-primary heading-font tracking-widest uppercase">
        {status}
      </div>
    </div>
  );
}
