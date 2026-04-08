from .base import ExerciseLogic

class WarriorPoseLogic(ExerciseLogic):
    initial_stage = "holding"

    def __init__(self):
        super().__init__()
        self.FRONT_KNEE_ANGLE_RANGE = (80.0, 120.0)
        self.BACK_LEG_STRAIGHT_THRESHOLD = 160.0
        self.ARMS_PARALLEL_THRESHOLD = 165.0
        self.HOLD_SECONDS_PER_REP = 3.0
        self._hold_started_at = None

    def process_landmarks(self, landmarks):
        # holding pose — we still provide feedback but do not count reps
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            l_hip = landmarks[lm.LEFT_HIP.value]
            r_hip = landmarks[lm.RIGHT_HIP.value]
            l_knee = landmarks[lm.LEFT_KNEE.value]
            r_knee = landmarks[lm.RIGHT_KNEE.value]
            l_ankle = landmarks[lm.LEFT_ANKLE.value]
            r_ankle = landmarks[lm.RIGHT_ANKLE.value]
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
            l_wrist = landmarks[lm.LEFT_WRIST.value]
            r_wrist = landmarks[lm.RIGHT_WRIST.value]
        except Exception:
            self.add_critical("Full body not visible.")
            return {
                "counter": 0,
                "stage": "holding",
                "feedback": ["Full body not visible."],
                "accuracy": 0.0,
                "session_complete": False
            }

        left_knee_angle = self.calculate_angle([l_hip.x, l_hip.y], [l_knee.x, l_knee.y], [l_ankle.x, l_ankle.y])
        right_knee_angle = self.calculate_angle([r_hip.x, r_hip.y], [r_knee.x, r_knee.y], [r_ankle.x, r_ankle.y])

        if left_knee_angle < right_knee_angle:
            front_knee_angle, back_leg_angle = left_knee_angle, right_knee_angle
        else:
            front_knee_angle, back_leg_angle = right_knee_angle, left_knee_angle

        left_arm_angle = self.calculate_angle([r_shoulder.x, r_shoulder.y], [l_shoulder.x, l_shoulder.y], [l_wrist.x, l_wrist.y])
        right_arm_angle = self.calculate_angle([l_shoulder.x, l_shoulder.y], [r_shoulder.x, r_shoulder.y], [r_wrist.x, r_wrist.y])

        min_f, max_f = self.FRONT_KNEE_ANGLE_RANGE
        if front_knee_angle > max_f + 10:
            self.add_critical("Front knee not bent enough.")
        elif front_knee_angle > max_f:
            self.add_minor("Bend your front knee more.")
        elif front_knee_angle < min_f - 10:
            self.add_critical("Front knee over-bent.")
        elif front_knee_angle < min_f:
            self.add_minor("Lessen the bend in your front knee.")

        if back_leg_angle < self.BACK_LEG_STRAIGHT_THRESHOLD - 10:
            self.add_critical("Back leg not straight.")
        elif back_leg_angle < self.BACK_LEG_STRAIGHT_THRESHOLD:
            self.add_minor("Straighten your back leg.")

        if left_arm_angle < self.ARMS_PARALLEL_THRESHOLD or right_arm_angle < self.ARMS_PARALLEL_THRESHOLD:
            self.add_minor("Keep your arms parallel to the ground.")

        # Hold-based FSM: each stable hold window counts as one rep.
        self.stage = "holding"
        has_major_issue = len(self.critical_errors) > 0
        if has_major_issue:
            self._hold_started_at = None
        else:
            import time
            now = time.time()
            if self._hold_started_at is None:
                self._hold_started_at = now
            elif (now - self._hold_started_at) >= self.HOLD_SECONDS_PER_REP:
                self._finalize_rep()
                self._hold_started_at = now

        if not (self.minor_feedback or self.critical_errors):
            self.minor_feedback.append("Good hold. Maintain the pose.")

        return self.build_response()