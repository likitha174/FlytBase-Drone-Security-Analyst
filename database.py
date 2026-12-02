
import sqlite3

def create_database():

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

    connection.commit()
    connection.close()

    print("Database created successfully!")



def save_detections(detections):
    connection = sqlite3.connect("drone_security.db")
    cursor = connection.cursor()

    # Clear old records before saving the latest analysis
    cursor.execute("DELETE FROM detections")

    for detection in detections:
        cursor.execute("""
            INSERT INTO detections
            (frame, timestamp, object, confidence)
            VALUES (?, ?, ?, ?)
        """, (
            detection["frame"],
            detection["timestamp"],
            detection["object"],
            detection["confidence"]
        ))

    connection.commit()
    connection.close()

    print("Latest detection records saved successfully!")

def view_detections():

    connection = sqlite3.connect("drone_security.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM detections")

    records = cursor.fetchall()

    print("\nDATABASE RECORDS")

    for record in records:
        print(record)

    connection.close()


def search_detections(object_name):

    connection = sqlite3.connect("drone_security.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT frame, timestamp, object, confidence
        FROM detections
        WHERE LOWER(object) = LOWER(?)
        ORDER BY timestamp
    """, (object_name,))

    records = cursor.fetchall()

    print("\nSEARCH RESULTS FOR:", object_name)

    if records:
        for record in records:
            print(record)
    else:
        print("No matching detections found.")

    connection.close()


def search_by_timestamp(timestamp):
    connection = sqlite3.connect("drone_security.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT frame, timestamp, object, confidence
        FROM detections
        WHERE timestamp = ?
        ORDER BY timestamp
    """, (timestamp,))

    records = cursor.fetchall()

    connection.close()
    return records
