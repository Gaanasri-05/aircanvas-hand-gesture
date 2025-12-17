import cv2
import numpy as np
import mediapipe as mp

# Initialize MediaPipe Hand
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# Open webcam
cap = cv2.VideoCapture(0)

# Canvas
canvas = None

# Brush settings
draw_color = (0, 0, 255)   # default RED
brush_thickness = 5

# Previous finger position
prev_x, prev_y = 0, 0

# Color tabs (x1, x2, color)
colors = {
    "BLUE":   ((0, 255, 0), (255, 0, 0)),
    "GREEN":  ((255, 255, 0), (0, 255, 0)),
    "RED":    ((510, 255, 0), (0, 0, 255)),
    "CLEAR":  ((765, 255, 0), None)
}

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    if canvas is None:
        canvas = np.zeros_like(frame)

    # Draw top color tabs
    cv2.rectangle(frame, (0, 0), (255, 60), (255, 0, 0), -1)
    cv2.putText(frame, "BLUE", (70, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.rectangle(frame, (255, 0), (510, 60), (0, 255, 0), -1)
    cv2.putText(frame, "GREEN", (310, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.rectangle(frame, (510, 0), (765, 60), (0, 0, 255), -1)
    cv2.putText(frame, "RED", (600, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.rectangle(frame, (765, 0), (w, 60), (0, 0, 0), -1)
    cv2.putText(frame, "CLEAR", (850, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    # Convert to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks,
                                   mp_hands.HAND_CONNECTIONS)

            # Index finger tip
            x = int(hand_landmarks.landmark[8].x * w)
            y = int(hand_landmarks.landmark[8].y * h)

            # Selection mode (top bar)
            if y < 60:
                if 0 < x < 255:
                    draw_color = (255, 0, 0)
                elif 255 < x < 510:
                    draw_color = (0, 255, 0)
                elif 510 < x < 765:
                    draw_color = (0, 0, 255)
                elif x > 765:
                    canvas = np.zeros_like(frame)

                prev_x, prev_y = 0, 0

            else:
                if prev_x == 0 and prev_y == 0:
                    prev_x, prev_y = x, y

                cv2.line(canvas, (prev_x, prev_y), (x, y),
                         draw_color, brush_thickness)
                prev_x, prev_y = x, y

    else:
        prev_x, prev_y = 0, 0

    # Merge canvas and frame
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(gray, 20, 255, cv2.THRESH_BINARY_INV)
    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)

    frame = cv2.bitwise_and(frame, inv)
    frame = cv2.bitwise_or(frame, canvas)

    cv2.imshow("Air Canvas - Minu", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        cv2.imwrite("my_air_canvas.png", canvas)
        print("Drawing saved as my_air_canvas.png")

    if key == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
