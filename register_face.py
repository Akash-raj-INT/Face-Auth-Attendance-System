import cv2
import face_recognition
import pickle
import time

name = input("Enter your name: ")

cap = cv2.VideoCapture(0)

encodings = []
count = 0

print("Look at the camera. Capturing 5 samples...")

while True:
    ret, frame = cap.read()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb)
    face_encodings = face_recognition.face_encodings(rgb, face_locations)

    if face_encodings:
        encodings.append(face_encodings[0])
        count += 1
        print(f"Captured sample {count}/5")
        time.sleep(1)

    for top, right, bottom, left in face_locations:
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)

    cv2.imshow("Register Face", frame)

    if count == 5:
        break

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()

data = {"name": name, "encodings": encodings}

with open("encodings.pickle", "ab") as f:
    pickle.dump(data, f)

print("Face registered successfully with 5 samples")
