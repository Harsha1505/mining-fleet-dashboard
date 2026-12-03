import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="Mining Fleet Dashboard",
    page_icon="⛏️",
    layout="wide"
)

st.title("⛏️ Mining Fleet Optimization Dashboard")
st.subheader("IoT-Integrated Mining Fleet Optimization and Operational Intelligence")
st.caption("Sensor-ready prototype | Sample values are clearly separated from uploaded readings")

# ---------------------------------------------------------
# DATA CONTRACT
# Upload a CSV with these columns when real sensor data is available.
# Required: Equipment, Type, Status
# Optional: Cycle Time (min), Idle Time (min), Material (tonnes),
#           Load (kg), RFID, Location, Event, Timestamp,
#           Loading Point, Crusher Point, Data Source
# ---------------------------------------------------------
REQUIRED_COLUMNS = ["Equipment", "Type", "Status"]
OPTIONAL_DEFAULTS = {
    "Cycle Time (min)": 0.0,
    "Idle Time (min)": 0.0,
    "Material (tonnes)": 0.0,
    "Load (kg)": None,
    "RFID": "Not detected",
    "Location": "Unknown",
    "Event": "No event",
    "Timestamp": "Not available",
    "Loading Point": "No signal",
    "Crusher Point": "No signal",
    "Data Source": "Uploaded sensor data",
}

SAMPLE_DATA = pd.DataFrame({
    "Equipment": ["E1", "T1", "T2", "T3", "C1"],
    "Type": ["Excavator", "Dump Truck", "Dump Truck", "Dump Truck", "Crusher"],
    "Status": ["Loading", "Operating", "Waiting", "Operating", "Running"],
    "Cycle Time (min)": [8, 25, 32, 27, 0],
    "Idle Time (min)": [2, 3, 12, 5, 1],
    "Material (tonnes)": [0, 35, 30, 38, 103],
    "Load (kg)": [None, None, None, None, None],
    "RFID": ["Demo", "T1-Demo", "T2-Demo", "T3-Demo", "Demo"],
    "Location": ["Loading point", "Haul road", "Loading queue", "Haul road", "Crusher point"],
    "Event": ["Loading", "Hauling", "Waiting", "Hauling", "Crushing"],
    "Timestamp": ["Sample data"] * 5,
    "Loading Point": ["Demo", "No signal", "Demo", "No signal", "No signal"],
    "Crusher Point": ["No signal", "No signal", "No signal", "No signal", "Demo"],
    "Data Source": ["Sample data"] * 5,
})

# ---------------------------------------------------------
# DATA SOURCE SELECTION
# ---------------------------------------------------------
st.markdown("---")
st.header("📡 Data source")

source_choice = st.radio(
    "Choose the dashboard data source",
    ["Demo data", "Upload sensor data (CSV)"],
    horizontal=True,
    help="Use demo data while hardware is unavailable. Later, upload a CSV exported by the ESP32/Python gateway."
)

if source_choice == "Demo data":
    df = SAMPLE_DATA.copy()
    data_mode = "DEMO"
    st.info("Showing illustrative sample values only. These are not actual mine or sensor readings.")
else:
    uploaded_file = st.file_uploader(
        "Upload sensor readings CSV",
        type=["csv"],
        help="The CSV should contain Equipment, Type and Status. Other sensor columns are optional."
    )
    if uploaded_file is None:
        st.warning("Waiting for a sensor-data CSV. The dashboard is ready, but no live readings have been received.")
        df = pd.DataFrame(columns=REQUIRED_COLUMNS + list(OPTIONAL_DEFAULTS.keys()))
    else:
        try:
            df = pd.read_csv(uploaded_file)
            missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
            if missing:
                st.error("Missing required CSV column(s): " + ", ".join(missing))
                st.stop()
            for column, default in OPTIONAL_DEFAULTS.items():
                if column not in df.columns:
                    df[column] = default
            data_mode = "UPLOADED SENSOR DATA"
            st.success(f"Loaded {len(df)} equipment record(s) from the uploaded CSV.")
        except Exception as exc:
            st.error(f"Could not read this CSV: {exc}")
            st.stop()

if df.empty:
    st.markdown("---")
    st.header("🚦 Sensor connection readiness")
    readiness_cols = st.columns(4)
    readiness_cols[0].metric("ESP32", "Waiting")
    readiness_cols[1].metric("RFID", "Waiting")
    readiness_cols[2].metric("Load cell", "Waiting")
    readiness_cols[3].metric("IR sensors", "Waiting")
    st.info("No readings to display yet. Upload a CSV when your ESP32/Python gateway starts collecting data.")
    st.stop()

# Clean / normalize data
for col in ["Cycle Time (min)", "Idle Time (min)", "Material (tonnes)", "Load (kg)"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

for col in ["Equipment", "Type", "Status"]:
    df[col] = df[col].fillna("Unknown").astype(str)

# ---------------------------------------------------------
# CONNECTION / SENSOR STATUS
# ---------------------------------------------------------
st.markdown("---")
st.header("🚦 Hardware and sensor status")

if data_mode == "DEMO":
    status_values = ["Not connected"] * 4
    status_color = "off"
else:
    status_values = []
    for label, col in [
        ("ESP32", "Data Source"),
        ("RFID", "RFID"),
        ("Load cell", "Load (kg)"),
        ("IR sensors", "Loading Point"),
    ]:
        values = df[col].dropna().astype(str).str.strip()
        active = len(values) > 0 and any(v not in ["", "Not detected", "No signal", "nan"] for v in values)
        status_values.append("Data present" if active else "No signal")

sensor_cols = st.columns(4)
for col, label, value in zip(sensor_cols, ["ESP32 / gateway", "RFID reader", "Load cell + HX711", "IR / proximity"], status_values):
    col.metric(label, value)

st.caption("Connection status is inferred from the selected data source and available fields. A true device heartbeat will be added during ESP32 integration.")

# ---------------------------------------------------------
# KPI CALCULATIONS
# ---------------------------------------------------------
trucks = df[df["Type"].str.contains("truck", case=False, na=False)]
total_equipment = df["Equipment"].nunique()
waiting_trucks = int((trucks["Status"].str.lower() == "waiting").sum())
average_idle = float(df["Idle Time (min)"].fillna(0).mean()) if len(df) else 0.0

# Count transported material from trucks only to avoid adding the same load again at the crusher.
transported_material = float(trucks["Material (tonnes)"].fillna(0).sum())
crusher_records = df[df["Type"].str.contains("crusher", case=False, na=False)]
crusher_received = float(crusher_records["Material (tonnes)"].fillna(0).sum())

st.markdown("---")
st.header("📌 Fleet performance overview")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Equipment", total_equipment)
k2.metric("Material Transported", f"{transported_material:,.1f} T")
k3.metric("Average Idle Time", f"{average_idle:.1f} min")
k4.metric("Waiting Trucks", waiting_trucks)

if not crusher_records.empty:
    st.caption(f"Crusher-received quantity (reported separately): {crusher_received:,.1f} T. It is not added to truck-transported material.")

# ---------------------------------------------------------
# LIVE SENSOR READINGS / OPERATIONAL EVENTS
# ---------------------------------------------------------
st.markdown("---")
st.header("⚖️ Load cell and RFID readings")

load_col, rfid_col, event_col = st.columns(3)
valid_loads = df["Load (kg)"].dropna()
load_col.metric("Latest available load", f"{valid_loads.iloc[-1]:,.1f} kg" if not valid_loads.empty else "--")
rfid_values = df["RFID"].dropna().astype(str)
rfid_col.metric("RFID identities received", int(rfid_values[~rfid_values.isin(["", "Not detected", "nan"])].nunique()))
event_col.metric("Equipment records", len(df))

sensor_view_cols = ["Equipment", "RFID", "Load (kg)", "Location", "Event", "Timestamp"]
st.dataframe(df[sensor_view_cols], use_container_width=True, hide_index=True)

# ---------------------------------------------------------
# LOADING AND CRUSHER POINT MONITORING
# ---------------------------------------------------------
st.markdown("---")
st.header("📍 Loading-point and crusher-point monitoring")
p1, p2 = st.columns(2)

def point_summary(column_name, title, container):
    container.subheader(title)
    if column_name not in df.columns:
        container.info("Waiting for sensor data.")
        return
    vals = df[column_name].fillna("No signal").astype(str)
    active = vals[vals.str.lower().isin(["detected", "present", "occupied", "yes", "1", "true"])]
    container.metric("Presence detections", len(active))
    container.dataframe(
        pd.DataFrame({"Equipment": df["Equipment"], "Detection": vals}),
        use_container_width=True,
        hide_index=True
    )

point_summary("Loading Point", "🚜 Loading point", p1)
point_summary("Crusher Point", "🏭 Crusher point", p2)

# ---------------------------------------------------------
# EQUIPMENT MONITORING
# ---------------------------------------------------------
st.markdown("---")
st.header("🚜 Equipment monitoring")
display_cols = [
    "Equipment", "Type", "Status", "Cycle Time (min)", "Idle Time (min)",
    "Material (tonnes)", "Location", "Data Source"
]
st.dataframe(df[display_cols], use_container_width=True, hide_index=True)

# ---------------------------------------------------------
# ANALYSIS CHARTS
# ---------------------------------------------------------
chart1, chart2 = st.columns(2)

with chart1:
    st.subheader("Equipment status distribution")
    status_count = df["Status"].value_counts().reset_index()
    status_count.columns = ["Status", "Count"]
    fig_status = px.pie(status_count, names="Status", values="Count", hole=0.4)
    st.plotly_chart(fig_status, use_container_width=True)

with chart2:
    st.subheader("Idle time by equipment")
    fig_idle = px.bar(df, x="Equipment", y="Idle Time (min)", color="Type")
    st.plotly_chart(fig_idle, use_container_width=True)

st.subheader("📦 Material movement by equipment")
fig_material = px.bar(df, x="Equipment", y="Material (tonnes)", color="Type")
st.plotly_chart(fig_material, use_container_width=True)

# ---------------------------------------------------------
# OPERATIONAL INSIGHTS
# ---------------------------------------------------------
st.markdown("---")
st.header("💡 Operational insights")

if waiting_trucks > 0:
    st.warning(f"{waiting_trucks} truck(s) are marked as waiting. Review loading-point congestion and truck allocation.")
else:
    st.success("No trucks are currently marked as waiting in this dataset.")

if average_idle > 5:
    st.warning("Average idle time is above the prototype threshold. Review equipment utilization.")
else:
    st.info("Average idle time is within the prototype threshold.")

# ---------------------------------------------------------
# FUTURE INTEGRATION NOTES
# ---------------------------------------------------------
with st.expander("🔧 Sensor data format and future integration"):
    st.markdown("""
    **CSV columns expected by this dashboard**

    Required:
    - `Equipment` — for example, T1, T2, E1 or C1
    - `Type` — Dump Truck, Excavator or Crusher
    - `Status` — Loading, Hauling, Waiting, Dumping, Operating or Idle

    Optional sensor / operational fields:
    - `Load (kg)` — load-cell reading after calibration
    - `RFID` — truck identity from the RFID tag
    - `Loading Point` and `Crusher Point` — presence detection state
    - `Timestamp` — date and time of the reading
    - `Cycle Time (min)`, `Idle Time (min)`, `Material (tonnes)`
    - `Location`, `Event`, `Data Source`

    **Planned data path:** ESP32 → USB serial → Python gateway on your laptop → cloud data service/API → Streamlit dashboard.

    The deployed Streamlit website cannot directly read a USB device connected to your laptop. USB is suitable for local testing; cloud updates will need a gateway/API or a hosted database.
    """)

st.markdown("---")
st.caption(f"Mining Fleet Optimization System | {data_mode} | Python + Streamlit")
