from .base import ExerciseLogic

class SeatedArmRaiseLeftLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 70.0
        self.DOWN_THRESHOLD = 35.0
        self.ELBOW_STRAIGHT_THRESHOLD = 160.0
        self.SHOULDER_ELEVATION_THRESHOLD = 0.02
        self.TORSO_STABILITY_THRESHOLD = 0.03
        self.HEAD_TILT_THRESHOLD = 0.03

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
            l_elbow = landmarks[lm.LEFT_ELBOW.value]
            l_wrist = landmarks[lm.LEFT_WRIST.value]
            l_hip = landmarks[lm.LEFT_HIP.value]
            head = landmarks[lm.NOSE.value]
        except Exception:
            self.add_critical("Upper body or left arm not visible.")
            return self.build_response()

        # Use shoulder flexion/abduction angle for FSM transitions.
        flexion_angle = self.calculate_angle(
            [l_hip.x, l_hip.y], [l_shoulder.x, l_shoulder.y], [l_elbow.x, l_elbow.y]
        )
        elbow_angle = self.calculate_angle(
            [l_shoulder.x, l_shoulder.y], [l_elbow.x, l_elbow.y], [l_wrist.x, l_wrist.y]
        )

        if elbow_angle < self.ELBOW_STRAIGHT_THRESHOLD:
            if elbow_angle < (self.ELBOW_STRAIGHT_THRESHOLD - 30):
                self.add_critical("Elbow is too bent — try to keep it straight.")
            else:
                self.add_minor("Keep your elbow straight while raising your arm.")

        if (r_shoulder.y - l_shoulder.y) > (self.SHOULDER_ELEVATION_THRESHOLD * 2):
            self.add_critical("Significant shoulder shrug detected.")
        elif (r_shoulder.y - l_shoulder.y) > self.SHOULDER_ELEVATION_THRESHOLD:
            self.add_minor("Relax your shoulder; avoid elevating it.")

        torso_shift = abs(l_shoulder.x - l_hip.x)
        if torso_shift > (self.TORSO_STABILITY_THRESHOLD * 2):
            self.add_critical("Excessive torso movement.")
        elif torso_shift > self.TORSO_STABILITY_THRESHOLD:
            self.add_minor("Keep your torso stable and sit upright.")

        if head.y < l_shoulder.y - (self.HEAD_TILT_THRESHOLD * 2):
            self.add_critical("Excessive head tilt.")
        elif head.y < l_shoulder.y - self.HEAD_TILT_THRESHOLD:
            self.add_minor("Keep your head neutral, avoid looking down.")

        if flexion_angle > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif flexion_angle < self.DOWN_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()


class SeatedArmRaiseRightLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 70.0
        self.DOWN_THRESHOLD = 35.0
        self.ELBOW_STRAIGHT_THRESHOLD = 160.0
        self.SHOULDER_ELEVATION_THRESHOLD = 0.02
        self.TORSO_STABILITY_THRESHOLD = 0.03
        self.HEAD_TILT_THRESHOLD = 0.03

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
            r_elbow = landmarks[lm.RIGHT_ELBOW.value]
            r_wrist = landmarks[lm.RIGHT_WRIST.value]
            r_hip = landmarks[lm.RIGHT_HIP.value]
            head = landmarks[lm.NOSE.value]
        except Exception:
            self.add_critical("Upper body or right arm not visible.")
            return self.build_response()

        # Use shoulder flexion/abduction angle for FSM transitions.
        flexion_angle = self.calculate_angle(
            [r_hip.x, r_hip.y], [r_shoulder.x, r_shoulder.y], [r_elbow.x, r_elbow.y]
        )
        elbow_angle = self.calculate_angle(
            [r_shoulder.x, r_shoulder.y], [r_elbow.x, r_elbow.y], [r_wrist.x, r_wrist.y]
        )

        if elbow_angle < self.ELBOW_STRAIGHT_THRESHOLD:
            if elbow_angle < (self.ELBOW_STRAIGHT_THRESHOLD - 30):
                self.add_critical("Elbow is too bent — try to keep it straight.")
            else:
                self.add_minor("Keep your elbow straight while raising your arm.")

        if (l_shoulder.y - r_shoulder.y) > (self.SHOULDER_ELEVATION_THRESHOLD * 2):
            self.add_critical("Significant shoulder shrug detected.")
        elif (l_shoulder.y - r_shoulder.y) > self.SHOULDER_ELEVATION_THRESHOLD:
            self.add_minor("Avoid shrugging.")

        torso_shift = abs(r_shoulder.x - r_hip.x)
        if torso_shift > (self.TORSO_STABILITY_THRESHOLD * 2):
            self.add_critical("Excessive torso movement.")
        elif torso_shift > self.TORSO_STABILITY_THRESHOLD:
            self.add_minor("Keep your torso stable and sit upright.")

        if head.y < r_shoulder.y - (self.HEAD_TILT_THRESHOLD * 2):
            self.add_critical("Excessive head tilt.")
        elif head.y < r_shoulder.y - self.HEAD_TILT_THRESHOLD:
            self.add_minor("Keep your head neutral, avoid looking down.")

        if flexion_angle > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif flexion_angle < self.DOWN_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()