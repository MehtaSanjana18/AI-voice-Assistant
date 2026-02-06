import cv2
import numpy as np
import os

data_path = "dataset"
faces = []
labels = []

for file in os.listdir(data_path):
    img = cv2.imread(os.path.join(data_path, file), cv2.IMREAD_GRAYSCALE)
    faces.append(img)
    labels.append(0)  # single user

faces = np.array(faces)
labels = np.array(labels)

model = cv2.face.LBPHFaceRecognizer_create()
model.train(faces, labels)
model.save("face_model.xml")

print("✅ Face model trained and saved")
