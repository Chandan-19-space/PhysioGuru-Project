/**
 * Generates the WebSocket URL for the live workout session.
 * 
 * @param {string|number} userId - The current user's ID (or 'guest')
 * @returns {string} The full WebSocket URL
 */
export const getWorkoutSocketUrl = (userId) => {
  const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
  const host = `${window.location.hostname}:8000`;
  return `${protocol}//${host}/api/v1/ws/workout/${userId}`;
};