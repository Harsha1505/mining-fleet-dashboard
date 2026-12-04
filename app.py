
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import streamlit.components.v1 as components
import random, json
from datetime import datetime, timedelta
from pathlib import Path

st.set_page_config(page_title="Mining Fleet Dashboard", page_icon="⛏", layout="wide")

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0A1929 0%, #0F2F4F 100%); }
    .kpi-card {
        background: linear-gradient(145deg, #0F274E 0%, #12325E 100%);
        border: 1px solid #1E4A8A; border-radius: 14px; padding: 16px;
        color: white; text-align: left;
        box-shadow: 0 6px 18px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.1);
    }
    .equipment-row { display:flex; justify-content:space-between; padding:8px 12px; border-radius:8px; margin:6px 0; font-size:13px; border:1px solid #1E4A8A; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background: linear-gradient(90deg, #081E3A 0%, #0A2F5C 30%, #123C73 70%, #1A4A8A 100%); padding: 22px 32px; border-radius: 14px; color: white; border: 2px solid #1E4A8A; border-left: 6px solid #FF6B35; box-shadow: 0 6px 25px rgba(0,0,0,0.5); margin-bottom: 18px;">
    <div style="display:flex; align-items:center; gap:14px;">
        <span style="font-size:34px;">⛏</span>
        <div>
            <div style="font-size:28px; font-weight:900; letter-spacing:0.5px;">Mining Fleet Optimization Dashboard</div>
            <div style="font-size:13px; margin-top:4px; color:#A8C6F0; letter-spacing:0.3px;">IoT-Integrated Mining Fleet - Single Principle Integrated | Isometric v10.7 Clean</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

mode = st.radio("Select Operation Mode:", ["Live Sensor Mode (Default)", "Demo Simulation Mode"], index=0, horizontal=True)
is_demo = "Demo" in mode

if is_demo:
    esp32_badge = "🟢 MODE: DEMO SIMULATION | TRUCKS RUNNING REALISTIC SLOW"
    badge_color = "#0F5C3E"
    border_color = "#2ECC71"
else:
    esp32_badge = "🔴 MODE: LIVE SENSOR | ESP32 DISCONNECTED | ENTER INPUTS IN ISOMETRIC PANEL"
    badge_color = "#7A1F2A"
    border_color = "#FF4D5A"

st.markdown(f"""
<div style="display:flex; justify-content:flex-end; margin-bottom:12px;">
    <div style="font-size:12px; background:{badge_color}; padding:6px 14px; border-radius:20px; border:1px solid {border_color}; color:white;">{esp32_badge}</div>
</div>
""", unsafe_allow_html=True)

def render_mine(is_demo_mode):
    html = None
    for fname in ["isometric.html", "Isometric.html"]:
        p = Path(__file__).parent / fname
        if p.exists():
            html = p.read_text(encoding="utf-8")
            break
    if html is None:
        st.warning("isometric.html not found - upload isometric.html (lowercase) to repo")
        return
    state = {
        "mode": "DEMO" if is_demo_mode else "LIVE",
        "sensors": {"esp32": "Connected" if is_demo_mode else "Disconnected", "valid": True},
        "timestamp": datetime.now().isoformat()
    }
    inject = f"<script>window.miningState={json.dumps(state)}; window.dispatchEvent(new CustomEvent('miningStateUpdate', {{detail: window.miningState}}));</script></body>"
    if "</body>" in html:
        html = html.replace("</body>", inject)
    else:
        html = html + inject
    components.html(html, height=1150, scrolling=False)

render_mine(is_demo)
st.write("")

def get_demo_data():
    return pd.DataFrame({
        "Equipment": ["E1", "T1", "T2", "T3", "C1"],
        "Type": ["Excavator", "Dump Truck", "Dump Truck", "Dump Truck", "Crusher"],
        "Status": ["Loading", "Hauling", "Waiting (Crusher Queue)", "Loading", "Running"],
        "Cycle Time (min)": [8, 25, 32, 27, 0],
        "Idle Time (min)": [2, 3, 12, 5, 1],
    })

df = get_demo_data()
if not is_demo:
    st.markdown('<div style="background: linear-gradient(90deg, #0E3A6E, #1A4A8A); padding:10px 18px; border-radius:10px; color:#FF8E8E; border:1px solid #7A1F2A; font-size:13px; text-align:center;">🔴 LIVE MODE: Enter Production Target, Road Distance, Location in Isometric Panel Above → All KPIs will use those inputs</div>', unsafe_allow_html=True)
else:
    st.markdown('<div style="background: linear-gradient(90deg, #0F5C3E, #14966B); padding:10px 18px; border-radius:10px; color:white; border:1px solid #2ECC71; font-size:13px; text-align:center;">🟢 DEMO: Realistic Slow Trucks | Tc = t_spot+t_load+t_haul+t_dump+t_return+t_wait (hidden) | Single Control Principle</div>', unsafe_allow_html=True)

st.write("---")
st.header("📥 Download Production Data")
df_all = get_demo_data()
col1, col2 = st.columns(2)
with col1: st.download_button("📄 Full Fleet Data (CSV)", df_all.to_csv(index=False), "mining_fleet_full_data.csv", "text/csv")
with col2: 
    prod_summary = pd.DataFrame({"Metric":["Production","Target","Loss"], "Value":["8250 t/day","10000 t/day","-18%"]})
    st.download_button("📊 Production Summary (CSV)", prod_summary.to_csv(index=False), "production_summary.csv", "text/csv")

st.caption("v10.7 Clean Integrated | Single Principle: Dashboard radio = Master → Isometric follows | No duplicate controls | No yellow labels | No shake")
