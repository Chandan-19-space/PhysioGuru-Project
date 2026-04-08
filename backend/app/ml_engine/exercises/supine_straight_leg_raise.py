from .base import ExerciseLogic

class SupineStraightLegRaiseLeftLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 120.0
        self.LOWER_THRESHOLD = 145.0
        self.KNEE_STRAIGHT_THRESHOLD = 160.0
        self.PELVIS_STABILITY_THRESHOLD = 0.02
        self.SHOULDER_TILT_THRESHOLD = 0.02

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
            l_hip = landmarks[lm.LEFT_HIP.value]
            r_hip = landmarks[lm.RIGHT_HIP.value]
            l_knee = landmarks[lm.LEFT_KNEE.value]
            l_ankle = landmarks[lm.LEFT_ANKLE.value]
        except Exception:
            self.add_critical("Left leg or torso not visible.")
            return self.build_response()

        hip_flex_angle = self.calculate_angle([l_shoulder.x, l_shoulder.y], [l_hip.x, l_hip.y], [l_knee.x, l_knee.y])
        knee_angle = self.calculate_angle([l_hip.x, l_hip.y], [l_knee.x, l_knee.y], [l_ankle.x, l_ankle.y])

        if knee_angle < (self.KNEE_STRAIGHT_THRESHOLD - 10):
            self.add_critical("Knee bent — keep the leg straight.")
        elif knee_angle < self.KNEE_STRAIGHT_THRESHOLD:
            self.add_minor("Keep your knee straight while raising your leg.")

        pelvis_shift = abs(l_hip.y - r_hip.y)
        if pelvis_shift > (self.PELVIS_STABILITY_THRESHOLD * 2):
            self.add_critical("Pelvis tilt or lift detected.")
        elif pelvis_shift > self.PELVIS_STABILITY_THRESHOLD:
            self.add_minor("Keep your pelvis stable and avoid tilting.")

        shoulder_shift = abs(l_shoulder.x - r_shoulder.x)
        if shoulder_shift > (self.SHOULDER_TILT_THRESHOLD * 2):
            self.add_critical("Excessive torso rotation or shift.")
        elif shoulder_shift > self.SHOULDER_TILT_THRESHOLD:
            self.add_minor("Keep your upper body relaxed and still.")

        if hip_flex_angle < self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif hip_flex_angle > self.LOWER_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()


class SupineStraightLegRaiseRightLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 120.0
        self.LOWER_THRESHOLD = 145.0
        self.KNEE_STRAIGHT_THRESHOLD = 160.0
        self.PELVIS_STABILITY_THRESHOLD = 0.02
        self.SHOULDER_TILT_THRESHOLD = 0.02

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
            r_hip = landmarks[lm.RIGHT_HIP.value]
            l_hip = landmarks[lm.LEFT_HIP.value]
            r_knee = landmarks[lm.RIGHT_KNEE.value]
            r_ankle = landmarks[lm.RIGHT_ANKLE.value]
        except Exception:
            self.add_critical("Right leg or torso not visible.")
            return self.build_response()

        hip_flex_angle = self.calculate_angle([r_shoulder.x, r_shoulder.y], [r_hip.x, r_hip.y], [r_knee.x, r_knee.y])
        knee_angle = self.calculate_angle([r_hip.x, r_hip.y], [r_knee.x, r_knee.y], [r_ankle.x, r_ankle.y])

        if knee_angle < (self.KNEE_STRAIGHT_THRESHOLD - 10):
            self.add_critical("Knee bent — keep the leg straight.")
        elif knee_angle < self.KNEE_STRAIGHT_THRESHOLD:
            self.add_minor("Keep your knee straight while raising your leg.")

        pelvis_shift = abs(r_hip.y - l_hip.y)
        if pelvis_shift > (self.PELVIS_STABILITY_THRESHOLD * 2):
            self.add_critical("Pelvis tilt or lift detected.")
        elif pelvis_shift > self.PELVIS_STABILITY_THRESHOLD:
            self.add_minor("Keep your pelvis stable and avoid tilting.")

        shoulder_shift = abs(r_shoulder.x - l_shoulder.x)
        if shoulder_shift > (self.SHOULDER_TILT_THRESHOLD * 2):
            self.add_critical("Excessive torso rotation or shift.")
        elif shoulder_shift > self.SHOULDER_TILT_THRESHOLD:
            self.add_minor("Keep your upper body relaxed and still.")

        if hip_flex_angle < self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif hip_flex_angle > self.LOWER_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()