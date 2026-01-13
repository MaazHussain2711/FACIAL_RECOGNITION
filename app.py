# ============================================================
#  FLASK APPLICATION (UI + ROUTES)
#  Upload page → Dashboard → Video Stream → Status
# ============================================================

from flask import Flask, render_template, Response, request, jsonify, redirect
import os
import face_recognition

from tracking import state
from tracking.video_stream import generate_frames


# ============================================================
#  FLASK SETUP
# ============================================================

app = Flask(__name__)
UPLOAD_FOLDER = "uploaded/"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ============================================================
#  ROUTES
# ============================================================

@app.route("/")
def home():
    """Homepage — Upload Page"""
    return render_template("upload.html")


@app.route("/upload", methods=["POST"])
def upload():
    """User uploads face + enters name"""
    file = request.files["image"]
    name = request.form["name"]

    # Save uploaded image
    path = os.path.join(UPLOAD_FOLDER, "face.jpg")
    file.save(path)

    # Load encoding
    img = face_recognition.load_image_file(path)
    encs = face_recognition.face_encodings(img)

    if not encs:
        return "No face detected. Try another image."

    state.dynamic_encoding = encs[0]
    state.dynamic_name = name

    print(f"[INFO] User '{name}' registered successfully.")

    return redirect("/dashboard")


@app.route("/dashboard")
def dashboard():
    """Tracking dashboard UI"""
    return render_template("dashboard.html")


@app.route("/video_feed")
def video_feed():
    """MJPEG video stream endpoint"""
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


@app.route("/toggle_follow")
def toggle_follow():
    """Toggle follow mode ON/OFF"""
    state.follow_mode = not state.follow_mode
    print(f"[INFO] Follow Mode: {state.follow_mode}")
    return "OK"


@app.route("/status")
def status():
    """Dashboard polling API — returns live tracking info"""
    return jsonify({
        "name": state.dynamic_name if state.identity_match else "Unknown",
        "position": state.latest_position,
        "distance": f"{state.latest_distance} cm",
        "confidence": f"{state.latest_confidence:.2f}",
        "identity": "YES" if state.identity_match else "NO",
        "follow": "ON" if state.follow_mode else "OFF"
    })


# ============================================================
#  FLASK APP EXPORT
# ============================================================

# main.py will run this:
#   from app import app
