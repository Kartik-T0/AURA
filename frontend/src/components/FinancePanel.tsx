import { useState, useEffect } from 'react';

type Expense = {
  id: number;
  amount: string;
  category: string;
  description: string;
};

export default function FinancePanel() {
  const [expenses, setExpenses] = useState<Expense[]>([]);

  useEffect(() => {
    const hostname = window.location.hostname;
    fetch(`http://${hostname}:8000/expenses`)
      .then(res => res.json())
      .then(data => setExpenses(data))
      .catch(err => console.error(err));
  }, []);

  const total = expenses.reduce((acc, curr) => acc + parseFloat(curr.amount), 0);

  return (
    <div className="glass-panel glow-border flex flex-col h-[300px] w-full p-4">
      <div className="flex justify-between items-center mb-4 border-b border-green-400/20 pb-2">
        <h2 className="heading-font text-green-400">FINANCE // LOG</h2>
        <span className="text-sm font-mono text-green-300">${total.toFixed(2)}</span>
      </div>
      
      <div className="flex-1 overflow-y-auto space-y-2">
        {expenses.length === 0 ? (
          <p className="text-text-dim text-sm text-center mt-4">No recent expenses.</p>
        ) : (
          expenses.map(exp => (
            <div key={exp.id} className="flex justify-between items-center bg-void/30 p-2 rounded border border-green-400/10">
              <div>
                <p className="text-sm text-text-primary">{exp.description || exp.category}</p>
                <p className="text-xs text-text-dim uppercase tracking-wider">{exp.category}</p>
              </div>
              <p className="text-green-300 font-mono">${parseFloat(exp.amount).toFixed(2)}</p>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
