import cv2

# 1. Open webcam
capture_frame = cv2.VideoCapture(0)

while True:
    # 2. Capture frame
    ret, frame = capture_frame.read()
    if not ret:
        break

    # 3. Display frame
    cv2.imshow("Webcam", frame)

    # 4. Stop on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 5. Release resources
capture_frame.release()
cv2.destroyAllWindows()
