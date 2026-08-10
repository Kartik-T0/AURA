import { useEffect, useState } from 'react';
import ForceGraph2D from 'react-force-graph-2d';

type GraphData = {
  nodes: { id: string; name: string; val: number }[];
  links: { source: string; target: string }[];
};

export default function MemoryGraphPanel() {
  const [data, setData] = useState<GraphData>({ nodes: [], links: [] });

  useEffect(() => {
    // In MVP, we might fetch this from the backend. 
    // fetch('http://localhost:8000/notes').then(res => res.json()).then(setData);
    
    // Using some dummy data for initial visual layout since backend might be empty
    setData({
      nodes: [
        { id: '1', name: 'Physics Concepts', val: 2 },
        { id: '2', name: 'Quantum Mechanics', val: 1 },
        { id: '3', name: 'Relativity', val: 1 },
        { id: '4', name: 'Math Fundamentals', val: 1.5 }
      ],
      links: [
        { source: '1', target: '2' },
        { source: '1', target: '3' },
        { source: '4', target: '1' }
      ]
    });
  }, []);

  return (
    <div className="glass-panel glow-border flex flex-col h-[400px] w-full p-4 relative overflow-hidden">
      <div className="absolute top-4 left-4 z-10">
        <h2 className="heading-font text-accent-secondary border-b border-accent-secondary/20 pb-2 inline-block">NEURAL // GRAPH</h2>
      </div>
      
      <div className="flex-1 mt-6 -mx-4 -mb-4">
        <ForceGraph2D
          graphData={data}
          width={800} // This should ideally be responsive or ResizeObserver driven
          height={350}
          nodeLabel="name"
          nodeColor={() => '#3ED6FF'} // Accent Primary
          linkColor={() => 'rgba(62, 214, 255, 0.2)'}
          backgroundColor="transparent"
          nodeRelSize={4}
          linkDirectionalParticles={2}
          linkDirectionalParticleSpeed={0.005}
        />
      </div>
    </div>
  );
}
