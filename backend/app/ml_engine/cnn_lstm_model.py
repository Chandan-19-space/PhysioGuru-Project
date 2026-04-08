import numpy as np
import tensorflow as tf
import os
import pickle
from collections import deque
from app.ml_engine.pose_tracker import PoseTracker

class PoseClassifier:
    def __init__(self, model_path="app/models/converted_model.keras", label_path="app/models/labels.pkl"):
        self.model = None
        self.classes = []
        self.tracker = PoseTracker()
        
        # Sliding Window Buffer (Sequence Length = 30 frames)
        self.sequence_length = 30
        self.sequence_buffer = deque(maxlen=self.sequence_length)
        
        # Load Model & Labels
        self._load_model(model_path, label_path)

    def _load_model(self, model_path, label_path):
        try:
            if os.path.exists(model_path):
                self.model = tf.keras.models.load_model(model_path)
                print("✅ CNN-LSTM Model loaded successfully.")
            else:
                print(f"⚠️ Warning: Model file not found at {model_path}. Prediction will be disabled.")

            if os.path.exists(label_path):
                with open(label_path, "rb") as f:
                    self.classes = pickle.load(f)
            else:
                print("⚠️ Warning: Label file not found.")
                
        except Exception as e:
            print(f"❌ Error loading ML model: {e}")

    def predict(self, landmarks):
        """
        Args:
            landmarks: MediaPipe pose landmarks object.
        Returns:
            label (str): Predicted exercise name (e.g., "Squats")
            confidence (float): Probability score (0.0 - 1.0)
        """
        if not self.model or not landmarks:
            return "Unknown", 0.0

        # 1. Extract features (flat vector of 132)
        features = self.tracker.extract_features(landmarks)
        
        # 2. Add to buffer
        self.sequence_buffer.append(features)
        
        # 3. Predict ONLY if we have enough frames (30)
        if len(self.sequence_buffer) == self.sequence_length:
            # Convert buffer to numpy array -> Shape (1, 30, 132)
            input_sequence = np.expand_dims(list(self.sequence_buffer), axis=0)
            
            # Run Inference
            prediction = self.model.predict(input_sequence, verbose=0)[0]
            class_idx = np.argmax(prediction)
            confidence = float(prediction[class_idx])
            
            predicted_label = self.classes[class_idx]
            
            # Threshold Check
            if confidence > 0.75:
                return predicted_label, confidence
            else:
                return "Analyzing...", confidence
        
        return "Buffering...", 0.0

    def reset_sequence(self):
        """Clear buffered frames when session/exercise context changes."""
        self.sequence_buffer.clear()