import cv2
import mediapipe as mp
import serial
import time

# Arduino connection
arduino = serial.Serial('COM4', 9600)
time.sleep(2)

# MediaPipe face mesh
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

mp_draw = mp.solutions.drawing_utils

# Eye landmark indexes
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

cap = cv2.VideoCapture(0)

sleep_counter = 0

def eye_aspect_ratio(eye_points, landmarks, w, h):

    p1 = landmarks[eye_points[0]]
    p2 = landmarks[eye_points[1]]
    p3 = landmarks[eye_points[2]]
    p4 = landmarks[eye_points[3]]
    p5 = landmarks[eye_points[4]]
    p6 = landmarks[eye_points[5]]

    vertical1 = abs(p2.y - p6.y)
    vertical2 = abs(p3.y - p5.y)
    horizontal = abs(p1.x - p4.x)

    ear = (vertical1 + vertical2) / (2.0 * horizontal)

    return ear

while True:

    ret, frame = cap.read()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:

        for face_landmarks in results.multi_face_landmarks:

            h, w, _ = frame.shape
            landmarks = face_landmarks.landmark

            left_ear = eye_aspect_ratio(LEFT_EYE, landmarks, w, h)
            right_ear = eye_aspect_ratio(RIGHT_EYE, landmarks, w, h)

            ear = (left_ear + right_ear) / 2

            if ear < 0.20:
                sleep_counter += 1
            else:
                sleep_counter = 0

            if sleep_counter > 15:

                cv2.putText(frame,"SLEEP ALERT",(50,50),
                            cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),3)

                arduino.write(b'1')

            else:

                cv2.putText(frame,"AWAKE",(50,50),
                            cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),3)

                arduino.write(b'0')

    cv2.imshow("MediaPipe Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()