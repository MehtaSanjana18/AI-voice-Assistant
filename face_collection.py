import cv2
import os

face_cap = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

dataset_path = "dataset"
os.makedirs(dataset_path, exist_ok=True)

def face_extractor(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cap.detectMultiScale(gray, 1.3, 5)
    if len(faces) == 0:
        return None
    x, y, w, h = faces[0]
    return img[y:y+h, x:x+w]

cap = cv2.VideoCapture(0)
count = 0

while True:
    ret, frame = cap.read()
    face = face_extractor(frame)

    if face is not None:
        count += 1
        face = cv2.resize(face, (200, 200))
        face_gray = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
        cv2.imwrite(f"{dataset_path}/{count}.jpg", face_gray)
        cv2.putText(face, str(count), (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        cv2.imshow("Face Capture", face)

    if cv2.waitKey(1) == 13 or count == 100:
        break

cap.release()
cv2.destroyAllWindows()
print("✅ Face dataset collected")
