import React, { useState, useRef, useEffect } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import api from '../services/api';
import { useAuth } from '../context/AuthContext';

const AiAssistant = () => {
  const { user } = useAuth();
  const [messages, setMessages] = useState([
    { 
      role: 'assistant', 
      content: "Hello! I'm PhysioGuru. I can create a personalized **Exercise Plan** for you. Just ask!" 
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [copiedIndex, setCopiedIndex] = useState(null); // Track copied message
  const endRef = useRef(null);

  useEffect(() => endRef.current?.scrollIntoView({ behavior: 'smooth' }), [messages]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;
    
    const userMsg = { role: 'user', content: input };
    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setLoading(true);

    try {
      const res = await api.post('/assistant/chat', { message: userMsg.content });
      setMessages(prev => [...prev, { role: 'assistant', content: res.data.response }]);
      
      // Broader auto-save for plan-like responses.
      const promptText = userMsg.content.toLowerCase();
      const responseText = res.data.response || '';
      const promptHasPlanIntent =
        promptText.includes('plan') ||
        promptText.includes('adaptive') ||
        promptText.includes('weekly routine') ||
        promptText.includes('schedule');
      const hasMarkdownTable = /\|.+\|\n\|[\-\s:|]+\|/m.test(responseText);
      const hasDayMentions = /\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b/i.test(responseText);

      if (promptHasPlanIntent || hasMarkdownTable || hasDayMentions) {
        await api.post('/assistant/save-plan', {
          plan_content: { raw_markdown: responseText }
        });
      }
    } catch (err) {
      setMessages(prev => [...prev, { role: 'assistant', content: "Connection error. Please try again." }]);
    } finally {
      setLoading(false);
    }
  };

  // --- Copy Functionality ---
  const handleCopy = (text, index) => {
    navigator.clipboard.writeText(text);
    setCopiedIndex(index);
    setTimeout(() => setCopiedIndex(null), 2000); // Reset after 2 seconds
  };

  return (
    <div className="flex h-[calc(100vh-140px)] gap-6 overflow-hidden animate-fade-in">
      {/* Chat Container */}
      <div className="flex flex-1 flex-col bg-[#10221e] rounded-xl border border-white/10 overflow-hidden shadow-2xl">
        {/* Header */}
        <div className="p-6 border-b border-white/10 bg-[#1a2c28]">
          <p className="text-white text-2xl font-bold">PhysioGuru Assistant</p>
          <p className="text-gray-400 text-sm">Your personal virtual rehabilitation guide.</p>
        </div>

        {/* Messages Area */}
        <div className="flex-1 overflow-y-auto p-6 space-y-6 scrollbar-thin scrollbar-thumb-gray-700">
          {messages.map((msg, idx) => (
            <div key={idx} className={`flex gap-4 ${msg.role === 'user' ? 'justify-end' : ''}`}>
              
              {/* Avatar AI */}
              {msg.role === 'assistant' && (
                <div className="size-10 rounded-full bg-[#1a2c28] border border-white/10 flex shrink-0 items-center justify-center">
                  <span className="material-symbols-outlined text-primary">smart_toy</span>
                </div>
              )}

              {/* Message Wrapper */}
              <div className={`flex flex-col gap-1 max-w-[85%]`}>
                <p className={`text-[12px] font-medium ${msg.role === 'user' ? 'text-right text-gray-400' : 'text-gray-400'}`}>
                  {msg.role === 'user' ? 'You' : 'PhysioGuru'}
                </p>
                
                {/* The Message Bubble */}
                <div className={`px-5 py-4 rounded-2xl text-sm shadow-md overflow-hidden ${
                  msg.role === 'user' 
                    ? 'bg-primary text-[#10221e] font-medium rounded-tr-none' 
                    : 'bg-[#1a2c28] text-gray-100 rounded-tl-none border border-white/5'
                }`}>
                  
                  <ReactMarkdown 
                    remarkPlugins={[remarkGfm]}
                    components={{
                      table: ({node, ...props}) => (
                        <div className="overflow-x-auto my-4 rounded-lg border border-white/10">
                          <table className="w-full text-left border-collapse" {...props} />
                        </div>
                      ),
                      thead: ({node, ...props}) => <thead className="bg-[#10221e] text-gray-400" {...props} />,
                      th: ({node, ...props}) => <th className="px-4 py-3 font-bold text-xs uppercase tracking-wider border-b border-white/10" {...props} />,
                      tbody: ({node, ...props}) => <tbody className="divide-y divide-white/5" {...props} />,
                      tr: ({node, ...props}) => <tr className="hover:bg-white/5 transition-colors" {...props} />,
                      td: ({node, ...props}) => <td className="px-4 py-3 text-sm text-gray-300 align-top" {...props} />,
                      p: ({node, ...props}) => <p className="mb-2 last:mb-0 leading-relaxed" {...props} />,
                      strong: ({node, ...props}) => <span className={`font-bold ${msg.role === 'user' ? 'text-black' : 'text-white'}`} {...props} />,
                      h3: ({node, ...props}) => <h3 className="text-lg font-bold text-white mt-4 mb-2" {...props} />,
                      ul: ({node, ...props}) => <ul className="list-disc ml-5 space-y-1 my-2 text-gray-300" {...props} />,
                      li: ({node, ...props}) => <li className="pl-1" {...props} />,
                    }}
                  >
                    {msg.content}
                  </ReactMarkdown>
                </div>

                {/* --- COPY BUTTON (Below AI Response) --- */}
                {msg.role === 'assistant' && (
                  <div className="flex items-center gap-2 mt-1 ml-2">
                    <button 
                      onClick={() => handleCopy(msg.content, idx)}
                      className="flex items-center gap-1.5 text-gray-500 hover:text-primary transition-colors group"
                      title="Copy to clipboard"
                    >
                      <span className="material-symbols-outlined text-[18px] group-hover:scale-110 transition-transform">
                        {copiedIndex === idx ? 'check' : 'content_copy'}
                      </span>
                      {copiedIndex === idx && (
                        <span className="text-xs font-medium animate-fade-in text-primary">Copied!</span>
                      )}
                    </button>
                  </div>
                )}
              </div>

              {/* Avatar User */}
              {msg.role === 'user' && (
                <div className="size-10 rounded-full bg-gradient-to-br from-primary to-emerald-600 flex shrink-0 items-center justify-center text-[#10221e] font-bold">
                  {user?.full_name?.charAt(0)}
                </div>
              )}
            </div>
          ))}
          
          {/* Loading Indicator */}
          {loading && (
            <div className="flex gap-4">
               <div className="size-10 rounded-full bg-[#1a2c28] flex items-center justify-center"><span className="material-symbols-outlined text-primary">smart_toy</span></div>
               <div className="bg-[#1a2c28] px-5 py-4 rounded-2xl rounded-tl-none flex gap-2 items-center border border-white/5">
                 <span className="size-2 bg-primary rounded-full animate-bounce"></span>
                 <span className="size-2 bg-primary rounded-full animate-bounce delay-100"></span>
                 <span className="size-2 bg-primary rounded-full animate-bounce delay-200"></span>
               </div>
            </div>
          )}
          <div ref={endRef} />
        </div>

        {/* Input Area */}
        <div className="p-6 border-t border-white/10 bg-[#10221e]">
          <form onSubmit={handleSend} className="relative">
            <input 
              className="w-full bg-[#1a2c28] text-white rounded-xl pl-5 pr-14 py-4 focus:outline-none focus:ring-2 focus:ring-primary/50 border border-white/10 placeholder-gray-500 transition-all shadow-inner"
              placeholder="Ask for an exercise plan..." 
              value={input}
              onChange={(e) => setInput(e.target.value)}
            />
            <button 
              type="submit" 
              disabled={loading || !input.trim()}
              className="absolute right-2 top-1/2 -translate-y-1/2 bg-primary text-[#10221e] p-2.5 rounded-lg hover:bg-[#00c492] disabled:opacity-50 transition-colors shadow-lg shadow-primary/20"
            >
              <span className="material-symbols-outlined text-xl">send</span>
            </button>
          </form>
        </div>
      </div>

      {/* Sidebar (Quick Actions) */}
      <div className="hidden lg:flex w-80 flex-col gap-6">
        <div className="bg-[#1a2c28] rounded-xl p-6 border border-white/10 shadow-lg">
          <h3 className="text-lg font-bold text-white mb-4 flex items-center gap-2">
            Quick Actions
          </h3>
          
          <div className="space-y-3">
            <QuickBtn 
              icon="fitness_center" 
              text="Suggest an exercise" 
              onClick={() => setInput("Suggest a specific exercise for my condition")} 
            />
            <QuickBtn 
              icon="restaurant_menu" 
              text="Ask for nutrition tips" 
              onClick={() => setInput("Give me a nutrition plan for recovery")} 
            />
          </div>

          {/* Generate Adaptive Plan Button */}
          <div className="mt-6">
            <button
              onClick={() => setInput("Generate a personalized adaptive rehab plan for me.")}
              className="w-full bg-primary text-[#10221e] font-bold py-3.5 rounded-lg flex items-center justify-center gap-2 hover:bg-[#00c492] transition-all duration-200 shadow-lg shadow-primary/20 hover:scale-[1.02]"
            >
              <span className="material-symbols-outlined text-xl">auto_awesome</span>
              Generate Adaptive Plan
            </button>
            <p className="text-xs text-gray-400 text-center mt-2 leading-relaxed">
              Ask the assistant to generate a plan for you.
            </p>
          </div>

        </div>
        
        {/* Tip Card */}
        <div className="bg-primary/5 rounded-xl p-6 border border-primary/20">
          <div className="flex gap-3 mb-2">
            <span className="material-symbols-outlined text-primary">lightbulb</span>
            <h4 className="font-bold text-primary">Pro Tip</h4>
          </div>
          <p className="text-sm text-gray-300 leading-relaxed">
            Ask for <strong>"Why It Helps"</strong> to understand how specific movements aid your recovery.
          </p>
        </div>
      </div>
    </div>
  );
};

const QuickBtn = ({ icon, text, onClick }) => (
  <button onClick={onClick} className="w-full flex items-center justify-between p-4 rounded-lg bg-[#10221e] hover:bg-[#152b26] border border-white/5 hover:border-primary/30 transition-all group">
    <div className="flex items-center gap-3">
      <span className="material-symbols-outlined text-gray-400 group-hover:text-primary transition-colors">{icon}</span>
      <span className="text-sm font-medium text-gray-200 group-hover:text-white">{text}</span>
    </div>
    <span className="material-symbols-outlined text-gray-600 group-hover:text-primary text-sm">arrow_forward_ios</span>
  </button>
);

export default AiAssistant;