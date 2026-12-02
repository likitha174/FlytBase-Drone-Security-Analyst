
import sqlite3
from collections import Counter

def generate_video_summary():

    connection = sqlite3.connect("drone_security.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT timestamp, object
        FROM detections
        ORDER BY timestamp
    """)

    records = cursor.fetchall()
    connection.close()

    if not records:
        return "No detection records available."

    grouped = {}

    for timestamp, object_name in records:
        grouped.setdefault(timestamp, []).append(object_name)

    summaries = []

    for timestamp, objects in grouped.items():
        counts = Counter(objects)

        object_summary = []

        for name, count in counts.items():
            object_summary.append(
                f"{count} {name}{'s' if count > 1 else ''}"
            )

        summary = (
            f"At {timestamp} seconds, "
            + ", ".join(object_summary)
            + " detected."
        )

        summaries.append(summary)

    return summaries
