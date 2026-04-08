from .base import ExerciseLogic

class SeatedLegRaiseLeftLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 0.02
        self.LOWER_THRESHOLD = -0.03
        self.TORSO_LEAN_THRESHOLD = 0.03
        self.FOOT_ALIGNMENT_THRESHOLD = 0.03
        self.MIN_EXTENSION_ANGLE = 145.0

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            l_hip = landmarks[lm.LEFT_HIP.value]
            l_knee = landmarks[lm.LEFT_KNEE.value]
            l_ankle = landmarks[lm.LEFT_ANKLE.value]
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
        except Exception:
            self.add_critical("Left leg or torso not visible.")
            return self.build_response()

        knee_angle = self.calculate_angle([l_hip.x, l_hip.y], [l_knee.x, l_knee.y], [l_ankle.x, l_ankle.y])
        leg_lift_delta = l_hip.y - l_ankle.y

        if abs(l_shoulder.y - r_shoulder.y) > (self.TORSO_LEAN_THRESHOLD * 2):
            self.add_critical("Large torso lean detected.")
        elif abs(l_shoulder.y - r_shoulder.y) > self.TORSO_LEAN_THRESHOLD:
            self.add_minor("Maintain an upright posture while raising your leg.")

        if self.stage == "up" and knee_angle < self.MIN_EXTENSION_ANGLE:
            if knee_angle < (self.MIN_EXTENSION_ANGLE - 20):
                self.add_critical("Leg not extended sufficiently.")
            else:
                self.add_minor("Try to fully straighten your leg during the raise.")

        if abs(l_ankle.x - l_knee.x) > self.FOOT_ALIGNMENT_THRESHOLD:
            self.add_minor("Keep your foot straight while lifting.")

        if leg_lift_delta > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif leg_lift_delta < self.LOWER_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()


class SeatedLegRaiseRightLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 0.02
        self.LOWER_THRESHOLD = -0.03
        self.TORSO_LEAN_THRESHOLD = 0.03
        self.FOOT_ALIGNMENT_THRESHOLD = 0.03
        self.MIN_EXTENSION_ANGLE = 145.0

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            r_hip = landmarks[lm.RIGHT_HIP.value]
            r_knee = landmarks[lm.RIGHT_KNEE.value]
            r_ankle = landmarks[lm.RIGHT_ANKLE.value]
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
        except Exception:
            self.add_critical("Right leg or torso not visible.")
            return self.build_response()

        knee_angle = self.calculate_angle([r_hip.x, r_hip.y], [r_knee.x, r_knee.y], [r_ankle.x, r_ankle.y])
        leg_lift_delta = r_hip.y - r_ankle.y

        if abs(r_shoulder.y - l_shoulder.y) > (self.TORSO_LEAN_THRESHOLD * 2):
            self.add_critical("Large torso lean detected.")
        elif abs(r_shoulder.y - l_shoulder.y) > self.TORSO_LEAN_THRESHOLD:
            self.add_minor("Maintain an upright posture while raising your leg.")

        if self.stage == "up" and knee_angle < self.MIN_EXTENSION_ANGLE:
            if knee_angle < (self.MIN_EXTENSION_ANGLE - 20):
                self.add_critical("Leg not extended sufficiently.")
            else:
                self.add_minor("Try to fully straighten your leg during the raise.")

        if abs(r_ankle.x - r_knee.x) > self.FOOT_ALIGNMENT_THRESHOLD:
            self.add_minor("Keep your foot straight while lifting.")

        if leg_lift_delta > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif leg_lift_delta < self.LOWER_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()