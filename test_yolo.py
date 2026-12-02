
from ultralytics import YOLO
import sqlite3
import cv2
import os

print("Loading YOLO model...")

model = YOLO("yolov8n.pt")

image_path = "bus.jpg"
results = model(image_path, verbose=False)

os.makedirs("detected_frames", exist_ok=True)

connection = sqlite3.connect("drone_security.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS detections (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    frame TEXT,
    timestamp REAL,
    object TEXT,
    confidence REAL
)
""")

cursor.execute("DELETE FROM detections")

count = 0

for result in results:
    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        object_name = model.names[class_id]

        cursor.execute("""
        INSERT INTO detections
        (frame, timestamp, object, confidence)
        VALUES (?, ?, ?, ?)
        """, (
            "bus.jpg",
            0.0,
            object_name,
            confidence
        ))

        count += 1

        print(
            "Saved:",
            object_name,
            round(confidence * 100, 2),
            "%"
        )

    cv2.imwrite(
        "detected_frames/yolo_test.jpg",
        result.plot()
    )

connection.commit()
connection.close()

print("\nTotal records saved:", count)
print("Database updated successfully!")
