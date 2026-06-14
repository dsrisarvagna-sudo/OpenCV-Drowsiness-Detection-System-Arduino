import cv2

# Try camera index 0 first
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Trying camera 1...")
    cap = cv2.VideoCapture(1)

if not cap.isOpened():
    print("Camera failed ❌")
    exit()

print("Camera working ✅")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Frame error ❌")
        break

    cv2.imshow("Camera Test", frame)

    if cv2.waitKey(1) == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()