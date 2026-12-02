
import cv2

image = cv2.imread("bus.jpg")

if image is None:
    print("Could not find bus.jpg")
    exit()

image = cv2.resize(image, (640, 480))

video = cv2.VideoWriter(
    "sample_drone_video.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    10,
    (640, 480)
)

for i in range(100):
    video.write(image)

video.release()

print("Realistic test video created successfully!")
