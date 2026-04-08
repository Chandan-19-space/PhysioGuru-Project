from .base import ExerciseLogic

class LungesLogic(ExerciseLogic):
    initial_stage = "up"

    def __init__(self):
        super().__init__()
        self.LUNGE_DOWN_THRESHOLD = 125.0
        self.LUNGE_UP_THRESHOLD = 155.0
        self.FRONT_KNEE_ANGLE_RANGE = (80.0, 130.0)
        self.BACK_KNEE_ANGLE_RANGE = (80.0, 130.0)
        self.TORSO_UPRIGHT_ANGLE = 75.0
        self.KNEE_OVER_TOE_THRESHOLD_X = 0.05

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

        # Determine front leg by which knee is currently more flexed.
        left_knee_angle = self.calculate_angle(
            [l_hip.x, l_hip.y], [l_knee.x, l_knee.y], [l_ankle.x, l_ankle.y]
        )
        right_knee_angle = self.calculate_angle(
            [r_hip.x, r_hip.y], [r_knee.x, r_knee.y], [r_ankle.x, r_ankle.y]
        )

        if left_knee_angle <= right_knee_angle:
            front_hip, front_knee, front_ankle = l_hip, l_knee, l_ankle
            back_hip, back_knee, back_ankle = r_hip, r_knee, r_ankle
            front_shoulder = l_shoulder
        else:
            front_hip, front_knee, front_ankle = r_hip, r_knee, r_ankle
            back_hip, back_knee, back_ankle = l_hip, l_knee, l_ankle
            front_shoulder = r_shoulder

        front_knee_angle = self.calculate_angle(
            [front_hip.x, front_hip.y], [front_knee.x, front_knee.y], [front_ankle.x, front_ankle.y]
        )
        back_knee_angle = self.calculate_angle(
            [back_hip.x, back_hip.y], [back_knee.x, back_knee.y], [back_ankle.x, back_ankle.y]
        )
        torso_angle = self.calculate_angle(
            [front_shoulder.x, front_shoulder.y], [front_hip.x, front_hip.y], [front_knee.x, front_knee.y]
        )

        if self.stage == "down":
            min_front, max_front = self.FRONT_KNEE_ANGLE_RANGE
            if front_knee_angle > max_front + 10:
                self.add_critical("Front knee not bent enough — lower more.")
            elif front_knee_angle > max_front:
                self.add_minor("Bend your front knee more.")
            elif front_knee_angle < min_front - 10:
                self.add_critical("Front knee over-bent.")
            elif front_knee_angle < min_front:
                self.add_minor("Reduce front knee bend slightly.")

            min_back, max_back = self.BACK_KNEE_ANGLE_RANGE
            if back_knee_angle > max_back + 10:
                self.add_critical("Back knee not low enough.")
            elif back_knee_angle > max_back:
                self.add_minor("Lower your back knee slightly.")

            if torso_angle < (self.TORSO_UPRIGHT_ANGLE - 10):
                self.add_critical("Too much torso forward lean.")
            elif torso_angle < self.TORSO_UPRIGHT_ANGLE:
                self.add_minor("Keep your torso upright.")

            if front_knee.x < front_ankle.x - self.KNEE_OVER_TOE_THRESHOLD_X:
                self.add_minor("Don't let your front knee pass your toes.")

        if front_knee_angle < self.LUNGE_DOWN_THRESHOLD and self.stage in ["start", "up"]:
            self.stage = "down"
        elif front_knee_angle > self.LUNGE_UP_THRESHOLD and self.stage == "down":
            self.stage = "up"
            self._finalize_rep()

        return self.build_response()