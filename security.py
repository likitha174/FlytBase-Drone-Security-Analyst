
def detect_security_event(detections, battery, location):
    alerts = []
    grouped_events = {}

    vehicles = ["car", "bus", "truck", "motorcycle"]

    # Group detections by timestamp
    for detection in detections:
        object_name = detection["object"].lower()
        timestamp = detection["timestamp"]
        confidence = detection["confidence"]

        if confidence < 0.50:
            continue

        if timestamp not in grouped_events:
            grouped_events[timestamp] = {
                "persons": 0,
                "vehicles": 0
            }

        if object_name == "person":
            grouped_events[timestamp]["persons"] += 1

        elif object_name in vehicles:
            grouped_events[timestamp]["vehicles"] += 1

    # Generate grouped alerts
    for timestamp, event in grouped_events.items():

        if event["persons"] > 0:
            alerts.append({
                "severity": "HIGH",
                "message": (
                    f"{event['persons']} person(s) detected "
                    f"near {location} at {timestamp} seconds."
                )
            })

        if event["vehicles"] > 0:
            alerts.append({
                "severity": "MEDIUM",
                "message": (
                    f"{event['vehicles']} vehicle(s) detected "
                    f"near {location} at {timestamp} seconds."
                )
            })

    # Battery monitoring
    if battery < 20:
        alerts.append({
            "severity": "CRITICAL",
            "message": f"Drone battery is low: {battery}%."
        })

    if not alerts:
        alerts.append({
            "severity": "INFO",
            "message": "No suspicious activity detected."
        })

    return alerts
