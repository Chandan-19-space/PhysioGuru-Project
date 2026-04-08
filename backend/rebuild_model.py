import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv1D, MaxPooling1D, LSTM, Dropout, Dense

MODEL_PATH = "app/models/cnn_lstm_pose_model.h5"
NEW_PATH = "app/models/converted_model.keras"

# Rebuild EXACT architecture
model = Sequential([
    Conv1D(64, 3, activation='relu', input_shape=(30, 132)),
    MaxPooling1D(pool_size=2),
    LSTM(64),
    Dropout(0.5),
    Dense(64, activation='relu'),
    Dense(32, activation='relu'),
    Dense(19, activation='softmax')  # ⚠️ adjust if needed
])

print("Model rebuilt. Loading weights...")

model.load_weights(MODEL_PATH)

print("✅ Weights loaded successfully!")

model.save(NEW_PATH)

print(f"🎉 Model saved to: {NEW_PATH}")