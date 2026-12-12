
import streamlit as st
import re
from collections import Counter

st.set_page_config(page_title="Incident Log Analyzer", layout="wide")

st.title("Incident Log Analyzer")
st.write("Analyze application and server logs using AI-assisted debugging.")

logs = st.text_area("Paste your application logs here:", height=250)

def analyze_logs(logs):
    lines = logs.split("\n")
    errors = []
    timeline = []

    for line in lines:
        if "ERROR" in line or "WARN" in line:
            errors.append(re.sub(r"^\d{2}:\d{2}:\d{2}\s+", "", line))

            time = re.search(r'\d{2}:\d{2}:\d{2}', line)
            if time:
                timeline.append((time.group(), line))

    return errors, timeline

if st.button("Analyze Incident"):
    if logs.strip():
        errors, timeline = analyze_logs(logs)

        st.subheader("Incident Summary")
        st.write("Total errors and warnings:", len(errors))

        st.subheader("Incident Timeline")
        for time, event in timeline:
            st.write(time, "-", event)

        st.subheader("Error Patterns")
        for error, count in Counter(errors).most_common(5):
            st.write(error, "-", count, "occurrences")

        st.success("Log analysis completed!")
    else:
        st.warning("Please enter some logs first.")
