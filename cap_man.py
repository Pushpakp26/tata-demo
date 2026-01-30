import cv2
from ultralytics import YOLO
import os
import time
import subprocess

# Load YOLO model
print("Loading Yolo")
model = YOLO("yolov10s.pt")

# Open Laptop Camera
cap = cv2.VideoCapture(0)

# Folder to save images
SAVE_DIR = "images"
os.makedirs(SAVE_DIR, exist_ok=True)

# Timing control
DELAY_SECONDS = 10
last_action_time = None

# Alert flag
alert_sent = False

print("🎥 Human detection started (press 'q' to quit)")

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Camera not working")
        break

    # Stop YOLO once alert is sent
    if alert_sent:
        break

    results = model(frame, conf=0.6, verbose=False)
    human_detected = False

    for r in results:
        for box in r.boxes:
            label = model.names[int(box.cls[0])]
            if label.lower() == "person":
                human_detected = True

                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(
                    frame,
                    "Human Detected",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

    current_time = time.time()

    # If human detected
    if human_detected:
        if last_action_time is None or (current_time - last_action_time >= DELAY_SECONDS):
            # Save image
            image_path = os.path.join(
                SAVE_DIR, f"human_{int(current_time)}.jpg"
            )
            cv2.imwrite(image_path, frame)
            print(f"📸 Image saved: {image_path}")

            # Run test.py
            print("▶ Running test.py")
            subprocess.Popen(["python", "test.py"])

            # Stop after first alert
            alert_sent = True
            break
    else:
        last_action_time = None

    cv2.imshow("Human Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("🛑 Manual stop")
        break

cap.release()
cv2.destroyAllWindows()
print("🛑 YOLO stopped after detection")


# import cv2
# from ultralytics import YOLO
# import os
# import time
# import subprocess

# # Load YOLO model
# print("Loading Yolo")
# model = YOLO("best.pt")

# # Open webcam
# cap = cv2.VideoCapture(0)

# # Folder to save images
# SAVE_DIR = "images"
# os.makedirs(SAVE_DIR, exist_ok=True)

# # Timing control
# DELAY_SECONDS = 10
# last_action_time = None

# print("🎥 Human detection started (press 'q' to quit)")

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     results = model(frame, conf=0.6, verbose=False)
#     human_detected = False

#     for r in results:
#         for box in r.boxes:
#             label = model.names[int(box.cls[0])]
#             if label.lower() == "person":
#                 human_detected = True

#                 x1, y1, x2, y2 = map(int, box.xyxy[0])
#                 cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
#                 cv2.putText(
#                     frame,
#                     "Human Detected",
#                     (x1, y1 - 10),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     0.6,
#                     (0, 255, 0),
#                     2
#                 )

#     current_time = time.time()

#     # 👤 If human detected
#     if human_detected:
#         # First detection OR after delay
#         if last_action_time is None or (current_time - last_action_time >= DELAY_SECONDS):
#             # 📸 Save image
#             image_path = os.path.join(
#                 SAVE_DIR, f"human_{int(current_time)}.jpg"
#             )
#             cv2.imwrite(image_path, frame)
#             print(f"📸 Image saved: {image_path}")

#             # ▶ Run test.py
#             print("▶ Running test.py")
#             subprocess.Popen(["python", "test.py"])

#             # Reset timer
#             last_action_time = current_time
#     else:
#         # Reset if human disappears
#         last_action_time = None

#     cv2.imshow("Human Detection", frame)

#     # Manual stop
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         print("🛑 Manual stop")
#         break

# cap.release()
# cv2.destroyAllWindows()
