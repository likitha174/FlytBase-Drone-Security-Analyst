from database import create_database, save_detections, view_detections
from telemetry import get_telemetry
from video_processor import extract_frames
from image_analyzer import analyze_frames
from security import detect_security_event

print("===================================")
print("   FLYTBASE DRONE SECURITY AGENT")
print("===================================")

# Get drone telemetry
telemetry = get_telemetry()

print("\nDRONE TELEMETRY")

for key, value in telemetry.items():
    print(key, ":", value)

# Process video
print("\nVIDEO PROCESSING")

extract_frames("sample_drone_video.mp4")

detections = analyze_frames()
create_database()
save_detections(detections)
view_detections()

print("\nSECURITY ALERT ANALYSIS")

alerts = detect_security_event(
    detections,
    telemetry["battery"],
    telemetry["location"]
)

for alert in alerts:
    print(alert)
