# ============================================================
#  GLOBAL TRACKING STATE MODULE
#  Shared variables used across detection, identity, and streaming
# ============================================================

# -------- Uploaded Face Info --------
dynamic_name = None              # Name of the uploaded user
dynamic_encoding = None          # Face encoding (128d vector)

# -------- Detection Outputs --------
latest_bbox = None               # (x1, y1, x2, y2)
latest_position = "None"         # LEFT / CENTER / RIGHT
latest_distance = "None"         # Distance in cm
latest_confidence = 0.0          # Detector confidence (0-1)

# -------- Identity Match --------
identity_match = False           # True if face_recognition matches

# -------- Follow Mode State --------
follow_mode = False              # Software-only follow simulation

# -------- Frame Storage --------
latest_frame = None              # Stored copy of last frame for identity thread

# -------- Distance Smoothing --------
depth_smoothing = []             # List to maintain last few distance values
