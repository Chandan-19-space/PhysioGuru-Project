from .base import ExerciseLogic

class AssistedSeatedLegRaiseLeftLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 0.02
        self.LOWER_THRESHOLD = -0.03
        self.TRUNK_LEAN_THRESHOLD = 15.0
        self.FOOT_ALIGNMENT_THRESHOLD = 0.05

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            l_hip = landmarks[lm.LEFT_HIP.value]
            l_knee = landmarks[lm.LEFT_KNEE.value]
            l_ankle = landmarks[lm.LEFT_ANKLE.value]
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
        except Exception:
            self.add_critical("Left leg or torso not fully visible.")
            return self.build_response()

        knee_angle = self.calculate_angle([l_hip.x, l_hip.y], [l_knee.x, l_knee.y], [l_ankle.x, l_ankle.y])
        leg_lift_delta = l_hip.y - l_ankle.y
        trunk_angle = self.calculate_angle([l_shoulder.x, l_shoulder.y], [l_hip.x, l_hip.y], [l_knee.x, l_knee.y])
        foot_drift = abs(l_ankle.x - l_knee.x)

        if trunk_angle < (180.0 - self.TRUNK_LEAN_THRESHOLD):
            if trunk_angle < (180.0 - 2 * self.TRUNK_LEAN_THRESHOLD):
                self.add_critical("Excessive trunk lean — sit upright.")
            else:
                self.add_minor("Keep your upper body upright.")

        if foot_drift > self.FOOT_ALIGNMENT_THRESHOLD:
            self.add_minor("Keep your foot straight while lifting.")

        if leg_lift_delta > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif leg_lift_delta < self.LOWER_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()


class AssistedSeatedLegRaiseRightLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 0.02
        self.LOWER_THRESHOLD = -0.03
        self.TRUNK_LEAN_THRESHOLD = 15.0
        self.FOOT_ALIGNMENT_THRESHOLD = 0.05

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            r_hip = landmarks[lm.RIGHT_HIP.value]
            r_knee = landmarks[lm.RIGHT_KNEE.value]
            r_ankle = landmarks[lm.RIGHT_ANKLE.value]
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
        except Exception:
            self.add_critical("Right leg or torso not fully visible.")
            return self.build_response()

        knee_angle = self.calculate_angle([r_hip.x, r_hip.y], [r_knee.x, r_knee.y], [r_ankle.x, r_ankle.y])
        leg_lift_delta = r_hip.y - r_ankle.y
        trunk_angle = self.calculate_angle([r_shoulder.x, r_shoulder.y], [r_hip.x, r_hip.y], [r_knee.x, r_knee.y])
        foot_drift = abs(r_ankle.x - r_knee.x)

        if trunk_angle < (180.0 - self.TRUNK_LEAN_THRESHOLD):
            if trunk_angle < (180.0 - 2 * self.TRUNK_LEAN_THRESHOLD):
                self.add_critical("Excessive trunk lean — sit upright.")
            else:
                self.add_minor("Keep your upper body upright while lifting.")

        if foot_drift > self.FOOT_ALIGNMENT_THRESHOLD:
            self.add_minor("Lift your leg straight—avoid rotating your foot.")

        if leg_lift_delta > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif leg_lift_delta < self.LOWER_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()