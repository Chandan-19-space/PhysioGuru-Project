import React, { useRef, useEffect } from 'react';

const POSE_CONNECTIONS = [
  [11, 12], [11, 13], [13, 15], // Left Arm
  [12, 14], [14, 16],           // Right Arm
  [11, 23], [12, 24],           // Torso
  [23, 24], 
  [23, 25], [25, 27], [27, 29], [29, 31], // Left Leg
  [24, 26], [26, 28], [28, 30], [30, 32]  // Right Leg
];

const CanvasOverlay = ({ landmarks }) => {
  const canvasRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas || !landmarks) return;

    const ctx = canvas.getContext('2d');
    const width = canvas.parentElement.offsetWidth;
    const height = canvas.parentElement.offsetHeight;

    canvas.width = width;
    canvas.height = height;

    ctx.clearRect(0, 0, width, height);
    
    // Style Config for Dark Theme
    ctx.lineWidth = 3;
    ctx.strokeStyle = '#0ff0b8'; // Primary Teal
    ctx.fillStyle = '#FFFFFF';   // White Joints

    // 1. Draw Connections (Lines)
    POSE_CONNECTIONS.forEach(([start, end]) => {
      const p1 = landmarks[start];
      const p2 = landmarks[end];

      if (p1 && p2 && p1.visibility > 0.5 && p2.visibility > 0.5) {
        ctx.beginPath();
        ctx.moveTo(p1.x * width, p1.y * height);
        ctx.lineTo(p2.x * width, p2.y * height);
        ctx.stroke();
      }
    });

    // 2. Draw Landmarks (Circles)
    landmarks.forEach((lm) => {
      if (lm && lm.visibility > 0.5) {
        ctx.beginPath();
        ctx.arc(lm.x * width, lm.y * height, 4, 0, 2 * Math.PI);
        ctx.fill();
      }
    });

  }, [landmarks]);

  return (
    <canvas 
      ref={canvasRef} 
      className="absolute inset-0 w-full h-full pointer-events-none z-10 opacity-80"
    />
  );
};

export default CanvasOverlay;