import cv2
import numpy as np
capture_frame = cv2.VideoCapture(0)
while True:
    ret, frame = capture_frame.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_blue = np.array([100, 150, 50])
    upper_blue = np.array([140, 255, 255])
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )
    if contours:
        # Largest contour
        largest_contour = max(contours, key=cv2.contourArea)

        # Bounding box
        x, y, w, h = cv2.boundingRect(largest_contour)

        # Center point
        center_x = x + w // 2
        center_y = y + h // 2

        # Draw rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Draw center point
        cv2.circle(
            frame,
            (center_x, center_y),
            5,
            (0, 0, 255),
            -1
        )

    # Show windows
    cv2.imshow("Original Frame", frame)
    cv2.imshow("Mask", mask)

 # Exit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


capture_frame.release()
cv2.destroyAllWindows()
