from typing import List, Dict, Any
from collections import Counter

class FeedbackSystem:
    """
    Handles the formatting of real-time feedback and 
    generates summaries for completed sets/sessions.
    """
    def __init__(self):
        # Keywords that indicate a high-priority/critical error
        # Used to tell Frontend to display text in Red vs Orange
        self.critical_keywords = [
            "Pain", "Stop", "Severe", "not visible", "rounding", "caving"
        ]

    def format_live_feedback(self, feedback_list: List[str]) -> List[Dict[str, str]]:
        """
        Converts raw strings from RepCounter into structured objects.
        Used by the WebSocket to send data to Frontend.
        
        Input: ["Keep back straight"]
        Output: [{"text": "Keep back straight", "severity": "medium", "color": "orange"}]
        """
        structured_feedback = []
        
        for msg in feedback_list:
            severity = "medium"
            color = "text-yellow-400" # Tailwind class for Orange/Yellow
            
            # Check for critical keywords
            if any(keyword.lower() in msg.lower() for keyword in self.critical_keywords):
                severity = "high"
                color = "text-red-500" # Tailwind class for Red
            
            structured_feedback.append({
                "text": msg,
                "severity": severity,
                "color": color
            })
            
        return structured_feedback

    def generate_exercise_summary(self, exercise_name: str, avg_accuracy: float, all_feedback_history: List[str]) -> str:
        """
        Generates a natural language summary after a set or session ends.
        This string is saved in the Database 'exercise_log' JSON.
        
        Args:
            exercise_name: Name of exercise (e.g., "Squats")
            avg_accuracy: Score 0-100
            all_feedback_history: A huge list of every error generated during the set.
        """
        # 1. High Performance Case
        if avg_accuracy >= 90:
            return f"Excellent form on {exercise_name}! Your movements were precise."

        # 2. Analysis of Errors
        summary = f"Completed {exercise_name} with {int(avg_accuracy)}% accuracy. "
        
        if all_feedback_history:
            # Find the most frequent error to give specific advice
            # Filter out generic messages like "Hold position"
            meaningful_errors = [
                msg for msg in all_feedback_history 
                if msg not in ["Good form", "Hold position", "Analyzing..."]
            ]
            
            if meaningful_errors:
                most_common_error, count = Counter(meaningful_errors).most_common(1)[0]
                summary += f"Your main area for improvement is: '{most_common_error}'. Try to focus on this next time."
            else:
                summary += "Form was consistent, but try to be smoother."
        else:
            summary += "Good effort. Keep practicing to improve precision."

        return summary