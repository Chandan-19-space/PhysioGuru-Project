from .base import ExerciseLogic

class PendulumShoulderSwingLeftLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.SWING_UP_THRESHOLD = -0.04
        self.SWING_DOWN_THRESHOLD = 0.04
        self.SHOULDER_RISE_THRESHOLD = 0.02
        self.ELBOW_BEND_THRESHOLD = 25.0
        self.TORSO_MOVEMENT_THRESHOLD = 0.03
        self._wrist_baseline_y = None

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
        except Exception:
            self.add_critical("Left arm or upper body not visible.")
            return self.build_response()

        if self._wrist_baseline_y is None:
            self._wrist_baseline_y = l_wrist.y
        else:
            # Slow baseline adaptation avoids canceling swing amplitude.
            self._wrist_baseline_y = (0.98 * self._wrist_baseline_y) + (0.02 * l_wrist.y)
        wrist_delta = l_wrist.y - self._wrist_baseline_y

        # Checks
        if abs(l_shoulder.y - r_shoulder.y) > (self.SHOULDER_RISE_THRESHOLD * 2):
            self.add_critical("Shoulder elevation too large — relax shoulder.")
        elif abs(l_shoulder.y - r_shoulder.y) > self.SHOULDER_RISE_THRESHOLD:
            self.add_minor("Relax your shoulder; let the arm hang freely.")

        elbow_angle = self.calculate_angle([l_shoulder.x, l_shoulder.y], [l_elbow.x, l_elbow.y], [l_wrist.x, l_wrist.y])
        if elbow_angle < (self.ELBOW_BEND_THRESHOLD * 0.5):
            self.add_critical("Elbow bent too much for a pendulum swing.")
        elif elbow_angle < self.ELBOW_BEND_THRESHOLD:
            self.add_minor("Keep your arm relaxed and straight.")

        torso_shift = abs(l_shoulder.x - l_hip.x)
        if torso_shift > (self.TORSO_MOVEMENT_THRESHOLD * 2):
            self.add_critical("Excessive torso movement.")
        elif torso_shift > self.TORSO_MOVEMENT_THRESHOLD:
            self.add_minor("Keep your torso steady; let only your arm swing.")

        # Rep Counting Logic
        if wrist_delta < self.SWING_UP_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif wrist_delta > self.SWING_DOWN_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()


class PendulumShoulderSwingRightLogic(ExerciseLogic):
    initial_stage = "down"

    def __init__(self):
        super().__init__()
        self.SWING_UP_THRESHOLD = -0.04
        self.SWING_DOWN_THRESHOLD = 0.04
        self.SHOULDER_RISE_THRESHOLD = 0.02
        self.ELBOW_BEND_THRESHOLD = 25.0
        self.TORSO_MOVEMENT_THRESHOLD = 0.03
        self._wrist_baseline_y = None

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
        except Exception:
            self.add_critical("Right arm or upper body not visible.")
            return self.build_response()

        if self._wrist_baseline_y is None:
            self._wrist_baseline_y = r_wrist.y
        else:
            self._wrist_baseline_y = (0.98 * self._wrist_baseline_y) + (0.02 * r_wrist.y)
        wrist_delta = r_wrist.y - self._wrist_baseline_y

        if abs(r_shoulder.y - l_shoulder.y) > (self.SHOULDER_RISE_THRESHOLD * 2):
            self.add_critical("Shoulder elevation too large.")
        elif abs(r_shoulder.y - l_shoulder.y) > self.SHOULDER_RISE_THRESHOLD:
            self.add_minor("Relax your shoulder; let the arm hang freely.")

        elbow_angle = self.calculate_angle([r_shoulder.x, r_shoulder.y], [r_elbow.x, r_elbow.y], [r_wrist.x, r_wrist.y])
        if elbow_angle < (self.ELBOW_BEND_THRESHOLD * 0.5):
            self.add_critical("Elbow bent too much for pendulum swing.")
        elif elbow_angle < self.ELBOW_BEND_THRESHOLD:
            self.add_minor("Keep your arm relaxed and straight.")

        torso_shift = abs(r_shoulder.x - r_hip.x)
        if torso_shift > (self.TORSO_MOVEMENT_THRESHOLD * 2):
            self.add_critical("Excessive torso movement.")
        elif torso_shift > self.TORSO_MOVEMENT_THRESHOLD:
            self.add_minor("Keep your torso steady; let only your arm swing.")

        if wrist_delta < self.SWING_UP_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif wrist_delta > self.SWING_DOWN_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()