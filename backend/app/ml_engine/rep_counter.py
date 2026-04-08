# Import specific exercise classes from the subfolder
from .exercises.seated_leg_raise import SeatedLegRaiseLeftLogic, SeatedLegRaiseRightLogic
from .exercises.assisted_seated_leg_raise import AssistedSeatedLegRaiseLeftLogic, AssistedSeatedLegRaiseRightLogic
from .exercises.supine_straight_leg_raise import SupineStraightLegRaiseLeftLogic, SupineStraightLegRaiseRightLogic
from .exercises.supine_heel_slide import SupineHeelSlideLeftLogic, SupineHeelSlideRightLogic
from .exercises.seated_arm_raise import SeatedArmRaiseLeftLogic, SeatedArmRaiseRightLogic
from .exercises.standing_arm_abduction import StandingArmAbductionLeftLogic, StandingArmAbductionRightLogic
from .exercises.band_shoulder_rotation import BandShoulderExternalRotationLeftLogic, BandShoulderExternalRotationRightLogic
from .exercises.pendulum import PendulumShoulderSwingLeftLogic, PendulumShoulderSwingRightLogic
from .exercises.squats import SquatsLogic
from .exercises.lunges import LungesLogic
from .exercises.warrior_pose import WarriorPoseLogic

class RepCounterDispatcher:
    def __init__(self):
        self._logics = self._initialize_logics()

    def _initialize_logics(self):
        # Map the names sent from Frontend (utils/constants.js) to Backend Classes
        return {
            # LEG
            "Seated Leg Raise (Left)": SeatedLegRaiseLeftLogic(),
            "Seated Leg Raise (Right)": SeatedLegRaiseRightLogic(),
            "Assisted Seated Leg Raise (Left)": AssistedSeatedLegRaiseLeftLogic(),
            "Assisted Seated Leg Raise (Right)": AssistedSeatedLegRaiseRightLogic(),
            "Supine Straight Leg Raise (Left)": SupineStraightLegRaiseLeftLogic(),
            "Supine Straight Leg Raise (Right)": SupineStraightLegRaiseRightLogic(),
            "Supine Heel Slide (Left)": SupineHeelSlideLeftLogic(),
            "Supine Heel Slide (Right)": SupineHeelSlideRightLogic(),
            # ARM
            "Seated Arm Raise (Left)": SeatedArmRaiseLeftLogic(),
            "Seated Arm Raise (Right)": SeatedArmRaiseRightLogic(),
            "Standing Arm Abduction with Weight (Left)": StandingArmAbductionLeftLogic(),
            "Standing Arm Abduction with Weight (Right)": StandingArmAbductionRightLogic(),
            "Band Shoulder External Rotation (Left)": BandShoulderExternalRotationLeftLogic(),
            "Band Shoulder External Rotation (Right)": BandShoulderExternalRotationRightLogic(),
            "Pendulum Shoulder Swing (Left)": PendulumShoulderSwingLeftLogic(),
            "Pendulum Shoulder Swing (Right)": PendulumShoulderSwingRightLogic(),
            # ADVANCED
            "Squats": SquatsLogic(),
            "Lunges": LungesLogic(),
            "Warrior Pose": WarriorPoseLogic(),
        }

    def get_logic(self, exercise_name):
        return self._logics.get(exercise_name)

    def set_session_targets(self, exercise_name, reps, sets):
        logic = self.get_logic(exercise_name)
        if logic:
            logic.set_targets(reps, sets)
            logic.full_reset()

    def reset_for_next_set(self, exercise_name):
        logic = self.get_logic(exercise_name)
        if logic:
            logic.increment_set()

    def process(self, landmarks, exercise_name: str):
        logic = self.get_logic(exercise_name)
        if logic:
            return logic.process_landmarks(landmarks)
        else:
            return {
                "counter": 0,
                "target_reps": 0,
                "sets_completed": 0,
                "target_sets": 0,
                "stage": "unknown",
                "feedback": [f"Logic for '{exercise_name}' not found."],
                "accuracy": 0.0,
                "session_complete": False
            }