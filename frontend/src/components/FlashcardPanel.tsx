import { useState, useEffect } from 'react';

type Flashcard = {
  id: number;
  topic: string;
  front: string;
  back: string;
};

export default function FlashcardPanel() {
  const [cards, setCards] = useState<Flashcard[]>([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [isFlipped, setIsFlipped] = useState(false);

  useEffect(() => {
    const hostname = window.location.hostname;
    fetch(`http://${hostname}:8000/flashcards`)
      .then(res => res.json())
      .then(data => setCards(data))
      .catch(err => console.error(err));
  }, []);

  if (cards.length === 0) {
    return (
      <div className="glass-panel glow-border flex flex-col h-[300px] w-full p-4 justify-center items-center">
        <h2 className="heading-font text-accent-secondary mb-2">NEURAL // FLASHCARDS</h2>
        <p className="text-text-dim text-sm">No cards due for review.</p>
      </div>
    );
  }

  const currentCard = cards[currentIndex];

  const handleNext = () => {
    setIsFlipped(false);
    setTimeout(() => {
      setCurrentIndex((prev) => (prev + 1) % cards.length);
    }, 150); // small delay for animation flip
  };

  return (
    <div className="glass-panel glow-border flex flex-col h-[300px] w-full p-4 relative">
      <div className="flex justify-between items-center mb-4 border-b border-accent-secondary/20 pb-2">
        <h2 className="heading-font text-accent-secondary">NEURAL // FLASHCARDS</h2>
        <span className="text-xs text-text-dim">{currentIndex + 1} / {cards.length}</span>
      </div>
      
      <div 
        className="flex-1 flex flex-col items-center justify-center cursor-pointer perspective-1000"
        onClick={() => setIsFlipped(!isFlipped)}
      >
        <div className={`relative w-full h-full text-center transition-transform duration-500 transform-style-3d ${isFlipped ? 'rotate-y-180' : ''}`}>
          
          {/* Front */}
          <div className="absolute w-full h-full backface-hidden flex items-center justify-center p-4 bg-void/30 border border-accent-secondary/30 rounded-lg">
            <p className="text-lg text-text-primary">{currentCard.front}</p>
          </div>
          
          {/* Back */}
          <div className="absolute w-full h-full backface-hidden rotate-y-180 flex flex-col items-center justify-center p-4 bg-accent-secondary/10 border border-accent-secondary/60 rounded-lg">
            <p className="text-lg text-text-primary mb-4">{currentCard.back}</p>
            <div className="flex gap-2 mt-4 absolute bottom-4">
              <button onClick={(e) => { e.stopPropagation(); handleNext(); }} className="px-3 py-1 bg-red-500/20 text-red-300 text-xs rounded hover:bg-red-500/40">Hard</button>
              <button onClick={(e) => { e.stopPropagation(); handleNext(); }} className="px-3 py-1 bg-yellow-500/20 text-yellow-300 text-xs rounded hover:bg-yellow-500/40">Good</button>
              <button onClick={(e) => { e.stopPropagation(); handleNext(); }} className="px-3 py-1 bg-green-500/20 text-green-300 text-xs rounded hover:bg-green-500/40">Easy</button>
            </div>
          </div>
          
        </div>
      </div>
    </div>
  );
}
