import { useState, useEffect, useCallback, useRef } from 'react';

const useSpeech = () => {
  const [isSpeaking, setIsSpeaking] = useState(false);
  const synth = window.speechSynthesis;
  const mountedRef = useRef(true);

  // Cleanup on unmount
  useEffect(() => {
    mountedRef.current = true;
    return () => {
      mountedRef.current = false;
      if (synth) {
        synth.cancel(); // Stop talking if user navigates away
      }
    };
  }, [synth]);

  const speak = useCallback((text) => {
    if (!synth || !text) return;

    // Prevent overlapping speech (Anti-spam)
    if (synth.speaking) {
      return; 
    }

    const utterance = new SpeechSynthesisUtterance(text);
    
    // Configuration for a clearer instructor voice
    utterance.rate = 1.1; // Slightly faster for workout context
    utterance.pitch = 1.0;
    utterance.volume = 1.0;

    // Try to select a high-quality voice
    const voices = synth.getVoices();
    const preferredVoice = voices.find(v => 
      (v.name.includes('Google US English') || 
       v.name.includes('Samantha') || 
       v.lang === 'en-US') && !v.name.includes('Microsoft') // Microsoft voices can sometimes differ
    );
    
    if (preferredVoice) utterance.voice = preferredVoice;

    // Event Handlers
    utterance.onstart = () => {
      if (mountedRef.current) setIsSpeaking(true);
    };
    
    utterance.onend = () => {
      if (mountedRef.current) setIsSpeaking(false);
    };

    utterance.onerror = (e) => {
      console.error("Speech Error:", e);
      if (mountedRef.current) setIsSpeaking(false);
    };

    synth.speak(utterance);
  }, [synth]);

  const cancel = useCallback(() => {
    if (synth) synth.cancel();
  }, [synth]);

  return { speak, cancel, isSpeaking };
};

export default useSpeech;