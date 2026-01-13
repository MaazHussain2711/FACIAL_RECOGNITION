
# HUMAN RECOGNITION & FOLLOWING SYSTEM

Real-time human detection, recognition and following logic using MediaPipe, OpenCV, Face Recognition, and a clean Flask dashboard UI.
Runs on Windows and Raspberry Pi — with or without hardware integration.

---

## Badges
Python 3.8+
Flask 2.x
OpenCV 4.x
MediaPipe 0.10.9
Platform: Windows | Raspberry Pi

---

## Overview
This project implements a real-time human recognition and following system with:

- Face upload & encoding
- Real-time face detection using MediaPipe
- Real-time identity verification using face_recognition
- Position tracking (Left / Center / Right)
- Distance estimation (cm, smoothed)
- Follow-mode decision logic (software simulation or hardware-ready)
- Modern web dashboard for live monitoring
- Modular codebase — scalable and clean

---

## System Architecture

[ASCII diagram removed for txt formatting]

---

## Project Structure

SMART_FOLLOW_BASE/
│
├── main.py
├── app.py
│
├── tracking/
│   ├── __init__.py
│   ├── state.py
│   ├── face_detector.py
│   ├── face_identity.py
│   ├── video_stream.py
│
├── templates/
│   ├── upload.html
│   ├── dashboard.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── dashboard.js
│
├── uploaded/
└── images/

---

## Installation

pip install flask
pip install opencv-python
pip install mediapipe==0.10.9
pip install face_recognition
pip install numpy

If face_recognition fails on Windows:
pip install cmake dlib face_recognition

---

## Running the Application

python main.py

Open:
http://127.0.0.1:5000

---

## Dashboard Features

- Live webcam feed
- Detected bounding box
- Distance estimation
- Detection confidence
- Identity match status
- Follow-mode toggle
- Real-time status panel

---

## Developer

Maaz Hussain

---

## License

MIT (recommended)
