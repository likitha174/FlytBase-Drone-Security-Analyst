
import cv2
import os

def extract_frames(video_path):

    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        print("Error: Could not open video")
        return

    os.makedirs("frames", exist_ok=True)

    frame_count = 0

    while True:

        success, frame = video.read()

        if not success:
            break

        frame_count += 1

        if frame_count % 30 == 0:
            filename = f"frames/frame_{frame_count}.jpg"
            cv2.imwrite(filename, frame)

            print("Saved:", filename)

    video.release()

    print("Total frames processed:", frame_count)
