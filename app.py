import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import streamlit.components.v1 as components
import random
from datetime import datetime, timedelta
from pathlib import Path
import json

st.set_page_config(page_title="Mining Fleet Dashboard", page_icon="⛏", layout="wide")

st.markdown("""
<div style="background: linear-gradient(90deg, #081E3A 0%, #0A2F5C 30%, #123C73 70%, #1A4A8A 100%); padding: 22px 32px; border-radius: 14px; color: white; border: 2px solid #1E4A8A; border-left: 6px solid #FF6B35; margin-bottom: 18px;">
    <div style="display:flex; gap:14px;"><span style="font-size:34px;">⛏</span>
    <div><div style="font-size:28px; font-weight:900;">Mining Fleet Optimization Dashboard</div>
    <div style="font-size:13px; color:#A8C6F0;">Isometric Fleet Intelligence v10.1 | Developed by Harsha</div></div></div>
</div>
""", unsafe_allow_html=True)

mode = st.radio("Select Operation Mode:", ["Live Sensor Mode (Default)", "Demo Simulation Mode"], index=0, horizontal=True)
is_demo = "Demo" in mode

# NEW ISOMETRIC - replaces old PNG
def render_mine(is_demo_mode):
    for name in ["isometric.html", "Isometric.html"]:
        p = Path(__file__).parent / name
        if p.exists():
            html = p.read_text(encoding="utf-8")
            state = {"mode": "DEMO" if is_demo_mode else "LIVE", "sensors": {"esp32": "Connected" if is_demo_mode else "Disconnected", "valid": True}}
            html = html.replace("</body>", f"<script>window.miningState={json.dumps(state)}</script></body>")
            components.html(html, height=820, scrolling=False)
            return
    st.error("isometric.html not found - check file name is lowercase")

render_mine(is_demo)

def get_demo_data():
    return pd.DataFrame({
        "Equipment": ["E1", "T1", "T2", "T3", "C1"],
        "Type": ["Excavator", "Dump Truck", "Dump Truck", "Dump Truck", "Crusher"],
        "Status": ["Loading", "Hauling", "Waiting (Crusher Queue)", "Loading", "Running"],
        "Cycle Time (min)": [8, 25, 32, 27, 0],
        "Idle Time (min)": [2, 3, 12, 5, 1],
    })

df = get_demo_data()
c1,c2,c3,c4 = st.columns(4)
with c1: st.metric("Production", "8,250 t/day", "-18% loss")
with c2: st.metric("Utilization", "72%")
with c3: st.metric("Idle Time", "18%")
with c4: st.metric("Energy", "1,240 kWh")

left, right = st.columns([1.2, 1])
with left:
    st.write("### Equipment Status")
    st.dataframe(df, use_container_width=True)
with right:
    st.error("Production Loss -18% (1,750 t/day)\n\nRoot Cause: Crusher queue\n\nAction: Redirect Truck 2")

st.download_button("📄 Full Fleet CSV", df.to_csv(index=False), "fleet.csv")
st.caption("Mining Fleet Optimization System | Version 10.1 | Developed by Harsha")
