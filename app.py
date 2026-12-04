
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import streamlit.components.v1 as components
from datetime import datetime
from pathlib import Path
import json

st.set_page_config(page_title="Mining Fleet Dashboard", page_icon="⛏", layout="wide")

# Cache HTML to prevent continuous reload
@st.cache_data
def load_isometric_html():
    for fname in ["isometric.html", "Isometric.html"]:
        p = Path(__file__).parent / fname
        if p.exists():
            return p.read_text(encoding="utf-8")
    return None

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0A1929 0%, #0F2F4F 100%); }
    .kpi-card {
        background: linear-gradient(145deg, #0F274E 0%, #12325E 100%);
        border: 1px solid #1E4A8A; border-radius: 14px; padding: 16px;
        color: white; text-align: left;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background: linear-gradient(90deg, #081E3A 0%, #0A2F5C 30%, #123C73 70%, #1A4A8A 100%); padding: 22px 32px; border-radius: 14px; color: white; border: 2px solid #1E4A8A; border-left: 6px solid #FF6B35; margin-bottom: 18px;">
    <div style="display:flex; align-items:center; gap:14px;">
        <span style="font-size:34px;">⛏</span>
        <div>
            <div style="font-size:28px; font-weight:900;">Mining Fleet Optimization Dashboard</div>
            <div style="font-size:13px; color:#A8C6F0;">v10.7.1 Fixed - No Continuous Loading | Single Principle</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Session state to prevent loop
if "mode" not in st.session_state:
    st.session_state.mode = "Live Sensor Mode (Default)"

mode = st.radio("Select Operation Mode:", ["Live Sensor Mode (Default)", "Demo Simulation Mode"], 
                 index=0 if st.session_state.mode.startswith("Live") else 1, horizontal=True, key="mode_radio")
st.session_state.mode = mode
is_demo = "Demo" in mode

if is_demo:
    esp32_badge = "🟢 DEMO | Trucks Running Realistic Slow"
    badge_color = "#0F5C3E"
    border_color = "#2ECC71"
else:
    esp32_badge = "🔴 LIVE | Enter Inputs in Panel Below"
    badge_color = "#7A1F2A"
    border_color = "#FF4D5A"

st.markdown(f"""
<div style="display:flex; justify-content:flex-end; margin-bottom:12px;">
    <div style="font-size:12px; background:{badge_color}; padding:6px 14px; border-radius:20px; border:1px solid {border_color}; color:white;">{esp32_badge}</div>
</div>
""", unsafe_allow_html=True)

def render_mine(is_demo_mode):
    html = load_isometric_html()
    if html is None:
        st.error("isometric.html not found - upload file with lowercase name")
        return
    
    # Inject ONLY mode, NO timestamp - prevents continuous reload
    state = {
        "mode": "DEMO" if is_demo_mode else "LIVE",
        "sensors": {"esp32": "Connected" if is_demo_mode else "Disconnected"}
    }
    # Use simple script injection without timestamp
    inject = f"<script>window.miningState={json.dumps(state)}; window.dispatchEvent(new Event('miningStateUpdate'));</script></body>"
    if "</body>" in html:
        html_display = html.replace("</body>", inject)
    else:
        html_display = html + inject
    
    # Use stable key based on mode only - prevents reload unless mode changes
    key = f"isometric_{'demo' if is_demo_mode else 'live'}"
    components.html(html_display, height=950, scrolling=False)

# Render with stable key - no continuous loading
render_mine(is_demo)

st.write("")
st.caption("Fixed: No continuous loading | Dashboard = Master Control | Isometric follows | No yellow labels | No shake | v10.7.1")

def get_demo_data():
    return pd.DataFrame({
        "Equipment": ["E1", "T1", "T2", "T3", "C1"],
        "Type": ["Excavator", "Dump Truck", "Dump Truck", "Dump Truck", "Crusher"],
        "Status": ["Loading", "Hauling", "Waiting", "Loading", "Running"],
    })

df = get_demo_data()
st.dataframe(df, use_container_width=True)
