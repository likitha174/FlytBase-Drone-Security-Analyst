# FlytBase Drone Security Analyst – Test Cases

## 1. Testing Overview

The prototype was tested to verify video processing, AI object detection, database storage, security alert generation, timestamp-based searching and dashboard functionality.

## 2. Test Cases

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Read drone telemetry | Display location, altitude, speed and battery | Telemetry displayed successfully | PASS |
| TC02 | Process sample video | Extract frames from the video | 100 frames processed | PASS |
| TC03 | Detect objects using YOLOv8 | Identify objects in extracted frames | Persons and buses detected | PASS |
| TC04 | Store detections in SQLite | Save frame, timestamp, object and confidence | 15 records saved | PASS |
| TC05 | Generate person alerts | Generate HIGH alerts for detected persons | Grouped person alerts generated | PASS |
| TC06 | Generate vehicle alerts | Generate MEDIUM alerts for vehicles | Grouped vehicle alerts generated | PASS |
| TC07 | Search detected objects | Display matching object records | Search feature available in dashboard | PENDING MANUAL VERIFICATION |
| TC08 | Search by timestamp | Display detections for selected timestamp | Timestamp search feature available | PENDING MANUAL VERIFICATION |
| TC09 | Generate video summary | Summarize objects at each timestamp | Summaries generated at 3, 6 and 9 seconds | PASS |
| TC10 | Low battery monitoring | Generate CRITICAL alert below 20% battery | Tested at 15% battery | PASS |
| TC11 | Display dashboard | Display telemetry, records, chart and alerts | Dashboard opened successfully | PASS |

## 3. Sample Detection Results

| Timestamp | Persons | Buses | Total |
|---|---:|---:|---:|
| 3 seconds | 4 | 1 | 5 |
| 6 seconds | 4 | 1 | 5 |
| 9 seconds | 4 | 1 | 5 |
| **Total** | **12** | **3** | **15** |

## 4. Security Alert Results

- HIGH: 4 persons detected at 3 seconds.
- MEDIUM: 1 vehicle detected at 3 seconds.
- HIGH: 4 persons detected at 6 seconds.
- MEDIUM: 1 vehicle detected at 6 seconds.
- HIGH: 4 persons detected at 9 seconds.
- MEDIUM: 1 vehicle detected at 9 seconds.

## 5. Conclusion

The implemented prototype successfully demonstrates video frame extraction, YOLOv8 object detection, database integration, grouped security alerts, video context summaries and dashboard visualization.

Object search and timestamp search should be manually verified before final submission.
