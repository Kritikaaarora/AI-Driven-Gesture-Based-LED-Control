import cv2
import mediapipe as mp
import serial
import time
import os

# -------------------------------
# Arduino Serial Communication
# -------------------------------
arduino = serial.Serial(
    port='COM3',
    baudrate=9600,
    timeout=1
)

time.sleep(2)

# -------------------------------
# MediaPipe Hand Landmarker
# -------------------------------
MODEL_PATH = "hand_landmarker.task"

if not os.path.exists(MODEL_PATH):
    print("ERROR: hand_landmarker.task not found!")
    print("Put the model file in the same folder as pyem.py")
    arduino.close()
    exit()

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path=MODEL_PATH
    ),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5
)

landmarker = HandLandmarker.create_from_options(options)

# -------------------------------
# Detect fingers
# -------------------------------
def detect_fingers(hand_landmarks):

    finger_states = [0, 0, 0, 0, 0]

    # Thumb
    # Using x-coordinate because thumb opens sideways
    if hand_landmarks[4].x < hand_landmarks[3].x:
        finger_states[0] = 1

    # Index
    if hand_landmarks[8].y < hand_landmarks[6].y:
        finger_states[1] = 1

    # Middle
    if hand_landmarks[12].y < hand_landmarks[10].y:
        finger_states[2] = 1

    # Ring
    if hand_landmarks[16].y < hand_landmarks[14].y:
        finger_states[3] = 1

    # Pinky
    if hand_landmarks[20].y < hand_landmarks[18].y:
        finger_states[4] = 1

    return finger_states


# -------------------------------
# Camera
# -------------------------------
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Could not open camera.")
    landmarker.close()
    arduino.close()
    exit()

start_time = time.time()

print("Camera started!")
print("Show your hand.")
print("Press ESC to exit.")

# -------------------------------
# Main Loop
# -------------------------------
while cap.isOpened():

    success, frame = cap.read()

    if not success:
        print("Could not read camera frame.")
        break

    # Mirror camera
    frame = cv2.flip(frame, 1)

    # OpenCV BGR -> RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Convert to MediaPipe Image
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )

    # Timestamp in milliseconds
    timestamp_ms = int((time.time() - start_time) * 1000)

    # Detect hand
    result = landmarker.detect_for_video(
        mp_image,
        timestamp_ms
    )

    # If a hand is detected
    if result.hand_landmarks:

        hand = result.hand_landmarks[0]

        # Detect fingers
        fingers_state = detect_fingers(hand)

        # Send 5 bytes to Arduino
        arduino.write(bytes(fingers_state))

        print("Fingers State:", fingers_state)

        # Draw landmarks
        for landmark in hand:

            x = int(landmark.x * frame.shape[1])
            y = int(landmark.y * frame.shape[0])

            cv2.circle(
                frame,
                (x, y),
                5,
                (0, 255, 0),
                -1
            )

    # Show camera
    cv2.imshow("Hand Tracking", frame)

    # ESC key
    if cv2.waitKey(5) & 0xFF == 27:
        break


# -------------------------------
# Cleanup
# -------------------------------
cap.release()
cv2.destroyAllWindows()

landmarker.close()
arduino.close()

print("Program stopped.")