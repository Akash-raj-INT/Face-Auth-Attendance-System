Face Authentication Attendance System 🎯

A Face Recognition–based Attendance System built using Python, OpenCV, and face_recognition (dlib).
The system authenticates users through a live camera feed and automatically records Punch-In and Punch-Out attendance.

📌 Features

📷 Real-time face detection using webcam

🧠 Face authentication using facial embeddings

👥 Multiple face samples per user for better accuracy

⏱️ Automatic Punch-In and Punch-Out

🟩 Live face box with name display

📄 Attendance stored in CSV file

🔐 Basic protection against fake/static images (live camera feed)

🛠️ Technologies Used

Python 3.10

OpenCV

face_recognition (dlib-based)

NumPy

Pandas

📂 Project Structure
Face-Auth-Attendance-System/
│
├── register_face.py        # Register user face (multiple samples)
├── recognize_face.py       # Recognize face & mark attendance
├── test_face.py            # Camera & face detection test
├── attendance.csv          # Attendance records
├── encodings.pickle        # Stored face encodings
├── README.md               # Project documentation
└── venv/                   # Virtual environment (optional)

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/Akash-raj-INT/Face-Auth-Attendance-System.git
cd Face-Auth-Attendance-System

2️⃣ Create Virtual Environment (Recommended)
py -3.10 -m venv venv
venv\Scripts\activate

3️⃣ Install Required Libraries
pip install opencv-python face-recognition numpy pandas


⚠️ Important: Use Python 3.10 for smooth installation of dlib.

▶️ How to Run the Project
🔹 Step 1: Register Face
python register_face.py


Enter your name

Look at the camera

System captures 5 face samples

🔹 Step 2: Mark Attendance
python recognize_face.py


Camera opens

Face is recognized

Attendance is marked automatically

🔹 Step 3: View Attendance

Open attendance.csv:

Name,Date,Punch_In,Punch_Out
Akash,2026-01-29,10:15:20,17:40:10

🧠 How It Works (Simple Explanation)

Face images are converted into numerical embeddings

Live camera face is compared with stored embeddings

Matching is done using Euclidean distance

Attendance logic ensures:

One Punch-In per day

One Punch-Out per day

⚠️ Limitations

Performance may reduce in very low light

Cannot distinguish identical twins

Advanced spoof attacks (video replay) are not handled

🚀 Future Enhancements

Blink detection for spoof prevention

Web-based interface using Flask

Database integration (MySQL/PostgreSQL)

Admin dashboard
