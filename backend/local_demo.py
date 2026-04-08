import cv2
import mediapipe as mp
import numpy as np

# ---------------------------------------------------------------------
# 1. BASE LOGIC & EXERCISE CLASSES
# ---------------------------------------------------------------------
class ExerciseLogic:
    def __init__(self):
        self.mp_pose = mp.solutions.pose.PoseLandmark
        self.counter = 0
        self.stage = "start"
        self.critical_errors = []
        self.minor_feedback = []
        self.last_accuracy = 0
        self._minor_penalty_points = 10

    def calculate_angle(self, a, b, c):
        a = np.array(a)
        b = np.array(b)
        c = np.array(c)
        radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
        angle = np.abs(radians*180.0/np.pi)
        if angle > 180.0: angle = 360-angle
        return angle

    def add_critical(self, msg):
        if msg and msg not in self.critical_errors:
            self.critical_errors.append(msg)

    def add_minor(self, msg):
        if msg and msg not in self.minor_feedback:
            self.minor_feedback.append(msg)

    def _finalize_rep(self):
        if not self.critical_errors:
            self.counter += 1
            self.last_accuracy = 100 - (len(self.minor_feedback) * self._minor_penalty_points)
            self.last_accuracy = max(0, self.last_accuracy)
        else:
            self.last_accuracy = 0

    def build_response(self):
        return {
            "counter": self.counter,
            "stage": self.stage,
            "feedback": self.critical_errors + self.minor_feedback,
            "accuracy": self.last_accuracy
        }

class SeatedArmRaiseLeftLogic(ExerciseLogic):
    initial_stage = "down"
    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 40.0
        self.DOWN_THRESHOLD = 20.0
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
            self.add_critical("Body not fully visible")
            return self.build_response()

        flexion_angle = self.calculate_angle([l_shoulder.x, l_shoulder.y], [l_elbow.x, l_elbow.y], [l_wrist.x, l_wrist.y])
        elbow_angle = self.calculate_angle([l_shoulder.x, l_shoulder.y], [l_elbow.x, l_elbow.y], [l_wrist.x, l_wrist.y])
        raise_angle = self.calculate_angle([l_hip.x, l_hip.y], [l_shoulder.x, l_shoulder.y], [l_elbow.x, l_elbow.y])

        if elbow_angle < self.ELBOW_STRAIGHT_THRESHOLD:
            self.add_minor("Straighten elbow")

        if (r_shoulder.y - l_shoulder.y) > self.SHOULDER_ELEVATION_THRESHOLD:
            self.add_minor("Relax shoulder (shrugging)")

        if abs(l_shoulder.x - l_hip.x) > self.TORSO_STABILITY_THRESHOLD:
            self.add_minor("Sit upright")

        if raise_angle > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif raise_angle < self.DOWN_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()

class SeatedArmRaiseRightLogic(ExerciseLogic):
    initial_stage = "down"
    def __init__(self):
        super().__init__()
        self.RAISE_THRESHOLD = 40.0
        self.DOWN_THRESHOLD = 20.0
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
            self.add_critical("Body not fully visible")
            return self.build_response()

        elbow_angle = self.calculate_angle([r_shoulder.x, r_shoulder.y], [r_elbow.x, r_elbow.y], [r_wrist.x, r_wrist.y])
        raise_angle = self.calculate_angle([r_hip.x, r_hip.y], [r_shoulder.x, r_shoulder.y], [r_elbow.x, r_elbow.y])

        if elbow_angle < self.ELBOW_STRAIGHT_THRESHOLD:
            self.add_minor("Straighten elbow")

        if (l_shoulder.y - r_shoulder.y) > self.SHOULDER_ELEVATION_THRESHOLD:
            self.add_minor("Relax shoulder")

        if abs(r_shoulder.x - r_hip.x) > self.TORSO_STABILITY_THRESHOLD:
            self.add_minor("Sit upright")

        if raise_angle > self.RAISE_THRESHOLD and self.stage in ["down", "start"]:
            self.stage = "up"
        elif raise_angle < self.DOWN_THRESHOLD and self.stage == "up":
            self.stage = "down"
            self._finalize_rep()

        return self.build_response()

# ---------------------------------------------------------------------
# 2. UI HELPER FUNCTIONS
# ---------------------------------------------------------------------
def draw_text_box(img, text, x, y, font_scale=0.8, text_color=(255, 255, 255), box_color=(0, 0, 0), thickness=2):
    """Draws text with a background box for better visibility."""
    font = cv2.FONT_HERSHEY_SIMPLEX
    (w, h), baseline = cv2.getTextSize(text, font, font_scale, thickness)
    
    # Draw box
    cv2.rectangle(img, (x - 5, y - h - 10), (x + w + 10, y + 5), box_color, -1)
    # Draw border
    cv2.rectangle(img, (x - 5, y - h - 10), (x + w + 10, y + 5), (255, 255, 255), 1)
    # Draw text
    cv2.putText(img, text, (x, y), font, font_scale, text_color, thickness, cv2.LINE_AA)

# ---------------------------------------------------------------------
# 3. MAIN EXECUTION
# ---------------------------------------------------------------------
def main():
    mp_pose = mp.solutions.pose
    mp_drawing = mp.solutions.drawing_utils
    
    logic_left = SeatedArmRaiseLeftLogic()
    logic_right = SeatedArmRaiseRightLogic()
    
    current_mode = "left"
    current_logic = logic_left

    cap = cv2.VideoCapture(0)
    
    # 1. FORCE HD RESOLUTION (Better for Full Screen)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    # 2. SETUP FULL SCREEN WINDOW
    window_name = "PhysioGuru Test - Seated Arm Raise"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.setWindowProperty(window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret: break

            # Mirror and get dimensions
            frame = cv2.flip(frame, 1)
            h, w, _ = frame.shape
            
            # MediaPipe Processing
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False
            results = pose.process(image)
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

            stats = {}
            
            if results.pose_landmarks:
                # Draw Skeleton with thicker lines
                mp_drawing.draw_landmarks(
                    image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS,
                    mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
                    mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=2)
                )
                
                # Run Logic
                landmarks = results.pose_landmarks.landmark
                stats = current_logic.process_landmarks(landmarks)

            # --- HUD RENDERING ---

            # A. HEADER BAR (Mode Selection)
            cv2.rectangle(image, (0, 0), (w, 80), (30, 30, 30), -1)
            cv2.line(image, (0, 80), (w, 80), (0, 255, 0), 2)
            
            title_text = f"SEATED ARM RAISE: {current_mode.upper()} ARM"
            # Centered Text
            font = cv2.FONT_HERSHEY_SIMPLEX
            text_size = cv2.getTextSize(title_text, font, 1.2, 3)[0]
            text_x = (w - text_size[0]) // 2
            cv2.putText(image, title_text, (text_x, 55), font, 1.2, (255, 255, 255), 3, cv2.LINE_AA)
            
            # Instructions (Small)
            cv2.putText(image, "[L] Left Arm  |  [R] Right Arm  |  [Q] Quit", (20, 30), font, 0.5, (200, 200, 200), 1, cv2.LINE_AA)

            # B. RIGHT SIDE PANEL (Stats)
            panel_w = 220
            cv2.rectangle(image, (w - panel_w, 80), (w, h), (0, 0, 0), -1)
            cv2.line(image, (w - panel_w, 80), (w - panel_w, h), (255, 255, 255), 1)

            # Rep Counter
            reps = stats.get('counter', 0)
            cv2.putText(image, "REPS", (w - 150, 150), font, 0.8, (200, 200, 200), 2)
            cv2.putText(image, str(reps), (w - 160, 220), font, 3.5, (0, 255, 0), 5)

            # Stage
            stage = stats.get('stage', 'start').upper()
            cv2.putText(image, "STAGE", (w - 150, 300), font, 0.6, (200, 200, 200), 1)
            stage_color = (0, 165, 255) if stage == 'UP' else (0, 255, 255)
            cv2.putText(image, stage, (w - 180, 340), font, 1.0, stage_color, 2)

            # Accuracy
            acc = stats.get('accuracy', 0)
            if acc is not None:
                cv2.putText(image, "ACCURACY", (w - 170, 420), font, 0.6, (200, 200, 200), 1)
                acc_color = (0, 0, 255) if acc < 50 else (0, 255, 0)
                cv2.putText(image, f"{int(acc)}%", (w - 160, 470), font, 1.5, acc_color, 3)

            # C. FEEDBACK BANNER (Bottom Center)
            feedbacks = stats.get('feedback', [])
            
            # Always show a status if no errors
            if not feedbacks and results.pose_landmarks:
                feedbacks = ["Good Form!"]
                fb_color = (0, 100, 0) # Dark Green
            elif not results.pose_landmarks:
                feedbacks = ["Body Not Visible"]
                fb_color = (0, 0, 100) # Dark Red
            else:
                fb_color = (0, 69, 255) # Orange/Red for errors

            if feedbacks:
                msg = feedbacks[0] # Show primary message
                # Calculate center position
                font_scale = 1.2
                thickness = 3
                (tw, th), _ = cv2.getTextSize(msg, font, font_scale, thickness)
                
                # Draw Banner Background
                cv2.rectangle(image, (0, h - 100), (w - panel_w, h), fb_color, -1)
                cv2.line(image, (0, h - 100), (w - panel_w, h - 100), (255,255,255), 1)
                
                # Draw Text
                msg_x = (w - panel_w - tw) // 2
                cv2.putText(image, msg, (msg_x, h - 40), font, font_scale, (255, 255, 255), thickness, cv2.LINE_AA)

            # Show Image
            cv2.imshow(window_name, image)

            # D. KEYBOARD CONTROLS
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == 27: # Q or Esc
                break
            elif key == ord('l'):
                current_mode = "left"
                current_logic = logic_left
            elif key == ord('r'):
                current_mode = "right"
                current_logic = logic_right

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()