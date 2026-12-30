# --- Video input ---
cap = cv2.VideoCapture("road_video.mp4")

# Calibration: meters per pixel (adjust for your camera)
METERS_PER_PIXEL = 0.05

# Track last position
last_y = None
last_time = None

# Speed limit
SPEED_LIMIT = 50  # km/h

while True:
    ret, frame = cap.read()
    if not ret:
        break

    height, width = frame.shape[:2]

    # YOLO input
    blob = cv2.dnn.blobFromImage(frame, 1/255.0, (416, 416), swapRB=True)
    net.setInput(blob)
    detections = net.forward(output_layers)

    for det in detections:
        for obj in det:
            scores = obj[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]

            # Cars and trucks
            if confidence > 0.5 and class_id in [2, 7]:
                x, y, w, h = (obj[0:4] * np.array([width, height, width, height])).astype(int)
                cy = y + h // 2

                current_time = time.time()

                if last_y is not None:
                    pixel_distance = abs(cy - last_y)
                    meters = pixel_distance * METERS_PER_PIXEL
                    dt = current_time - last_time

                    if dt > 0:
                        speed_mps = meters / dt
                        speed_kmh = speed_mps * 3.6

                        # Draw speed
                        cv2.putText(frame, f"{speed_kmh:.1f} km/h",
                                    (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
                                    0.7, (0, 255, 0), 2)

                        # --- SPEED LIMIT CHECK ---
                        if speed_kmh > SPEED_LIMIT:
                            print(f"CASE: Vehicle exceeded limit ({speed_kmh:.1f} km/h)")

                            # Example action: draw red warning box
                            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3)

                            # Example action: save frame
                            cv2.imwrite("speed_violation.jpg", frame)

                last_y = cy
                last_time = current_time

                # Normal box
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    cv2.imshow("Speed Detection", frame)
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
🧩 What this code does
1. Detects vehicles using YOLO
Cars and trucks are filtered by class ID.

2. Tracks movement across frames
The center point (cy) is used to measure displacement.

3. Converts pixel movement → real distance
You adjust METERS_PER_PIXEL based on your camera calibration.

4. Computes speed
Speed is calculated in km/h.

5. Triggers a case when speed > 50 km/h
Inside:

Python

Copy
if speed_kmh > SPEED_LIMIT:
You can:

Save an image

Log the violation

Trigger an alert

Send data to a server

Highlight the vehicle

🔧 Want to extend this?
I can help you add:

DeepSORT tracking for multiple vehicles

Database logging of violations

Automatic license‑plate capture

Better calibration using homography

Which upgrade do you want next: multi‑vehicle tracking, license‑plate capture, or more accurate speed calibration?




Here’s a clean, practical example showing how to detect vehicle speed and trigger a case when the speed exceeds 50 km/h. This builds directly on the earlier YOLO/OpenCV pipeline but adds a speed‑limit check and a case handler you can customize. Takeaway: After computing speed, you simply check if speed_kmh > 50: and run whatever action you need (logging, alerting, saving an image, etc.). 🚗 Python code: speed detection + 50 km/h limit check Python Copy import cv2 import time import numpy as np # --- Load YOLO model --- net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg") layer_names = net.getLayerNames() output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()] # --- Video input --- cap = cv2.VideoCapture("road_video.mp4") # Calibration: meters per pixel (adjust for your camera) METERS_PER_PIXEL = 0.05 # Track last position last_y = None last_time = None # Speed limit SPEED_LIMIT = 50 # km/h while True: ret, frame = cap.read() if not ret: break height, width = frame.shape[:2] # YOLO input blob = cv2.dnn.blobFromImage(frame, 1/255.0, (416, 416), swapRB=True) net.setInput(blob) detections = net.forward(output_layers) for det in detections: for obj in det: scores = obj[5:] class_id = np.argmax(scores) confidence = scores[class_id] # Cars and trucks if confidence > 0.5 and class_id in [2, 7]: x, y, w, h = (obj[0:4] * np.array([width, height, width, height])).astype(int) cy = y + h // 2 current_time = time.time() if last_y is not None: pixel_distance = abs(cy - last_y) meters = pixel_distance * METERS_PER_PIXEL dt = current_time - last_time if dt > 0: speed_mps = meters / dt speed_kmh = speed_mps * 3.6 # Draw speed cv2.putText(frame, f"{speed_kmh:.1f} km/h", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2) # --- SPEED LIMIT CHECK --- if speed_kmh > SPEED_LIMIT: print(f"CASE: Vehicle exceeded limit ({speed_kmh:.1f} km/h)") # Example action: draw red warning box cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3) # Example action: save frame cv2.imwrite("speed_violation.jpg", frame) last_y = cy last_time = current_time # Normal box cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2) cv2.imshow("Speed Detection", frame) if cv2.waitKey(1) == 27: break cap.release() cv2.destroyAllWindows() 🧩 What this code does 1. Detects vehicles using YOLO Cars and trucks are filtered by class ID. 2. Tracks movement across frames The center point (cy) is used to measure displacement. 3. Converts pixel movement → real distance You adjust METERS_PER_PIXEL based on your camera calibration. 4. Computes speed Speed is calculated in km/h. 5. Triggers a case when speed > 50 km/h Inside: Python Copy if speed_kmh > SPEED_LIMIT: You can: Save an image Log the violation Trigger an alert Send data to a server Highlight the vehicle 🔧 Want to extend this? I can help you add: DeepSORT tracking for multiple vehicles Database logging of violations Automatic license‑plate capture Better calibration using homography Which upgrade do you want next: multi‑vehicle tracking, license‑plate capture, or more accurate speed calibration?
Ask a follow up

