from .base import ExerciseLogic

class SupineHeelSlideLeftLogic(ExerciseLogic):
    initial_stage = "extended"

    def __init__(self):
        super().__init__()
        self.FLEXION_THRESHOLD = 110.0
        self.EXTENSION_THRESHOLD = 150.0
        self.PELVIS_STABILITY_THRESHOLD = 0.02
        self.SHOULDER_SHIFT_THRESHOLD = 0.03
        self.ANKLE_LIFT_THRESHOLD = 0.02
        self.MIN_FLEXION_REQUIRED = 120.0
        self._shoulder_width_baseline = None

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            l_hip = landmarks[lm.LEFT_HIP.value]
            l_knee = landmarks[lm.LEFT_KNEE.value]
            l_ankle = landmarks[lm.LEFT_ANKLE.value]
            r_hip = landmarks[lm.RIGHT_HIP.value]
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
        except Exception:
            self.add_critical("Left leg or torso not visible.")
            return self.build_response()

        knee_angle = self.calculate_angle([l_hip.x, l_hip.y], [l_knee.x, l_knee.y], [l_ankle.x, l_ankle.y])

        pelvis_shift = abs(l_hip.y - r_hip.y)
        if pelvis_shift > (self.PELVIS_STABILITY_THRESHOLD * 2):
            self.add_critical("Pelvis lifting/tilting detected.")
        elif pelvis_shift > self.PELVIS_STABILITY_THRESHOLD:
            self.add_minor("Keep your pelvis stable and avoid tilting.")

        shoulder_width = abs(l_shoulder.x - r_shoulder.x)
        if self._shoulder_width_baseline is None:
            self._shoulder_width_baseline = shoulder_width
        else:
            self._shoulder_width_baseline = (0.9 * self._shoulder_width_baseline) + (0.1 * shoulder_width)
        shoulder_shift = abs(shoulder_width - self._shoulder_width_baseline)
        if shoulder_shift > (self.SHOULDER_SHIFT_THRESHOLD * 2):
            self.add_critical("Upper body movement too large.")
        elif shoulder_shift > self.SHOULDER_SHIFT_THRESHOLD:
            self.add_minor("Keep your upper body relaxed and still.")

        if abs(l_ankle.y - l_knee.y) > (self.ANKLE_LIFT_THRESHOLD * 2):
            self.add_critical("Heel lifting off the surface.")
        elif abs(l_ankle.y - l_knee.y) > self.ANKLE_LIFT_THRESHOLD:
            self.add_minor("Keep your heel sliding along the surface.")

        if self.stage == "flexed" and knee_angle > self.MIN_FLEXION_REQUIRED:
            self.add_minor("Try bending your knee slightly more for greater flexion.")

        if knee_angle < self.FLEXION_THRESHOLD and self.stage in ["extended", "start"]:
            self.stage = "flexed"
        elif knee_angle > self.EXTENSION_THRESHOLD and self.stage == "flexed":
            self.stage = "extended"
            self._finalize_rep()

        return self.build_response()


class SupineHeelSlideRightLogic(ExerciseLogic):
    initial_stage = "extended"

    def __init__(self):
        super().__init__()
        self.FLEXION_THRESHOLD = 110.0
        self.EXTENSION_THRESHOLD = 150.0
        self.PELVIS_STABILITY_THRESHOLD = 0.02
        self.SHOULDER_SHIFT_THRESHOLD = 0.03
        self.ANKLE_LIFT_THRESHOLD = 0.02
        self.MIN_FLEXION_REQUIRED = 120.0
        self._shoulder_width_baseline = None

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            r_hip = landmarks[lm.RIGHT_HIP.value]
            r_knee = landmarks[lm.RIGHT_KNEE.value]
            r_ankle = landmarks[lm.RIGHT_ANKLE.value]
            l_hip = landmarks[lm.LEFT_HIP.value]
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
        except Exception:
            self.add_critical("Right leg or torso not visible.")
            return self.build_response()

        knee_angle = self.calculate_angle([r_hip.x, r_hip.y], [r_knee.x, r_knee.y], [r_ankle.x, r_ankle.y])

        pelvis_shift = abs(r_hip.y - l_hip.y)
        if pelvis_shift > (self.PELVIS_STABILITY_THRESHOLD * 2):
            self.add_critical("Pelvis lifting/tilting detected.")
        elif pelvis_shift > self.PELVIS_STABILITY_THRESHOLD:
            self.add_minor("Keep your pelvis stable and avoid tilting.")

        shoulder_width = abs(r_shoulder.x - l_shoulder.x)
        if self._shoulder_width_baseline is None:
            self._shoulder_width_baseline = shoulder_width
        else:
            self._shoulder_width_baseline = (0.9 * self._shoulder_width_baseline) + (0.1 * shoulder_width)
        shoulder_shift = abs(shoulder_width - self._shoulder_width_baseline)
        if shoulder_shift > (self.SHOULDER_SHIFT_THRESHOLD * 2):
            self.add_critical("Upper body movement too large.")
        elif shoulder_shift > self.SHOULDER_SHIFT_THRESHOLD:
            self.add_minor("Keep your upper body relaxed and still.")

        if abs(r_ankle.y - r_knee.y) > (self.ANKLE_LIFT_THRESHOLD * 2):
            self.add_critical("Heel lifting off the surface.")
        elif abs(r_ankle.y - r_knee.y) > self.ANKLE_LIFT_THRESHOLD:
            self.add_minor("Keep your heel sliding along the surface.")

        if self.stage == "flexed" and knee_angle > self.MIN_FLEXION_REQUIRED:
            self.add_minor("Try bending your knee slightly more for greater flexion.")

        if knee_angle < self.FLEXION_THRESHOLD and self.stage in ["extended", "start"]:
            self.stage = "flexed"
        elif knee_angle > self.EXTENSION_THRESHOLD and self.stage == "flexed":
            self.stage = "extended"
            self._finalize_rep()

        return self.build_response()