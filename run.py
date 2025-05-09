import cv2
from camera_stream import get_stream
from object_detection import detect_objects
from mqtt_sender import send_objects

CAMERA_URL = "http://172.16.9.93:8080/video"
cap = get_stream(CAMERA_URL)

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    output, labels, confs = detect_objects(frame)
    send_objects(labels, confs)

    cv2.imshow("Détection Objets", output)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
