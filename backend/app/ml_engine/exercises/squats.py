from .base import ExerciseLogic

class SquatsLogic(ExerciseLogic):
    initial_stage = "up"

    def __init__(self):
        super().__init__()
        self.SQUAT_DEPTH_THRESHOLD = 115.0
        self.SQUAT_UP_THRESHOLD = 155.0
        self.BACK_ANGLE_THRESHOLD = 80.0
        self.KNEES_INWARD_THRESHOLD = 0.1

    def process_landmarks(self, landmarks):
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
        except Exception:
            self.add_critical("Full body not visible.")
            return self.build_response()

        left_knee_angle = self.calculate_angle([l_hip.x, l_hip.y], [l_knee.x, l_knee.y], [l_ankle.x, l_ankle.y])
        right_knee_angle = self.calculate_angle([r_hip.x, r_hip.y], [r_knee.x, r_knee.y], [r_ankle.x, r_ankle.y])
        avg_knee_angle = (left_knee_angle + right_knee_angle) / 2.0

        avg_back_angle = (
            self.calculate_angle([l_shoulder.x, l_shoulder.y], [l_hip.x, l_hip.y], [l_knee.x, l_knee.y])
            + self.calculate_angle([r_shoulder.x, r_shoulder.y], [r_hip.x, r_hip.y], [r_knee.x, r_knee.y])
        ) / 2.0

        knee_dist = abs(l_knee.x - r_knee.x)
        ankle_dist = abs(l_ankle.x - r_ankle.x)

        if avg_back_angle < (self.BACK_ANGLE_THRESHOLD - 10):
            self.add_critical("Lower back rounding detected — reduce depth or improve form.")
        elif avg_back_angle < self.BACK_ANGLE_THRESHOLD:
            self.add_minor("Keep your chest up and back straight.")

        if (ankle_dist - knee_dist) > self.KNEES_INWARD_THRESHOLD:
            self.add_minor("Don't let your knees cave in.")

        if avg_knee_angle < self.SQUAT_DEPTH_THRESHOLD and self.stage in ["start", "up"]:
            if avg_back_angle < self.BACK_ANGLE_THRESHOLD:
                self.add_minor("Avoid rounding your lower back at the bottom.")
            self.stage = "down"
        elif avg_knee_angle > self.SQUAT_UP_THRESHOLD and self.stage == "down":
            self.stage = "up"
            self._finalize_rep()

        return self.build_response()