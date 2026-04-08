from .base import ExerciseLogic

class BandShoulderExternalRotationLeftLogic(ExerciseLogic):
    initial_stage = "in"

    def __init__(self):
        super().__init__()
        self.ROTATION_OUT_THRESHOLD = 0.06
        self.ROTATION_IN_THRESHOLD = 0.03
        self.ELBOW_DRIFT_THRESHOLD = 0.03
        self.SHOULDER_ELEVATION_THRESHOLD = 0.02
        self.WRIST_HEIGHT_VARIATION = 0.03

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            l_shoulder = landmarks[lm.LEFT_SHOULDER.value]
            l_elbow = landmarks[lm.LEFT_ELBOW.value]
            l_wrist = landmarks[lm.LEFT_WRIST.value]
            r_wrist = landmarks[lm.RIGHT_WRIST.value]
        except Exception:
            self.add_critical("Upper body or hands not visible.")
            return self.build_response()

        wrist_external_offset = abs(l_wrist.x - l_elbow.x)
        elbow_drift = abs(l_elbow.x - l_shoulder.x)
        shoulder_change = abs(l_shoulder.y - r_wrist.y)
        wrist_change = abs(l_wrist.y - l_elbow.y)

        if elbow_drift > self.ELBOW_DRIFT_THRESHOLD * 2:
            self.add_critical("Elbow moving away from torso — keep it against the body.")
        elif elbow_drift > self.ELBOW_DRIFT_THRESHOLD:
            self.add_minor("Keep your elbow close to your body.")

        if shoulder_change > self.SHOULDER_ELEVATION_THRESHOLD * 2:
            self.add_critical("Shoulder is elevated — relax shoulder.")
        elif shoulder_change > self.SHOULDER_ELEVATION_THRESHOLD:
            self.add_minor("Avoid lifting your shoulder.")

        if wrist_change > self.WRIST_HEIGHT_VARIATION * 2:
            self.add_critical("Wrist moves up/down too much — keep forearm level.")
        elif wrist_change > self.WRIST_HEIGHT_VARIATION:
            self.add_minor("Keep your forearm level — reduce up/down movement.")

        if wrist_external_offset > self.ROTATION_OUT_THRESHOLD and self.stage in ["in", "start"]:
            self.stage = "out"
        elif wrist_external_offset < self.ROTATION_IN_THRESHOLD and self.stage == "out":
            self.stage = "in"
            self._finalize_rep()

        return self.build_response()


class BandShoulderExternalRotationRightLogic(ExerciseLogic):
    initial_stage = "in"

    def __init__(self):
        super().__init__()
        self.ROTATION_OUT_THRESHOLD = 0.06
        self.ROTATION_IN_THRESHOLD = 0.03
        self.ELBOW_DRIFT_THRESHOLD = 0.03
        self.SHOULDER_ELEVATION_THRESHOLD = 0.02
        self.WRIST_HEIGHT_VARIATION = 0.03

    def process_landmarks(self, landmarks):
        self.critical_errors = []
        self.minor_feedback = []
        lm = self.mp_pose
        try:
            r_shoulder = landmarks[lm.RIGHT_SHOULDER.value]
            r_elbow = landmarks[lm.RIGHT_ELBOW.value]
            r_wrist = landmarks[lm.RIGHT_WRIST.value]
            l_wrist = landmarks[lm.LEFT_WRIST.value]
        except Exception:
            self.add_critical("Upper body or hands not visible.")
            return self.build_response()

        wrist_external_offset = abs(r_wrist.x - r_elbow.x)
        elbow_drift = abs(r_elbow.x - r_shoulder.x)
        shoulder_elevation = abs(r_shoulder.y - l_wrist.y)
        wrist_change = abs(r_wrist.y - r_elbow.y)

        if elbow_drift > self.ELBOW_DRIFT_THRESHOLD * 2:
            self.add_critical("Elbow moving away from torso — keep it close.")
        elif elbow_drift > self.ELBOW_DRIFT_THRESHOLD:
            self.add_minor("Keep your elbow tucked close to your body.")

        if shoulder_elevation > self.SHOULDER_ELEVATION_THRESHOLD * 2:
            self.add_critical("Shoulder elevated — relax it.")
        elif shoulder_elevation > self.SHOULDER_ELEVATION_THRESHOLD:
            self.add_minor("Avoid lifting your shoulder.")

        if wrist_change > self.WRIST_HEIGHT_VARIATION * 2:
            self.add_critical("Wrist vertical movement too large.")
        elif wrist_change > self.WRIST_HEIGHT_VARIATION:
            self.add_minor("Keep your forearm level.")

        if wrist_external_offset > self.ROTATION_OUT_THRESHOLD and self.stage in ["in", "start"]:
            self.stage = "out"
        elif wrist_external_offset < self.ROTATION_IN_THRESHOLD and self.stage == "out":
            self.stage = "in"
            self._finalize_rep()

        return self.build_response()