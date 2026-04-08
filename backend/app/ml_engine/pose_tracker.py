import mediapipe as mp
import numpy as np
import cv2

class PoseTracker:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            smooth_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

    def process_frame(self, frame):
        """
        Processes a BGR frame (OpenCV format) and returns landmarks.
        """
        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.pose.process(image_rgb)
        return results

    def extract_features(self, landmarks):
        """
        Flattens 33 landmarks (x, y, z, visibility) into a vector of size 132.
        Matches the input shape expected by the LSTM.
        """
        if not landmarks:
            return np.zeros(132)

        pose_row = []
        for landmark in landmarks.landmark:
            pose_row.append(landmark.x)
            pose_row.append(landmark.y)
            pose_row.append(landmark.z)
            pose_row.append(landmark.visibility)
            
        return np.array(pose_row)