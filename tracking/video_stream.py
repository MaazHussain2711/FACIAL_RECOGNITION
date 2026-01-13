# ============================================================
#  VIDEO STREAM MODULE
#  Handles webcam capture and sends frames to Flask
# ============================================================

import cv2
from . import state
from . import face_detector
from .udp_sender import send_udp            #ADDED IN V2

def generate_frames():
    """
    Continuously reads frames from webcam, processes them using MediaPipe,
    updates global state, and yields MJPEG frames for Flask streaming.
    """

    camera = cv2.VideoCapture(0)

    # Recommended Windows camera settings
    camera.set(3, 640)   # Width
    camera.set(4, 480)   # Height

    while True:
        success, frame = camera.read()
        if not success:
            break

        # Save frame for identity thread
        state.latest_frame = frame.copy()

        # Run face detection and annotate frame
        processed = face_detector.process_frame(frame)

        # # -------- FOLLOW MODE SIMULATION (Software Only) --------
        # if state.follow_mode and state.identity_match:
        #
        #     if state.latest_position == "LEFT":
        #         print("FOLLOW COMMAND → TURN LEFT")
        #
        #     elif state.latest_position == "RIGHT":
        #         print("FOLLOW COMMAND → TURN RIGHT")
        #
        #     elif state.latest_position == "CENTER":
        #
        #         if state.latest_distance != "None":
        #
        #             if state.latest_distance > 60:
        #                 print("FOLLOW COMMAND → MOVE FORWARD")
        #
        #             elif state.latest_distance < 40:
        #                 print("FOLLOW COMMAND → MOVE BACKWARD")
        #
        #             else:
        #                 print("FOLLOW COMMAND → HOLD")

        # -------- FOLLOW MODE CONTROL (v2) --------
        TARGET_DISTANCE = 50  # cm
        KP_TURN = 80
        KP_DIST = 2

        if state.follow_mode and state.identity_match:

            lin = 0
            ang = 0

            # LEFT / RIGHT CONTROL
            if state.latest_position == "LEFT":
                ang = -KP_TURN
            elif state.latest_position == "RIGHT":
                ang = KP_TURN

            # DISTANCE CONTROL (only if centered)
            if state.latest_position == "CENTER" and state.latest_distance != "None":
                error = state.latest_distance - TARGET_DISTANCE

                if abs(error) > 5:  # dead-zone
                    lin = KP_DIST * error

            send_udp(lin, ang)

        else:
            # FAILSAFE STOP
            send_udp(0, 0)

        # -------- STREAM AS MJPEG --------
        ret, buffer = cv2.imencode(".jpg", processed)

        if not ret:
            continue

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" +
            buffer.tobytes() +
            b"\r\n"
        )
