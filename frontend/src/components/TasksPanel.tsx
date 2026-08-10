import { useState, useEffect } from 'react';
import { CheckCircle2, Clock } from 'lucide-react';

type Task = {
  id: number;
  title: string;
  course: string | null;
  due_date: string | null;
  priority: string;
  status: string;
};

export default function TasksPanel() {
  const [tasks, setTasks] = useState<Task[]>([]);

  useEffect(() => {
    // In a real app, this fetches from the FastAPI backend
    // fetch('http://localhost:8000/tasks').then(res => res.json()).then(setTasks);
    // For MVP frontend layout demonstration:
    setTasks([
      { id: 1, title: 'Physics Problem Set 3', course: 'Physics', due_date: '2026-08-10', priority: 'high', status: 'pending' },
      { id: 2, title: 'Read Chapter 4', course: 'History', due_date: null, priority: 'medium', status: 'pending' },
    ]);
  }, []);

  return (
    <div className="glass-panel glow-border flex flex-col h-[500px] w-full p-4">
      <div className="flex justify-between items-center mb-4 border-b border-accent-primary/20 pb-2">
        <h2 className="heading-font text-accent-primary">ACTIVE // TASKS</h2>
        <span className="text-xs text-accent-primary/70">{tasks.length} items</span>
      </div>
      
      <div className="flex-1 overflow-y-auto space-y-3 pr-2 scrollbar-thin scrollbar-thumb-accent-primary/20">
        {tasks.map(task => (
          <div key={task.id} className="bg-void/40 border border-accent-primary/20 rounded p-3 hover:border-accent-primary/50 transition-colors group cursor-default">
            <div className="flex justify-between items-start mb-2">
              <span className={`text-sm font-medium ${task.priority === 'high' ? 'text-accent-alert' : 'text-text-primary'}`}>
                {task.title}
              </span>
              <CheckCircle2 size={16} className="text-text-dim group-hover:text-accent-primary transition-colors cursor-pointer" />
            </div>
            <div className="flex items-center gap-3 text-xs text-text-dim">
              {task.course && (
                <span className="bg-accent-secondary/20 text-accent-secondary px-1.5 py-0.5 rounded">
                  {task.course}
                </span>
              )}
              {task.due_date && (
                <span className="flex items-center gap-1">
                  <Clock size={12} />
                  {task.due_date}
                </span>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
