import os
import cv2
import numpy as np
import mediapipe as mp
import pickle
import tensorflow as tf
import matplotlib.pyplot as plt
import seaborn as sns

# Added sklearn metrics for detailed evaluation
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Conv1D, MaxPooling1D, Dropout
from tensorflow.keras.utils import to_categorical
from sklearn.model_selection import train_test_split

# --- CONFIGURATION ---
DATASET_PATH = "Datasets"  # Folder containing your exercise subfolders
SEQUENCE_LENGTH = 30       # Frames per sequence (approx 1 sec)
OUTPUT_MODEL_PATH = "app/models/cnn_lstm_pose_model.h5"
OUTPUT_LABEL_PATH = "app/models/labels.pkl"
CONFUSION_MATRIX_PATH = "app/models/confusion_matrix.png" 
METRICS_OUTPUT_PATH = "app/models/evaluation_metrics.txt" # Name of the text report file

# Mapping Folder Names (from Image) to Clean UI Names (for Frontend)
NAME_MAPPING = {
    "Assisted_seated_leg_raise_Left": "Assisted Seated Leg Raise (Left)",
    "Assisted_seated_leg_raise_Right": "Assisted Seated Leg Raise (Right)",
    "Band_shoulder_external_rotation_Left": "Band Shoulder External Rotation (Left)",
    "Band_shoulder_external_rotation_Right": "Band Shoulder External Rotation (Right)",
    "Lunges": "Lunges",
    "Pendulum_shoulder_swing_Left": "Pendulum Shoulder Swing (Left)",
    "Pendulum_shoulder_swing_Right": "Pendulum Shoulder Swing (Right)",
    "Seated_arm_raise_Left": "Seated Arm Raise (Left)",
    "Seated_arm_raise_Right": "Seated Arm Raise (Right)",
    "Seated_leg_raise_Left": "Seated Leg Raise (Left)",
    "Seated_leg_raise_Right": "Seated Leg Raise (Right)",
    "Squats": "Squats",
    "Standing_arm_abduction_with_weight_Left": "Standing Arm Abduction with Weight (Left)",
    "Standing_arm_abduction_with_weight_Right": "Standing Arm Abduction with Weight (Right)",
    "Supine_heel_slide_Left": "Supine Heel Slide (Left)",
    "Supine_heel_slide_Right": "Supine Heel Slide (Right)",
    "Supine_straight_leg_raise_Left": "Supine Straight Leg Raise (Left)",
    "Supine_straight_leg_raise_Right": "Supine Straight Leg Raise (Right)",
    "WarriorPose": "Warrior Pose"
}

# --- 1. DATA EXTRACTION ---
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=False, min_detection_confidence=0.5)

def extract_keypoints(results):
    if not results.pose_landmarks:
        return np.zeros(132) # 33 * 4
    pose_row = []
    for lm in results.pose_landmarks.landmark:
        pose_row.extend([lm.x, lm.y, lm.z, lm.visibility])
    return np.array(pose_row)

sequences, labels = [], []
actions = [] # This will store the unique class names in order

print("Starting Data Extraction...")

# Loop through all folders in Datasets
if not os.path.exists(DATASET_PATH):
    print(f"Error: {DATASET_PATH} folder not found.")
    exit()

folder_list = os.listdir(DATASET_PATH)

for folder_name in folder_list:
    if folder_name not in NAME_MAPPING:
        continue
        
    action_name = NAME_MAPPING[folder_name]
    if action_name not in actions:
        actions.append(action_name)
        
    print(f"Processing: {action_name}")
    
    folder_path = os.path.join(DATASET_PATH, folder_name)
    video_files = [f for f in os.listdir(folder_path) if f.endswith('.mp4')]
    
    for video_file in video_files:
        cap = cv2.VideoCapture(os.path.join(folder_path, video_file))
        video_frames = []
        
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret: break
            
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(image)
            keypoints = extract_keypoints(results)
            video_frames.append(keypoints)
            
        cap.release()
        
        # Create Sequences (Sliding Window)
        # Only take videos that are at least 30 frames
        if len(video_frames) >= SEQUENCE_LENGTH:
            # Stride of 5 to create more data
            for i in range(0, len(video_frames) - SEQUENCE_LENGTH, 5):
                window = video_frames[i : i + SEQUENCE_LENGTH]
                sequences.append(window)
                labels.append(action_name)

print(f"Data Extracted. Total Sequences: {len(sequences)}")

# --- 2. PREPROCESSING ---
X = np.array(sequences)
# Encode Labels
label_map = {label:num for num, label in enumerate(actions)}
y = to_categorical([label_map[label] for label in labels]).astype(int)

# Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1)

# --- 3. BUILD MODEL ---
model = Sequential()
# CNN Layers
model.add(Conv1D(filters=64, kernel_size=3, activation='relu', input_shape=(30, 132)))
model.add(MaxPooling1D(pool_size=2))
model.add(Dropout(0.2))
# LSTM Layers
model.add(LSTM(64, return_sequences=False, activation='relu'))
model.add(Dense(64, activation='relu'))
model.add(Dense(32, activation='relu'))
# Output Layer
model.add(Dense(len(actions), activation='softmax'))

model.compile(optimizer='Adam', loss='categorical_crossentropy', metrics=['categorical_accuracy'])

# --- 4. TRAIN ---
print("Training Model...")
model.fit(X_train, y_train, epochs=100, batch_size=32) # Adjust epochs as needed

# --- 5. SAVE MODEL ---
if not os.path.exists("app/models"):
    os.makedirs("app/models")

model.save(OUTPUT_MODEL_PATH)
with open(OUTPUT_LABEL_PATH, 'wb') as f:
    pickle.dump(actions, f)

print(f"Model saved to {OUTPUT_MODEL_PATH}")

# --- 6. EVALUATE & VISUALIZE (CONFUSION MATRIX) ---
print("Generating Evaluation Metrics...")

# Get predictions for the test set
y_pred_probs = model.predict(X_test)
y_pred = np.argmax(y_pred_probs, axis=1)
y_true = np.argmax(y_test, axis=1)

# Calculate the Confusion Matrix
cm = confusion_matrix(y_true, y_pred)

# Plotting Confusion Matrix
plt.figure(figsize=(16, 14)) # Large figure size for 19 classes
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=actions, yticklabels=actions)

plt.xlabel('Predicted Label')
plt.ylabel('True Label')
plt.title('Confusion Matrix - CNN-LSTM Pose Classification')
plt.xticks(rotation=45, ha='right') # Rotate x labels for readability
plt.yticks(rotation=0)
plt.tight_layout()

# Save the image
plt.savefig(CONFUSION_MATRIX_PATH)
print(f"Confusion Matrix saved as {CONFUSION_MATRIX_PATH}")

# --- 7. GENERATE TEXT REPORT (PRECISION, RECALL, F1) ---
print("Calculating Detailed Metrics...")

# Generate standard classification report string
metrics_report = classification_report(y_true, y_pred, target_names=actions)
overall_accuracy = accuracy_score(y_true, y_pred)

# Write to text file
with open(METRICS_OUTPUT_PATH, "w") as f:
    f.write("PhysioGuru AI Model - Evaluation Report\n")
    f.write("=======================================\n\n")
    f.write(f"Total Test Samples: {len(y_true)}\n")
    f.write(f"Overall Accuracy:   {overall_accuracy * 100:.2f}%\n\n")
    f.write("Detailed Metrics (Precision, Recall, F1-Score):\n")
    f.write("-----------------------------------------------\n")
    f.write(metrics_report)
    f.write("\n")
    f.write("Confusion Matrix data matches 'confusion_matrix.png'.\n")

print(f"Detailed Evaluation Report saved to {METRICS_OUTPUT_PATH}")