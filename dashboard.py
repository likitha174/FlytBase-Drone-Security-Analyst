
import streamlit as st
import sqlite3
import pandas as pd

from telemetry import get_telemetry
from security import detect_security_event
from database import search_by_timestamp, create_database
from video_summary import generate_video_summary

st.set_page_config(
    page_title="Drone Security Dashboard",
    page_icon="🚁",
    layout="wide"
)

st.title("🚁 FlytBase Drone Security Dashboard")
st.caption("AI-Powered Drone Security Monitoring System")

# Drone telemetry
telemetry = get_telemetry()

st.header("Drone Telemetry")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Location", telemetry["location"])
col2.metric("Altitude", f'{telemetry["altitude"]} m')
col3.metric("Speed", f'{telemetry["speed"]} m/s')
col4.metric("Battery", f'{telemetry["battery"]}%')

st.divider()

st.header("AI Object Detection Records")

create_database()

connection = sqlite3.connect("drone_security.db")

df = pd.read_sql_query(
    "SELECT * FROM detections ORDER BY timestamp",
    connection
)

connection.close()

if not df.empty:

    st.dataframe(df, use_container_width=True)

    st.subheader("Detected Object Summary")

    summary = df["object"].value_counts()

    st.bar_chart(summary)

else:

    st.info("No objects detected yet. Run the drone video analysis first.")

st.divider()

# Search feature
st.header("Search Detected Objects")

search_object = st.text_input(
    "Enter an object name",
    placeholder="Example: person, car, bus"
)

if st.button("Search"):

    if search_object.strip():

        filtered = df[
            df["object"].str.lower() == search_object.strip().lower()
        ]

        if not filtered.empty:
            st.success(f"Found {len(filtered)} matching detections.")
            st.dataframe(filtered, use_container_width=True)
        else:
            st.warning("No matching objects found.")

st.divider()

st.caption("FlytBase Drone Security Analyst | Prototype")


st.divider()

st.header("🚨 Security Alerts")

alerts = detect_security_event(
    df.to_dict("records"),
    telemetry["battery"],
    telemetry["location"]
)

st.divider()

st.header("⏱️ Search by Video Timestamp")

search_time = st.number_input(
    "Enter timestamp in seconds",
    min_value=0.0,
    step=1.0
)

if st.button("Search Timestamp"):
    records = search_by_timestamp(search_time)

    if records:
        st.success(f"Found {len(records)} detections.")
        timestamp_df = pd.DataFrame(
            records,
            columns=["Frame", "Timestamp", "Object", "Confidence"]
        )
        st.dataframe(timestamp_df, use_container_width=True)
    else:
        st.warning("No detections found at this timestamp.")

for alert in alerts:
    if alert["severity"] == "CRITICAL":
        st.error("🚨 " + alert["message"])

    elif alert["severity"] == "HIGH":
        st.warning("⚠️ " + alert["message"])

    elif alert["severity"] == "MEDIUM":
        st.info("🚗 " + alert["message"])

    else:
        st.success("✅ " + alert["message"])


st.divider()

st.header("🎥 Video Context Summary")

if st.button("Generate Video Summary"):

    summaries = generate_video_summary()

    if isinstance(summaries, list):
        for summary in summaries:
            st.success(summary)
    else:
        st.info(summaries)
