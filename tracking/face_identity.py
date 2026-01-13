# ============================================================
#  FACE IDENTITY MODULE
#  Background thread uses face_recognition to verify identity
# ============================================================

import time
import cv2
import threading
import face_recognition
from . import state


def identity_check_loop():
    """
    Periodically checks if the detected face matches the uploaded user.
    Updates state.identity_match accordingly.
    """
    while True:
        time.sleep(1.2)  # Do not overload CPU

        if state.dynamic_encoding is None:
            continue

        if state.latest_frame is None or state.latest_bbox is None:
            continue

        x1, y1, x2, y2 = state.latest_bbox
        roi = state.latest_frame[y1:y2, x1:x2]

        if roi.size == 0:
            continue

        # Convert to RGB for face_recognition
        rgb_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2RGB)
        encs = face_recognition.face_encodings(rgb_roi)

        if len(encs) == 0:
            continue

        # Compare with stored encoding
        state.identity_match = face_recognition.compare_faces(
            [state.dynamic_encoding], encs[0]
        )[0]


# ============================================================
# Start thread immediately when module is imported
# ============================================================

thread = threading.Thread(target=identity_check_loop, daemon=True)
thread.start()
