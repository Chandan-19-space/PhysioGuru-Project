import { clsx } from "clsx";
import { twMerge } from "tailwind-merge";

/**
 * Combines Tailwind classes intelligently.
 * Essential for the reusable UI components to handle conditional styling.
 */
export function cn(...inputs) {
  return twMerge(clsx(inputs));
}

/**
 * Formats seconds into MM:SS format.
 * Used in the Live Session Timer and Dashboard.
 * @param {number} seconds 
 * @returns {string} "05:30"
 */
export const formatDuration = (seconds) => {
  if (!seconds) return "00:00";
  const m = Math.floor(seconds / 60);
  const s = seconds % 60;
  return `${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
};

/**
 * Formats a date string to a readable format.
 * @param {string} dateString - ISO Date string from DB
 * @returns {string} "Nov 27, 2025"
 */
export const formatDate = (dateString) => {
  if (!dateString) return "";
  return new Date(dateString).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  });
};