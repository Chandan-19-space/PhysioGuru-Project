import numpy as np
import mediapipe as mp
import time

class ExerciseLogic:
    """
    Base Class for all exercises.
    Handles: Counters, Sets, Debouncing, and Angle Math.
    """
    def __init__(self, target_reps=10, target_sets=3):
        self.mp_pose = mp.solutions.pose.PoseLandmark
        self.counter = 0
        self.stage = getattr(self, "initial_stage", "start")
        self.target_reps = target_reps
        self.target_sets = target_sets
        self.sets_completed = 0
        self.session_complete = False
        
        # Feedback internals
        self.critical_errors = []
        self.minor_feedback = []
        self.last_accuracy = None
        self._minor_penalty_points = 10
        
        # Anti-Spam
        self._feedback_cooldowns = {}
        self._COOLDOWN_SECONDS = 2.5

    def calculate_angle(self, p1, p2, p3):
        """Shared Math Helper: Calculates angle at p2 given p1, p2, p3."""
        try:
            p1, p2, p3 = np.array(p1), np.array(p2), np.array(p3)
            radians = np.arctan2(p3[1] - p2[1], p3[0] - p2[0]) - np.arctan2(
                p1[1] - p2[1], p1[0] - p2[0]
            )
            angle = np.abs(radians * 180.0 / np.pi)
            return 360 - angle if angle > 180.0 else angle
        except Exception:
            return 0.0

    def set_targets(self, reps, sets):
        self.target_reps = reps
        self.target_sets = sets

    def reset(self):
        self.counter = 0
        self.stage = getattr(self, "initial_stage", "start")
        self.critical_errors = []
        self.minor_feedback = []
        self.last_accuracy = None

    def full_reset(self):
        self.reset()
        self.sets_completed = 0
        self.session_complete = False
        self._feedback_cooldowns = {}

    def add_critical(self, msg: str):
        if msg: self.critical_errors.append(msg)

    def add_minor(self, msg: str):
        if msg: self.minor_feedback.append(msg)

    def compute_accuracy(self) -> float:
        score = 100 - len(self.minor_feedback) * self._minor_penalty_points
        return max(0.0, float(score))

    def _finalize_rep(self):
        if self.session_complete:
            return

        # Rep counting is FSM-driven (stage transitions in each exercise),
        # so once a valid transition completes, count the rep regardless of
        # feedback severity and reflect form quality through accuracy.
        self.counter += 1
        if len(self.critical_errors) == 0:
            self.last_accuracy = self.compute_accuracy()
        else:
            self.last_accuracy = 0.0

        if self.counter >= self.target_reps:
            self.increment_set()

    def increment_set(self):
        self.sets_completed += 1
        if self.sets_completed >= self.target_sets:
            self.session_complete = True
        self.reset()

    def build_response(self):
        """Formats the data to send back to the API"""
        all_raw_feedback = self.critical_errors + self.minor_feedback
        user_visible_feedback = []
        now = time.time()
        
        for msg in all_raw_feedback:
            last_time = self._feedback_cooldowns.get(msg, 0)
            if (now - last_time) > self._COOLDOWN_SECONDS:
                user_visible_feedback.append(msg)
                self._feedback_cooldowns[msg] = now
        
        return {
            "counter": self.counter,
            "target_reps": self.target_reps,
            "sets_completed": self.sets_completed,
            "target_sets": self.target_sets,
            "stage": self.stage,
            "feedback": user_visible_feedback,
            "accuracy": self.last_accuracy if self.last_accuracy is not None else self.compute_accuracy(),
            "session_complete": self.session_complete
        }

    def process_landmarks(self, landmarks):
        raise NotImplementedError("Subclasses must implement process_landmarks()")