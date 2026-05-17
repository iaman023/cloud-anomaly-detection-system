import streamlit as st
import pandas as pd
import numpy as np
import os
from sklearn.ensemble import IsolationForest
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="Cloud Monitoring", layout="wide")

st.title("🚨 Real-Time Cloud Anomaly Detection System")

# -----------------------------
# FILE PATH (persistent storage)
# -----------------------------
DATA_FILE = "data/live_data.csv"

# Ensure data folder + file exist
os.makedirs("data", exist_ok=True)

if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
    df_init = pd.DataFrame(columns=["cpu", "memory", "network"])
    df_init.to_csv(DATA_FILE, index=False)
# -----------------------------
# DATA GENERATOR (monitoring agent)
# -----------------------------
def monitoring_agent(anomaly=False):
    if anomaly:
        return {
            "cpu": np.random.uniform(90, 100),
            "memory": np.random.uniform(85, 100),
            "network": np.random.uniform(80, 100),
        }
    else:
        return {
            "cpu": np.random.normal(50, 5),
            "memory": np.random.normal(60, 5),
            "network": np.random.normal(40, 5),
        }

# -----------------------------
# SIDEBAR CONTROLS
# -----------------------------
st.sidebar.header("Controls")

run = st.sidebar.checkbox("Start Real-Time Monitoring")

if st.sidebar.button("🚨 Generate Anomaly"):
    new_point = monitoring_agent(anomaly=True)

    df_file = pd.read_csv(DATA_FILE)
    df_file = pd.concat([df_file, pd.DataFrame([new_point])]).tail(200)
    df_file.to_csv(DATA_FILE, index=False)

# -----------------------------
# REAL-TIME AUTO UPDATE
# -----------------------------
if run:
    st_autorefresh(interval=1000, key="refresh")

    new_point = monitoring_agent()

    df_file = pd.read_csv(DATA_FILE)
    df_file = pd.concat([df_file, pd.DataFrame([new_point])]).tail(200)
    df_file.to_csv(DATA_FILE, index=False)

# -----------------------------
# LOAD DATA (persistent)
# -----------------------------
df = pd.read_csv(DATA_FILE)

# -----------------------------
# ML MODEL
# -----------------------------
if len(df) > 10:
    model = IsolationForest(contamination=0.2, random_state=42)

    features = df[["cpu", "memory", "network"]]

    df["anomaly"] = model.fit_predict(features)

    # Force high spikes as anomaly
    df.loc[
        (df["cpu"] > 85) |
        (df["memory"] > 85) |
        (df["network"] > 85),
        "anomaly"
    ] = -1

else:
    df["anomaly"] = 1

# -----------------------------
# VISUALIZATION
# -----------------------------
st.subheader("📊 Live Resource Usage")
st.line_chart(df[["cpu", "memory", "network"]])

# -----------------------------
# ANOMALY DISPLAY
# -----------------------------
anomalies = df[df["anomaly"] == -1]

st.subheader("⚠️ Detected Anomalies")

if len(anomalies) > 0:
    st.dataframe(anomalies.tail(10))
else:
    st.info("No anomalies detected yet")

st.metric("Total Anomalies", len(anomalies))

# -----------------------------
# STATUS
# -----------------------------
if run:
    st.success("Monitoring Agent Active (Real-Time Simulation) 🚀")
else:
    st.warning("Monitoring Paused")