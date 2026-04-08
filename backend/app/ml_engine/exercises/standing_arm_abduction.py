from .base import ExerciseLogic

class StandingArmAbductionLeftLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 75.0
        self.LOWER_THRESHOLD = 45.0
        self.SHOULDER_ELEVATION_THRESHOLD = 0.02
        self.TORSO_TILT_THRESHOLD = 0.03
        self.ELBOW_BEND_THRESHOLD = 150.0
        self.WRIST_DEVIATION_THRESHOLD = 0.04

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
            l_elbow = landmarks[lm.LEFT_ELBOW.value]
            l_wrist = landmarks[lm.LEFT_WRIST.value]
            l_hip = landmarks[lm.LEFT_HIP.value]
            r_hip = landmarks[lm.RIGHT_HIP.value]
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
        except Exception:
            self.add_critical("Left arm or posture landmarks not visible.")
            return self.build_response()

        abduction_angle = self.calculate_angle([l_hip.x, l_hip.y], [l_shoulder.x, l_shoulder.y], [l_elbow.x, l_elbow.y])

        # Shoulder elevation (shrug)
        if (l_shoulder.y - r_shoulder.y) < - (self.SHOULDER_ELEVATION_THRESHOLD * 2):
            self.add_critical("Severe shoulder shrug.")
        elif (l_shoulder.y - r_shoulder.y) < - self.SHOULDER_ELEVATION_THRESHOLD:
            self.add_minor("Avoid lifting your shoulder; keep it relaxed.")

        # Torso tilt
        torso_tilt = abs(l_shoulder.x - r_shoulder.x)
        if torso_tilt > (self.TORSO_TILT_THRESHOLD * 2):
            self.add_critical("Excessive torso lean.")
        elif torso_tilt > self.TORSO_TILT_THRESHOLD:
            self.add_minor("Keep your torso upright; avoid leaning sideways.")

        # Elbow bend
        elbow_angle = self.calculate_angle([l_shoulder.x, l_shoulder.y], [l_elbow.x, l_elbow.y], [l_wrist.x, l_wrist.y])
        if elbow_angle < (self.ELBOW_BEND_THRESHOLD - 20):
            self.add_critical("Elbow bending too much.")
        elif elbow_angle < self.ELBOW_BEND_THRESHOLD:
            self.add_minor("Maintain slight bend; avoid excessive elbow bend.")

        # Wrist alignment
        wrist_drift = abs(l_wrist.x - l_elbow.x)
        if wrist_drift > (self.WRIST_DEVIATION_THRESHOLD * 2):
            self.add_critical("Severe wrist deviation.")
        elif wrist_drift > self.WRIST_DEVIATION_THRESHOLD:
            self.add_minor("Keep your wrist aligned with your elbow.")

        if abduction_angle > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif abduction_angle < self.LOWER_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()


class StandingArmAbductionRightLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 75.0
        self.LOWER_THRESHOLD = 45.0
        self.SHOULDER_ELEVATION_THRESHOLD = 0.02
        self.TORSO_TILT_THRESHOLD = 0.03
        self.ELBOW_BEND_THRESHOLD = 150.0
        self.WRIST_DEVIATION_THRESHOLD = 0.04

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
            r_elbow = landmarks[lm.RIGHT_ELBOW.value]
            r_wrist = landmarks[lm.RIGHT_WRIST.value]
            r_hip = landmarks[lm.RIGHT_HIP.value]
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
        except Exception:
            self.add_critical("Right arm or posture landmarks not visible.")
            return self.build_response()

        abduction_angle = self.calculate_angle([r_hip.x, r_hip.y], [r_shoulder.x, r_shoulder.y], [r_elbow.x, r_elbow.y])

        if (r_shoulder.y - l_shoulder.y) < - (self.SHOULDER_ELEVATION_THRESHOLD * 2):
            self.add_critical("Severe shoulder shrug.")
        elif (r_shoulder.y - l_shoulder.y) < - self.SHOULDER_ELEVATION_THRESHOLD:
            self.add_minor("Avoid lifting your shoulder; keep it relaxed.")

        torso_tilt = abs(r_shoulder.x - l_shoulder.x)
        if torso_tilt > (self.TORSO_TILT_THRESHOLD * 2):
            self.add_critical("Excessive torso lean.")
        elif torso_tilt > self.TORSO_TILT_THRESHOLD:
            self.add_minor("Keep your torso upright; avoid leaning sideways.")

        elbow_angle = self.calculate_angle([r_shoulder.x, r_shoulder.y], [r_elbow.x, r_elbow.y], [r_wrist.x, r_wrist.y])
        if elbow_angle < (self.ELBOW_BEND_THRESHOLD - 20):
            self.add_critical("Elbow bending too much.")
        elif elbow_angle < self.ELBOW_BEND_THRESHOLD:
            self.add_minor("Maintain slight bend; avoid excessive elbow bend.")

        wrist_dev = abs(r_wrist.x - r_elbow.x)
        if wrist_dev > (self.WRIST_DEVIATION_THRESHOLD * 2):
            self.add_critical("Severe wrist deviation.")
        elif wrist_dev > self.WRIST_DEVIATION_THRESHOLD:
            self.add_minor("Keep your wrist aligned with your elbow.")

        if abduction_angle > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif abduction_angle < self.LOWER_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()