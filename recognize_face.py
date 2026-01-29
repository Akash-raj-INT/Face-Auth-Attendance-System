import cv2
import face_recognition
import pickle
import pandas as pd
from datetime import datetime

known_names = []
known_encodings = []

# Load all saved face encodings
with open("encodings.pickle", "rb") as f:
    while True:
        try:
            data = pickle.load(f)
            for enc in data["encodings"]:
                known_encodings.append(enc)
                known_names.append(data["name"])
        except EOFError:
            break

cap = cv2.VideoCapture(0)

print("Face recognition started...")

while True:
    ret, frame = cap.read()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb)
    face_encodings = face_recognition.face_encodings(rgb, face_locations)

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(
            known_encodings, face_encoding, tolerance=0.5
        )

        if True in matches:
            matched_idx = matches.index(True)
            name = known_names[matched_idx]

            now = datetime.now()
            date = now.strftime("%Y-%m-%d")
            time = now.strftime("%H:%M:%S")

            df = pd.read_csv("attendance.csv")

            today_records = df[(df["Name"] == name) & (df["Date"] == date)]

            if today_records.empty:
                df.loc[len(df)] = [name, date, time, ""]
                print(f"{name} Punch-In marked")
            else:
                if pd.isna(today_records.iloc[0]["Punch_Out"]) or today_records.iloc[0]["Punch_Out"] == "":
                    df.loc[(df["Name"] == name) & (df["Date"] == date), "Punch_Out"] = time
                    print(f"{name} Punch-Out marked")
                else:
                    print("Attendance already completed")

            df.to_csv("attendance.csv", index=False)

            cap.release()
            cv2.destroyAllWindows()
            exit()

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) == 27:
        break
