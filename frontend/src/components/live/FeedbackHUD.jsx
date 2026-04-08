import React, { useEffect, useState } from 'react';

const FeedbackHUD = ({ feedback, isSessionComplete = false }) => {
  const [lastSpoken, setLastSpoken] = useState('');

  // Text-to-Speech Logic
  useEffect(() => {
    if (isSessionComplete) {
      window.speechSynthesis.cancel();
      return;
    }

    if (!feedback || feedback.length === 0) return;

    const primaryMsg = feedback[0].text;

    if (primaryMsg !== lastSpoken) {
      const utterance = new SpeechSynthesisUtterance(primaryMsg);
      utterance.rate = 1.1; 
      utterance.pitch = 1.0;
      window.speechSynthesis.speak(utterance);
      setLastSpoken(primaryMsg);
    }
  }, [feedback, lastSpoken, isSessionComplete]);

  useEffect(() => {
    return () => {
      window.speechSynthesis.cancel();
    };
  }, []);

  if (!feedback || feedback.length === 0) {
    return (
      <div className="bg-[#10221e]/80 backdrop-blur-md p-4 rounded-xl border border-primary/30 flex items-center gap-3 animate-fade-in shadow-lg">
        <span className="material-symbols-outlined text-primary text-3xl">check_circle</span>
        <div>
          <p className="text-primary font-bold text-lg leading-tight">Good Form</p>
          <p className="text-white/60 text-sm">Keep going!</p>
        </div>
      </div>
    );
  }

  return (
    <div className="flex flex-col gap-2 transition-all duration-300">
      {feedback.map((item, index) => (
        <div 
          key={index}
          className={`
            backdrop-blur-md p-4 rounded-xl border flex items-center gap-3 shadow-lg animate-fade-in
            ${item.severity === 'high' 
              ? 'bg-red-500/20 border-red-500/50 text-white' 
              : 'bg-amber-500/20 border-amber-500/50 text-white'}
          `}
        >
          <span className={`material-symbols-outlined text-3xl ${item.severity === 'high' ? 'text-red-400' : 'text-amber-400'}`}>
            warning
          </span>
          <div>
            <p className="font-bold text-lg leading-tight">{item.text}</p>
            {item.severity === 'high' && <p className="text-xs text-red-300 uppercase tracking-wide font-bold mt-0.5">Correction Needed</p>}
          </div>
        </div>
      ))}
    </div>
  );
};

export default FeedbackHUD;