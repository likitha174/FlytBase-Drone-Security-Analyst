
from ultralytics import YOLO
import os
import cv2

def analyze_frames():
    print("\nAI VIDEO OBJECT DETECTION")

    model = YOLO("yolov8n.pt")

    frame_folder = "frames"
    output_folder = "detected_frames"

    os.makedirs(output_folder, exist_ok=True)

    all_detections = []

    for filename in sorted(os.listdir(frame_folder)):
        if filename.endswith(".jpg"):
            image_path = os.path.join(frame_folder, filename)

            print("\nAnalyzing:", filename)

            image = cv2.imread(image_path)

            if image is None:
                continue

            results = model(image, verbose=False)

            frame_number = int(filename.split("_")[1].split(".")[0])
            timestamp = frame_number / 10

            for result in results:
                for box in result.boxes:
                    class_id = int(box.cls[0])
                    confidence = float(box.conf[0])
                    object_name = model.names[class_id]

                    detection = {
                        "frame": filename,
                        "timestamp": timestamp,
                        "object": object_name,
                        "confidence": confidence
                    }

                    all_detections.append(detection)

                    print(
                        "Detected:", object_name,
                        "| Confidence:", round(confidence * 100, 2), "%",
                        "| Timestamp:", timestamp
                    )

                output_path = os.path.join(output_folder, filename)
                cv2.imwrite(output_path, result.plot())

    if not all_detections:
        print("No objects detected in the video frames.")

    print("\nTotal detections:", len(all_detections))

    return all_detections
