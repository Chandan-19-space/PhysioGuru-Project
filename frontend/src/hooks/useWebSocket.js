import { useState, useEffect, useRef, useCallback } from 'react';

const useWebSocket = (url) => {
  const [isConnected, setIsConnected] = useState(false);
  const [lastMessage, setLastMessage] = useState(null);
  const wsRef = useRef(null);
  const reconnectTimeoutRef = useRef(null);

  const connect = useCallback(() => {
    if (!url) return;

    // Close existing connection if any
    if (wsRef.current) {
      wsRef.current.close();
    }

    const socket = new WebSocket(url);

    socket.onopen = () => {
      console.log(`✅ WS Connected: ${url}`);
      setIsConnected(true);
      // Clear any pending reconnects
      if (reconnectTimeoutRef.current) {
        clearTimeout(reconnectTimeoutRef.current);
        reconnectTimeoutRef.current = null;
      }
    };

    socket.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        setLastMessage(data);
      } catch (err) {
        console.warn("Received non-JSON message:", event.data);
      }
    };

    socket.onclose = (event) => {
      console.log('❌ WS Disconnected');
      setIsConnected(false);
      
      // Attempt reconnect if not closed cleanly
      if (!event.wasClean) {
        reconnectTimeoutRef.current = setTimeout(() => {
          console.log("Reconnecting...");
          connect();
        }, 3000); // Retry every 3 seconds
      }
    };

    socket.onerror = (error) => {
      console.error("WS Error:", error);
      socket.close();
    };

    wsRef.current = socket;
  }, [url]);

  useEffect(() => {
    connect();
    return () => {
      if (wsRef.current) wsRef.current.close();
      if (reconnectTimeoutRef.current) clearTimeout(reconnectTimeoutRef.current);
    };
  }, [connect]);

  const sendMessage = useCallback((data) => {
    if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
      // Send string if simple message, or stringify if object
      const payload = typeof data === 'string' ? data : JSON.stringify(data);
      wsRef.current.send(payload);
    } else {
      console.warn("WS not connected, cannot send message");
    }
  }, []);

  return { isConnected, lastMessage, sendMessage, ws: wsRef.current };
};

export default useWebSocket;