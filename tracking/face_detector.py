# ============================================================
#  FACE DETECTOR MODULE (MediaPipe 0.10.9)
#  Handles position + distance + confidence + bounding box
# ============================================================

import cv2
import mediapipe as mp
from . import state

# Initialize MediaPipe short-range face detector
mp_face = mp.solutions.face_detection
detector = mp_face.FaceDetection(
    model_selection=0,               # FAST short-range model
    min_detection_confidence=0.55
)


def process_frame(frame):
    """
    Process a video frame:
    - Detect face using MediaPipe
    - Update global state: bbox, position, distance, confidence
    """
    h, w, _ = frame.shape

    # Reset defaults each frame
    state.latest_position = "None"
    state.latest_distance = "None"
    state.latest_confidence = 0.0

    # ---- Run MediaPipe Detection ----
    result = detector.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

    if not result.detections:
        state.latest_bbox = None
        return frame  # No face found

    det = result.detections[0]

    # Confidence score (0 to 1)
    state.latest_confidence = det.score[0]

    box = det.location_data.relative_bounding_box

    # Convert relative coords to pixel coords
    x1 = int(box.xmin * w)
    y1 = int(box.ymin * h)
    x2 = int((box.xmin + box.width) * w)
    y2 = int((box.ymin + box.height) * h)

    # Clamp values to frame
    x1, y1 = max(x1, 0), max(y1, 0)
    x2, y2 = min(x2, w), min(y2, h)

    # Save bbox
    state.latest_bbox = (x1, y1, x2, y2)

    # -------- Position (Left / Center / Right) --------
    cx = (x1 + x2) // 2
    if cx < w // 3:
        state.latest_position = "LEFT"
    elif cx > 2 * w // 3:
        state.latest_position = "RIGHT"
    else:
        state.latest_position = "CENTER"

    # -------- Distance Estimation --------
    box_height = y2 - y1
    if box_height > 0:
        raw_depth = 7500 / box_height   # Tuned for ~50 cm center distance

        state.depth_smoothing.append(raw_depth)
        if len(state.depth_smoothing) > 5:
            state.depth_smoothing.pop(0)

        # Smoothed distance
        state.latest_distance = int(sum(state.depth_smoothing) / len(state.depth_smoothing))

    # -------- Draw on Video --------
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 200), 2)
    cv2.putText(frame, state.dynamic_name if state.identity_match else "Unknown",
                (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 200, 200), 2)

    if state.latest_distance != "None":
        cv2.putText(frame, f"{state.latest_distance} cm",
                    (x1, y2 + 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                    (255, 255, 0), 2)

    return frame
