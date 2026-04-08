# from fastapi import APIRouter, WebSocket, WebSocketDisconnect
# import cv2
# import numpy as np
# import base64
# import mediapipe as mp

# # --- Custom ML Engines ---
# from app.ml_engine.rep_counter import RepCounterDispatcher
# from app.ml_engine.cnn_lstm_model import PoseClassifier
# from app.ml_engine.feedback_system import FeedbackSystem

# router = APIRouter()

# # --- Global Initializations ---

# # ✅ FIXED MediaPipe compatibility
# try:
#     mp_pose = mp.solutions.pose
#     mp_drawing = mp.solutions.drawing_utils
#     mp_drawing_styles = mp.solutions.drawing_styles
# except AttributeError:
#     from mediapipe.python.solutions import pose
#     from mediapipe.python.solutions import drawing_utils
#     from mediapipe.python.solutions import drawing_styles

#     mp_pose = pose
#     mp_drawing = drawing_utils
#     mp_drawing_styles = drawing_styles

# # Pose model
# pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

# # ML Components
# dispatcher = RepCounterDispatcher()
# classifier = PoseClassifier()
# feedback_sys = FeedbackSystem()


# @router.websocket("/ws/workout/{client_id}")
# async def workout_websocket(websocket: WebSocket, client_id: str):
#     await websocket.accept()
    
#     # Session State
#     current_exercise = "Squats"
    
#     try:
#         while True:
#             # 1. Receive Data
#             data = await websocket.receive_json()

#             # --- Handle Commands ---
#             if "command" in data:
#                 if data["command"] == "set_exercise":
#                     current_exercise = data["value"]
#                     reps = data.get("reps", 10)
#                     sets = data.get("sets", 3)
#                     dispatcher.set_session_targets(current_exercise, reps, sets)
#                     print(f"Client {client_id} switched to: {current_exercise}")

#                 elif data["command"] == "next_set":
#                     dispatcher.reset_for_next_set(current_exercise)

#                 continue

#             # 2. Process Image Frame
#             if "image" in data:
#                 try:
#                     img_data = base64.b64decode(data["image"].split(',')[1])
#                     nparr = np.frombuffer(img_data, np.uint8)
#                     frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
#                 except Exception:
#                     continue

#                 # 3. MediaPipe Tracking
#                 image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#                 image_rgb.flags.writeable = False
#                 results = pose.process(image_rgb)

#                 response_data = {}

#                 if results.pose_landmarks:
#                     # A. Draw landmarks
#                     mp_drawing.draw_landmarks(
#                         frame,
#                         results.pose_landmarks,
#                         mp_pose.POSE_CONNECTIONS,
#                         landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style()
#                     )

#                     # B. Prediction
#                     predicted_class, conf = classifier.predict(results.pose_landmarks)

#                     # C. Rep Counter
#                     stats = dispatcher.process(results.pose_landmarks, current_exercise)

#                     # D. Feedback
#                     formatted_feedback = feedback_sys.format_live_feedback(stats["feedback"])

#                     # E. Encode frame
#                     _, buffer = cv2.imencode('.jpg', frame, [int(cv2.IMWRITE_JPEG_QUALITY), 50])
#                     processed_image_b64 = base64.b64encode(buffer).decode('utf-8')
#                     processed_image = f"data:image/jpeg;base64,{processed_image_b64}"

#                     # F. Response
#                     response_data = {
#                         "processed_image": processed_image,
#                         "reps": stats["counter"],
#                         "sets": stats["sets_completed"],
#                         "target_reps": stats["target_reps"],
#                         "target_sets": stats["target_sets"],
#                         "stage": stats["stage"],
#                         "accuracy": int(stats["accuracy"]) if stats["accuracy"] is not None else 0,
#                         "feedback": formatted_feedback,
#                         "prediction": predicted_class,
#                         "prediction_conf": float(conf),
#                         "session_complete": stats["session_complete"]
#                     }

#                 else:
#                     response_data = {
#                         "error": "No person detected",
#                         "feedback": [{
#                             "text": "Please step into the frame",
#                             "severity": "high",
#                             "color": "text-red-500"
#                         }]
#                     }

#                 # 4. Send response
#                 await websocket.send_json(response_data)

#     except WebSocketDisconnect:
#         print(f"Client {client_id} disconnected")

#     except Exception as e:
#         print(f"Error in WebSocket: {e}")
#         await websocket.close()
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import cv2
import numpy as np
import base64
from google.protobuf import message_factory as _message_factory

from app.ml_engine.rep_counter import RepCounterDispatcher
from app.ml_engine.cnn_lstm_model import PoseClassifier
from app.ml_engine.feedback_system import FeedbackSystem

router = APIRouter()

# Protobuf compatibility:
# Some MediaPipe/TensorFlow paths call message_factory.GetMessageClass (newer API).
# Older protobuf (e.g., 3.20.x) exposes MessageFactory().GetPrototype instead.
if not hasattr(_message_factory, "GetMessageClass"):
    def _get_message_class_compat(descriptor):
        return _message_factory.MessageFactory().GetPrototype(descriptor)
    _message_factory.GetMessageClass = _get_message_class_compat

import mediapipe as mp

# --- MediaPipe Setup ---
try:
    mp_pose = mp.solutions.pose
    mp_drawing = mp.solutions.drawing_utils
    mp_drawing_styles = mp.solutions.drawing_styles
except AttributeError:
    from mediapipe.python.solutions import pose
    from mediapipe.python.solutions import drawing_utils
    from mediapipe.python.solutions import drawing_styles

    mp_pose = pose
    mp_drawing = drawing_utils
    mp_drawing_styles = drawing_styles

@router.websocket("/ws/workout/{client_id}")
async def workout_websocket(websocket: WebSocket, client_id: str):

    # ✅ IMPORTANT: Accept immediately (prevents 403)
    await websocket.accept()

    print(f"✅ WebSocket connected: {client_id}")

    current_exercise = "Squats"
    pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
    dispatcher = RepCounterDispatcher()
    classifier = PoseClassifier()
    feedback_sys = FeedbackSystem()

    try:
        while True:
            data = await websocket.receive_json()

            # --- COMMAND HANDLING ---
            if "command" in data:
                if data["command"] == "set_exercise":
                    current_exercise = data["value"]
                    reps = data.get("reps", 10)
                    sets = data.get("sets", 3)

                    dispatcher.set_session_targets(current_exercise, reps, sets)
                    classifier.reset_sequence()

                    print(f"Client {client_id} switched to: {current_exercise}")

                elif data["command"] == "next_set":
                    dispatcher.reset_for_next_set(current_exercise)

                continue

            # --- IMAGE PROCESSING ---
            if "image" in data:
                try:
                    img_data = base64.b64decode(data["image"].split(',')[1])
                    nparr = np.frombuffer(img_data, np.uint8)
                    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                except Exception as e:
                    print("Frame decode error:", e)
                    continue

                # MediaPipe
                image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                image_rgb.flags.writeable = False
                results = pose.process(image_rgb)

                if results.pose_landmarks:
                    # Draw
                    mp_drawing.draw_landmarks(
                        frame,
                        results.pose_landmarks,
                        mp_pose.POSE_CONNECTIONS,
                        landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style()
                    )

                    # Prediction
                    predicted_class, conf = classifier.predict(results.pose_landmarks)

                    # Rep counter
                    stats = dispatcher.process(results.pose_landmarks.landmark, current_exercise)

                    # Feedback
                    formatted_feedback = feedback_sys.format_live_feedback(stats["feedback"])

                    # Encode image
                    _, buffer = cv2.imencode('.jpg', frame, [int(cv2.IMWRITE_JPEG_QUALITY), 50])
                    processed_image = f"data:image/jpeg;base64,{base64.b64encode(buffer).decode()}"

                    response = {
                        "processed_image": processed_image,
                        "reps": stats["counter"],
                        "sets": stats["sets_completed"],
                        "target_reps": stats["target_reps"],
                        "target_sets": stats["target_sets"],
                        "stage": stats["stage"],
                        "accuracy": int(stats["accuracy"]) if stats["accuracy"] is not None else 0,
                        "feedback": formatted_feedback,
                        "prediction": predicted_class,
                        "prediction_conf": float(conf),
                        "session_complete": stats["session_complete"]
                    }

                else:
                    response = {
                        "error": "No person detected",
                        "feedback": [{
                            "text": "Please step into the frame",
                            "severity": "high",
                            "color": "text-red-500"
                        }]
                    }

                await websocket.send_json(response)

    except WebSocketDisconnect:
        print(f"❌ Client {client_id} disconnected")
        pose.close()

    except Exception as e:
        print(f"❌ WebSocket Error: {e}")
        pose.close()
        try:
            await websocket.close()
        except:
            pass