
import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Mining Fleet Dashboard",
    page_icon="⛏️",
    layout="wide"
)

st.title("⛏️ Mining Fleet Optimization Dashboard")
st.subheader("IoT-Integrated Mining Fleet Optimization and Operational Intelligence")

st.markdown("---")

# -------------------------------
# SAMPLE MINING EQUIPMENT DATA
# -------------------------------

data = {
    "Equipment": ["E1", "T1", "T2", "T3", "C1"],
    "Type": [
        "Excavator",
        "Dump Truck",
        "Dump Truck",
        "Dump Truck",
        "Crusher"
    ],
    "Status": [
        "Loading",
        "Operating",
        "Waiting",
        "Operating",
        "Running"
    ],
    "Cycle Time (min)": [8, 25, 32, 27, 0],
    "Idle Time (min)": [2, 3, 12, 5, 1],
    "Material (tonnes)": [0, 35, 30, 38, 103]
}

df = pd.DataFrame(data)

# -------------------------------
# KEY PERFORMANCE INDICATORS
# -------------------------------

total_equipment = len(df)

total_material = df["Material (tonnes)"].sum()

average_idle = df["Idle Time (min)"].mean()

waiting_trucks = len(
    df[(df["Type"] == "Dump Truck") &
       (df["Status"] == "Waiting")]
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Equipment", total_equipment)
col2.metric("Material Moved", f"{total_material} T")
col3.metric("Average Idle Time", f"{average_idle:.1f} min")
col4.metric("Waiting Trucks", waiting_trucks)

st.markdown("---")

# -------------------------------
# EQUIPMENT STATUS
# -------------------------------

st.header("🚜 Equipment Monitoring")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

# -------------------------------
# EQUIPMENT STATUS CHART
# -------------------------------

st.header("📊 Equipment Status Analysis")

status_count = df["Status"].value_counts().reset_index()
status_count.columns = ["Status", "Count"]

fig1 = px.pie(
    status_count,
    names="Status",
    values="Count",
    title="Equipment Status Distribution",
    hole=0.4
)

st.plotly_chart(fig1, use_container_width=True)

# -------------------------------
# IDLE TIME ANALYSIS
# -------------------------------

st.header("⏱️ Idle Time Analysis")

fig2 = px.bar(
    df,
    x="Equipment",
    y="Idle Time (min)",
    color="Type",
    title="Idle Time of Mining Equipment"
)

st.plotly_chart(fig2, use_container_width=True)

# -------------------------------
# MATERIAL MOVEMENT
# -------------------------------

st.header("📦 Material Movement Analysis")

fig3 = px.bar(
    df,
    x="Equipment",
    y="Material (tonnes)",
    color="Type",
    title="Material Handled by Equipment"
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------------
# OPERATIONAL RECOMMENDATIONS
# -------------------------------

st.header("💡 Operational Recommendations")

if waiting_trucks > 0:
    st.warning(
        f"{waiting_trucks} dump truck(s) are waiting. "
        "Check loading point congestion and truck allocation."
    )
else:
    st.success("No waiting trucks detected.")

if average_idle > 5:
    st.warning(
        "Average idle time is high. Review equipment utilization."
    )
else:
    st.success("Equipment idle time is within the sample target.")

st.markdown("---")

st.caption(
    "Mining Fleet Optimization System | "
    "Prototype Dashboard | Python + Streamlit"
)
