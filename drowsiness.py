import cv2
import serial
import time

# Arduino connection
arduino = serial.Serial('COM4', 9600)
time.sleep(2)

# Camera
cap = cv2.VideoCapture(0)

# Load cascades
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')

sleep_counter = 0
awake_counter = 0

state = "AWAKE"
last_state = "AWAKE"

while True:

    ret, frame = cap.read()
    if not ret:
        print("Camera error")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Improve contrast (VERY IMPORTANT for accuracy)
    gray = cv2.equalizeHist(gray)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=6,
        minSize=(120,120)
    )

    eyes_detected = False

    for (x, y, w, h) in faces:

        # Ignore very small faces
        if w < 150:
            continue

        # Draw face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255,0,0), 2)

        # Upper face region (better accuracy)
        roi_gray = gray[y:y+h//2, x:x+w]
        roi_color = frame[y:y+h//2, x:x+w]

        eyes = eye_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.1,
            minNeighbors=8,
            minSize=(30,30)
        )

        if len(eyes) >= 2:
            eyes_detected = True

        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex, ey),
                          (ex+ew, ey+eh), (0,255,0), 2)

    # Counters for stability
    if eyes_detected:
        awake_counter += 1
        sleep_counter = 0
    else:
        sleep_counter += 1
        awake_counter = 0

    # State logic (very stable)
    if sleep_counter > 30:
        state = "SLEEP"

    elif awake_counter > 15:
        state = "AWAKE"

    # Send signal only when state changes
    if state != last_state:

        if state == "SLEEP":
            arduino.write(b'1')  # motor OFF, alert ON
        else:
            arduino.write(b'0')  # motor ON

        last_state = state

    # Display
    if state == "SLEEP":
        cv2.putText(frame, "SLEEP ALERT!", (50,50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)
    else:
        cv2.putText(frame, "AWAKE", (50,50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 3)

    cv2.imshow("Driver Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()