// import React, { useRef, useState, useEffect } from 'react';
// import Webcam from 'react-webcam';
// import { useAuth } from '../../context/AuthContext';
// // Note: CanvasOverlay is NOT imported because backend handles drawing now
// import FeedbackHUD from './FeedbackHUD';
// import StatsPanel from './StatsPanel';
// import Button from '../common/Button';
// import { useNavigate } from 'react-router-dom';

// const WebcamFeed = ({ exerciseName, targetReps, targetSets }) => {
//   const webcamRef = useRef(null);
//   const { user } = useAuth();
//   const navigate = useNavigate();
  
//   const [ws, setWs] = useState(null);
//   const [isCameraOn, setIsCameraOn] = useState(true);
//   const [isConnected, setIsConnected] = useState(false);
  
//   // Holds the processed image from Backend
//   const [serverFrame, setServerFrame] = useState(null);

//   const [sessionData, setSessionData] = useState({
//     reps: 0,
//     sets: 0,
//     stage: 'start',
//     accuracy: 0,
//     feedback: [],
//     prediction: "Loading...",
//     session_complete: false
//   });

//   // 1. WebSocket Connection
//   useEffect(() => {
//     const client_id = user?.id || 'guest';
//     const socket = new WebSocket(`ws://127.0.0.1:8000/api/v1/ws/workout/${client_id}`);

//     socket.onopen = () => {
//       console.log('✅ WebSocket Connected');
//       setIsConnected(true);
      
//       // Initial Configuration
//       socket.send(JSON.stringify({
//         command: "set_exercise",
//         value: exerciseName,
//         reps: targetReps,
//         sets: targetSets
//       }));
//     };

//     socket.onmessage = (event) => {
//       const data = JSON.parse(event.data);
      
//       if (data.error) {
//         console.warn("Backend Error:", data.error);
//         setSessionData(prev => ({ ...prev, prediction: "No Body Detected" }));
//       } else {
//         // Update Stats
//         setSessionData(prev => ({ ...prev, ...data }));
        
//         // Update Video Feed with Backend Image (Base64)
//         if (data.processed_image) {
//           setServerFrame(data.processed_image);
//         }
//       }
//     };

//     socket.onclose = () => {
//       console.log('❌ WebSocket Disconnected');
//       setIsConnected(false);
//     };

//     setWs(socket);

//     return () => socket.close();
//   }, [user, exerciseName, targetReps, targetSets]);

//   // 2. Frame Transmission Loop
//   useEffect(() => {
//     let intervalId;
//     const captureAndSend = () => {
//       if (webcamRef.current && ws && ws.readyState === WebSocket.OPEN && isCameraOn) {
//         const imageSrc = webcamRef.current.getScreenshot({width:640,height:480});
//         if (imageSrc) {
//           ws.send(JSON.stringify({ image: imageSrc }));
//         }
//       }
//     };

//     if (isConnected && isCameraOn) {
//       // 80ms = ~12 FPS (Good balance for network speed vs smoothness)
//       intervalId = setInterval(captureAndSend, 80); 
//     }
//     return () => clearInterval(intervalId);
//   }, [ws, isConnected, isCameraOn]);

//   // Handlers
//   const handleNextSet = () => {
//     if (ws) ws.send(JSON.stringify({ command: "next_set" }));
//   };

//   const handleEndSession = () => {
//     navigate('/dashboard');
//   };

//   return (
//     <div className="relative w-full mx-auto bg-[#1a2c28] rounded-xl overflow-hidden shadow-2xl border border-white/10">
      
//       {/* --- VIDEO CONTAINER --- */}
//       <div className="relative aspect-video bg-black flex items-center justify-center overflow-hidden">
        
//         {/* A. Capture Layer (Hidden from user, used for logic) */}
//         {isCameraOn && (
//           <Webcam
//             ref={webcamRef}
//             audio={false}
//             screenshotFormat="image/jpeg"
//             className="absolute opacity-0 pointer-events-none"
//             videoConstraints={{ facingMode: "user" }}
//           />
//         )}

//         {/* B. Display Layer (Image from Server) */}
//         {isCameraOn ? (
//            serverFrame ? (
//              <img 
//                src={serverFrame} 
//                alt="Live Feed" 
//                className="absolute inset-0 w-full h-full object-cover"
//              />
//            ) : (
//              <div className="text-white/50 animate-pulse flex flex-col items-center">
//                 <span className="material-symbols-outlined text-4xl mb-2">sync</span>
//                 Connecting to AI Server...
//              </div>
//            )
//         ) : (
//           <div className="text-white/40 flex flex-col items-center gap-2">
//             <span className="material-symbols-outlined text-6xl">videocam_off</span>
//             <p className="font-medium">Camera is turned off</p>
//           </div>
//         )}

//         {/* --- HUD OVERLAYS (Inside Video) --- */}
        
//         {/* 1. Top Bar */}
//         <div className="absolute top-4 left-4 right-4 z-20 flex justify-between items-start pointer-events-none">
//           <div className="bg-[#10221e]/80 backdrop-blur-md px-4 py-2 rounded-lg border border-white/10 flex items-center gap-2">
//             <span className="material-symbols-outlined text-primary text-sm">model_training</span>
//             <div>
//               <p className="text-white/60 text-[10px] uppercase tracking-wider font-bold">AI Detection</p>
//               <p className="text-white font-bold text-sm">{sessionData.prediction}</p>
//             </div>
//           </div>
//           <div className={`px-3 py-1.5 rounded-lg text-xs font-bold flex items-center gap-2 backdrop-blur-md border ${isConnected ? 'bg-green-500/10 border-green-500/20 text-green-400' : 'bg-red-500/10 border-red-500/20 text-red-400'}`}>
//             <span className={`w-2 h-2 rounded-full ${isConnected ? 'bg-green-400 animate-pulse' : 'bg-red-400'}`}></span>
//             {isConnected ? 'LIVE' : 'OFFLINE'}
//           </div>
//         </div>

//         {/* 2. Stats (Reps/Sets) */}
//         <div className="absolute top-20 right-4 z-20 pointer-events-none">
//           <StatsPanel 
//             reps={sessionData.reps} 
//             targetReps={targetReps}
//             sets={sessionData.sets}
//             targetSets={targetSets}
//             stage={sessionData.stage}
//           />
//         </div>

//         {/* 3. Feedback (Bottom Left) */}
//         <div className="absolute bottom-4 left-4 z-20 max-w-sm w-full pointer-events-none">
//           <FeedbackHUD feedback={sessionData.feedback} />
//         </div>

//         {/* 4. Accuracy (Bottom Right) */}
//         <div className="absolute bottom-4 right-4 z-20 pointer-events-none">
//           <div className="bg-[#10221e]/80 backdrop-blur-md px-5 py-3 rounded-xl border border-white/10 flex flex-col items-center min-w-[100px]">
//             <span className={`text-3xl font-bold ${sessionData.accuracy > 80 ? 'text-primary' : 'text-amber-400'}`}>
//               {sessionData.accuracy}%
//             </span>
//             <span className="text-[10px] text-white/50 uppercase font-bold tracking-wider">Accuracy</span>
//           </div>
//         </div>

//         {/* 5. Session Complete Modal */}
//         {sessionData.session_complete && (
//           <div className="absolute inset-0 z-30 bg-[#10221e]/95 flex flex-col items-center justify-center p-8 text-center backdrop-blur-sm animate-fade-in">
//             <span className="material-symbols-outlined text-6xl text-primary mb-4">emoji_events</span>
//             <h2 className="text-4xl font-bold text-white mb-2">Session Complete!</h2>
//             <p className="text-white/60 mb-8 max-w-md">Great job! You have finished all sets for this exercise.</p>
//             <div className="pointer-events-auto">
//                 <Button onClick={handleEndSession} variant="primary" className="px-8">View Summary</Button>
//             </div>
//           </div>
//         )}
//       </div>

//       {/* --- CONTROLS BAR (Outside Video) --- */}
//       <div className="bg-[#10221e] p-4 flex justify-between items-center border-t border-white/10 relative z-30">
        
//         <button 
//           onClick={() => setIsCameraOn(!isCameraOn)}
//           className="flex items-center gap-2 text-white/70 hover:text-white transition-colors px-3 py-2 rounded-lg hover:bg-white/5"
//         >
//           <span className="material-symbols-outlined">{isCameraOn ? 'videocam' : 'videocam_off'}</span>
//           <span className="text-sm font-medium">{isCameraOn ? 'Stop Camera' : 'Start Camera'}</span>
//         </button>
        
//         <div className="flex gap-3">
//           {sessionData.reps >= targetReps && !sessionData.session_complete && (
//              <Button variant="primary" onClick={handleNextSet} className="h-10 px-4 text-sm">
//                <span className="material-symbols-outlined text-lg mr-2">refresh</span> Next Set
//              </Button>
//           )}
          
//           <Button variant="danger" onClick={handleEndSession} className="h-10 px-4 text-sm">
//             <span className="material-symbols-outlined text-lg mr-2">stop_circle</span> End Session
//           </Button>
//         </div>
//       </div>
//     </div>
//   );
// };

// export default WebcamFeed;
import React, { useRef, useState, useEffect } from 'react';
import Webcam from 'react-webcam';
import { useAuth } from '../../context/AuthContext';
import FeedbackHUD from './FeedbackHUD';
import StatsPanel from './StatsPanel';
import Button from '../common/Button';
import { useNavigate } from 'react-router-dom';
import { getWorkoutSocketUrl } from '../../services/socket';
import api from '../../services/api';

const WebcamFeed = ({ exerciseName, targetReps, targetSets }) => {
  const webcamRef = useRef(null);
  const { user } = useAuth();
  const navigate = useNavigate();
  
  const [ws, setWs] = useState(null);
  const [isCameraOn, setIsCameraOn] = useState(true);
  const [isConnected, setIsConnected] = useState(false);
  const [serverFrame, setServerFrame] = useState(null);
  const [connectionMessage, setConnectionMessage] = useState('Requesting camera and microphone access...');

  const [sessionData, setSessionData] = useState({
    reps: 0,
    sets: 0,
    stage: 'start',
    accuracy: 0,
    feedback: [],
    prediction: "Loading...",
    session_complete: false
  });
  const sessionStartRef = useRef(Date.now());
  const accuracySamplesRef = useRef([]);
  const isSavingRef = useRef(false);
  const hasSavedRef = useRef(false);

  // Ask browser permissions immediately on session start.
  useEffect(() => {
    let stream;
    const requestPermissions = async () => {
      try {
        stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: true });
        setConnectionMessage('Connecting to AI Server...');
      } catch (err) {
        console.error('Media permission denied:', err);
        setConnectionMessage('Camera/Microphone access denied. Please allow permissions and retry.');
      } finally {
        if (stream) {
          stream.getTracks().forEach((track) => track.stop());
        }
      }
    };
    requestPermissions();
  }, []);

  // ✅ FIXED WebSocket Connection
  useEffect(() => {
    const client_id = user?.id || 'guest';

    const socket = new WebSocket(getWorkoutSocketUrl(client_id));

    socket.onopen = () => {
      console.log('✅ WebSocket Connected');
      setIsConnected(true);
      setConnectionMessage('Connected. Initializing pose tracking...');

      socket.send(JSON.stringify({
        command: "set_exercise",
        value: exerciseName,
        reps: targetReps,
        sets: targetSets
      }));
    };

    socket.onmessage = (event) => {
      const data = JSON.parse(event.data);

      if (data.error) {
        console.warn("Backend Error:", data.error);
        setSessionData(prev => ({ ...prev, prediction: "No Body Detected" }));
        setConnectionMessage(data.error);
      } else {
        setSessionData(prev => ({ ...prev, ...data }));
        setConnectionMessage('Live tracking active');
        if (typeof data.accuracy === 'number' && data.accuracy > 0) {
          accuracySamplesRef.current.push(data.accuracy);
        }

        if (data.processed_image) {
          setServerFrame(data.processed_image);
        }
      }
    };

    socket.onerror = (err) => {
      console.error("❌ WebSocket Error:", err);
      setConnectionMessage('WebSocket error. Reconnecting...');
    };

    socket.onclose = () => {
      console.log('❌ WebSocket Disconnected');
      setIsConnected(false);
      setConnectionMessage('Disconnected from AI Server');
    };

    setWs(socket);

    return () => {
      socket.close();
    };
  }, [user, exerciseName, targetReps, targetSets]);

  // Send frames at a controlled rate to avoid overloading backend inference.
  useEffect(() => {
    let intervalId;

    const sendFrame = () => {
      if (
        webcamRef.current &&
        ws &&
        ws.readyState === WebSocket.OPEN &&
        isCameraOn
      ) {
        const imageSrc = webcamRef.current.getScreenshot({
          width: 640,
          height: 480
        });

        if (imageSrc) {
          ws.send(JSON.stringify({ image: imageSrc }));
        }
      }
    };

    if (isConnected && isCameraOn) {
      intervalId = setInterval(sendFrame, 120); // ~8 FPS
    }

    return () => {
      if (intervalId) clearInterval(intervalId);
    };
  }, [ws, isConnected, isCameraOn]);

  const inferMuscleFocus = (name, totalReps) => {
    const lower = (name || '').toLowerCase();
    if (lower.includes('arm') || lower.includes('shoulder') || lower.includes('rotation') || lower.includes('pendulum')) {
      return { Arms: totalReps };
    }
    if (lower.includes('warrior') || lower.includes('squat') || lower.includes('lunge') || lower.includes('core')) {
      return { Core: Math.round(totalReps * 0.5), Legs: Math.round(totalReps * 0.5) };
    }
    return { Legs: totalReps };
  };

  const buildSessionPayload = () => {
    const completedSets = Number(sessionData.sets || 0);
    const inProgressReps = Number(sessionData.reps || 0);
    const perSetTarget = Number(targetReps || 0);
    const totalReps = Math.max(0, completedSets * perSetTarget + inProgressReps);
    const durationSeconds = Math.max(1, Math.round((Date.now() - sessionStartRef.current) / 1000));
    const samples = accuracySamplesRef.current;
    const avgAccuracy = samples.length > 0
      ? Math.round(samples.reduce((sum, val) => sum + val, 0) / samples.length)
      : Number(sessionData.accuracy || 0);

    return {
      duration_seconds: durationSeconds,
      total_reps: totalReps,
      avg_accuracy: avgAccuracy,
      calories_burned: Math.max(1, Math.round(totalReps * 0.5)),
      exercise_log: [
        {
          exercise: exerciseName,
          reps: totalReps,
          sets: completedSets,
          avg_accuracy: avgAccuracy,
        },
      ],
      muscle_focus: inferMuscleFocus(exerciseName, totalReps),
    };
  };

  const persistSession = async () => {
    if (hasSavedRef.current || isSavingRef.current) return;
    isSavingRef.current = true;
    try {
      await api.post('/sessions', buildSessionPayload());
      hasSavedRef.current = true;
    } catch (error) {
      console.error('Failed to save workout session:', error);
    } finally {
      isSavingRef.current = false;
    }
  };

  const handleEndSession = async () => {
    window.speechSynthesis.cancel();
    await persistSession();
    if (ws && ws.readyState === WebSocket.OPEN) {
      ws.close();
    }
    navigate('/dashboard', { state: { refreshAt: Date.now() } });
  };

  useEffect(() => {
    if (sessionData.session_complete) {
      window.speechSynthesis.cancel();
    }
  }, [sessionData.session_complete]);

  useEffect(() => {
    if (!sessionData.session_complete) return;
    persistSession();
  }, [sessionData.session_complete]);

  return (
    <div className="relative w-full mx-auto bg-[#1a2c28] rounded-xl overflow-hidden shadow-2xl border border-white/10">
      
      <div className="relative aspect-video bg-black flex items-center justify-center overflow-hidden">
        
        {isCameraOn && (
          <Webcam
            ref={webcamRef}
            audio={true}
            muted={true}
            screenshotFormat="image/jpeg"
            className="absolute opacity-0 pointer-events-none"
            videoConstraints={{ facingMode: "user" }}
          />
        )}

        {isCameraOn ? (
          serverFrame ? (
            <img 
              src={serverFrame} 
              alt="Live Feed" 
              className="absolute inset-0 w-full h-full object-cover"
            />
          ) : (
            <div className="text-white/50 animate-pulse">
              {connectionMessage}
            </div>
          )
        ) : (
          <div className="text-white/40">
            Camera is off
          </div>
        )}

        <div className="absolute top-4 right-4">
          <span className={`text-xs font-bold ${isConnected ? 'text-green-400' : 'text-red-400'}`}>
            {isConnected ? 'LIVE' : 'OFFLINE'}
          </span>
        </div>

        <div className="absolute top-20 right-4">
          <StatsPanel 
            reps={sessionData.reps} 
            targetReps={targetReps}
            sets={sessionData.sets}
            targetSets={targetSets}
            stage={sessionData.stage}
          />
        </div>

        <div className="absolute bottom-4 left-4">
          <FeedbackHUD
            feedback={sessionData.feedback}
            isSessionComplete={sessionData.session_complete}
          />
        </div>

        <div className="absolute bottom-4 right-4 text-white">
          {sessionData.accuracy}%
        </div>

        {sessionData.session_complete && (
          <div className="absolute inset-0 bg-black/90 flex flex-col items-center justify-center">
            <h2 className="text-3xl text-white mb-4">Session Complete!</h2>
            <Button onClick={handleEndSession}>View Summary</Button>
          </div>
        )}
      </div>

      <div className="bg-[#10221e] p-4 flex justify-between items-center">
        
        <button onClick={() => setIsCameraOn(!isCameraOn)}>
          {isCameraOn ? 'Stop Camera' : 'Start Camera'}
        </button>
        
        <div className="flex gap-3">
          <Button onClick={handleEndSession}>End Session</Button>
        </div>
      </div>
    </div>
  );
};

export default WebcamFeed;