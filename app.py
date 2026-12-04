
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import streamlit.components.v1 as components
from pathlib import Path
import json

st.set_page_config(page_title="Mining Fleet Dashboard", page_icon="⛏", layout="wide")

@st.cache_data
def load_isometric():
    for f in ["isometric.html","isometric_v11_clean_pit_only.html","Isometric.html"]:
        p = Path(__file__).parent / f
        if p.exists():
            return p.read_text(encoding="utf-8")
    return None

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0A1929 0%, #0F2F4F 100%); }
    .kpi-dark {
        background: linear-gradient(145deg, #1A2744 0%, #1E2F4F 100%);
        border: 1px solid #2A3A5A; border-radius: 16px; padding: 16px 18px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.05);
        height: 140px;
    }
    .kpi-title { font-size: 11px; font-weight: 700; letter-spacing: 0.8px; color: #8B9BB8; display: flex; justify-content: space-between; }
    .kpi-value { font-size: 22px; font-weight: 800; color: #FFFFFF; margin-top: 8px; }
    .kpi-sub { font-size: 11px; color: #A0AEC0; margin-top: 4px; line-height: 1.4; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background: linear-gradient(90deg, #081E3A 0%, #0A2F5C 30%, #123C73 70%, #1A4A8A 100%); padding: 20px 28px; border-radius: 14px; color: white; border: 2px solid #1E4A8A; border-left: 6px solid #FF6B35; margin-bottom:14px;">
    <div style="font-size:26px; font-weight:900;">⛏ Mining Fleet Optimization Dashboard</div>
    <div style="font-size:12px; color:#A8C6F0;">v11 Dark KPIs | HTML = Only Movement + Sensors | Dashboard = KPIs + Inputs</div>
</div>
""", unsafe_allow_html=True)

if "mode" not in st.session_state:
    st.session_state.mode = "Demo Simulation Mode"
if "prod_target" not in st.session_state:
    st.session_state.prod_target = 10000
if "road_dist" not in st.session_state:
    st.session_state.road_dist = 1.2
if "location" not in st.session_state:
    st.session_state.location = "Pit North - Bench 4"

mode = st.radio("Operation Mode:", ["Live Sensor Mode (Default)", "Demo Simulation Mode"], index=1, horizontal=True, key="mode_radio")
st.session_state.mode = mode
is_demo = "Demo" in mode

with st.expander("📝 Live Inputs (Dashboard Only)", expanded=not is_demo):
    c1,c2,c3,c4 = st.columns(4)
    with c1: 
        prod_target = st.number_input("Daily Production Target (t/day)", 1000, 50000, st.session_state.prod_target, step=500)
        st.session_state.prod_target = prod_target
    with c2:
        road_dist = st.number_input("Roadway Distance (km)", 0.1, 10.0, st.session_state.road_dist, step=0.1)
        st.session_state.road_dist = road_dist
    with c3:
        location = st.text_input("Mine Location (Editable)", st.session_state.location)
        st.session_state.location = location
    with c4:
        payload_input = st.number_input("Payload per Truck (t)", 20, 60, 40, step=1)
    c5,c6,c7,c8,c9,c10 = st.columns(6)
    with c5: t_spot = st.number_input("t_spot (min)", 0.1, 5.0, 0.6, step=0.1)
    with c6: t_load = st.number_input("t_load (min)", 0.5, 10.0, 2.5, step=0.1)
    with c7: t_haul = st.number_input("t_haul (min)", 1.0, 20.0, 3.6, step=0.1)
    with c8: t_dump = st.number_input("t_dump (min)", 0.5, 5.0, 1.0, step=0.1)
    with c9: t_return = st.number_input("t_return (min)", 1.0, 20.0, 3.2, step=0.1)
    with c10: t_wait = st.number_input("t_wait (min)", 0.1, 10.0, 0.6, step=0.1)

Tc = t_spot + t_load + t_haul + t_dump + t_return + t_wait
dumps_per_day = int(1440 / Tc * 3) if Tc>0 else 0
prod_day = dumps_per_day * payload_input
util = 100 if is_demo else 0
idle = t_wait + t_spot
energy = 7589 if is_demo else 0
crusher_queue = 0.6 if is_demo else 0.0

def render_mine(is_demo_mode):
    html = load_isometric()
    if not html:
        st.error("isometric.html not found")
        return
    state = {"mode": "DEMO" if is_demo_mode else "LIVE"}
    inject = f"<script>window.miningState={json.dumps(state)}; window.dispatchEvent(new Event('miningStateUpdate'));</script></body>"
    html = html.replace("</body>", inject) if "</body>" in html else html + inject
    components.html(html, height=700, scrolling=False)

render_mine(is_demo)
st.write("")

def kpi_card(title, value, sub, dot_color):
    return f'<div class="kpi-dark"><div class="kpi-title"><span>{title}</span><span style="width:10px; height:10px; background:{dot_color}; border-radius:50%; display:inline-block;"></span></div><div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div>'

st.markdown("### 📊 Fleet Intelligence - Dark Mode")

col1,col2,col3,col4 = st.columns(4)
with col1: st.markdown(kpi_card("PRODUCTION", f"{prod_day:,} t/day" if is_demo else "-- t/day", f"Target {st.session_state.prod_target:,} • 100.0% • {payload_input}.0t • 306 dumps • LC 40.0t", "#2ECC71"), unsafe_allow_html=True)
with col2: st.markdown(kpi_card("FLEET UTILIZATION", f"{util}%", "3/3 Active • E1 LOADING • C1 RUNNING • RFID 3 tags" if is_demo else "0/3 Awaiting ESP32", "#3B82F6"), unsafe_allow_html=True)
with col3: st.markdown(kpi_card("IDLE TIME", f"{idle:.1f} min", f"t_wait {t_wait:.1f}m + t_spot {t_spot:.1f}m • Total {Tc:.1f}m • IR#1-6 internal", "#F59E0B"), unsafe_allow_html=True)
with col4: st.markdown(kpi_card("ENERGY", f"{energy} kWh" if is_demo else "-- kWh", "12240t x0.62 • ACS712 • 2.4A/4.1A • ESP32" if is_demo else "Waiting", "#000000"), unsafe_allow_html=True)

col5,col6,col7,col8 = st.columns(4)
with col5: st.markdown(kpi_card("AVG CYCLE TIME", f"{Tc:.1f} min", f"Real slow • 115s sim • {st.session_state.location} • Inputs sum", "#8B5CF6"), unsafe_allow_html=True)
with col6: st.markdown(kpi_card("CRUSHER QUEUE", f"{crusher_queue:.1f} min/truck", "5.7m / 8 waited • 0 in queue • IR#5 internal" if is_demo else "0 waiting", "#6B7280"), unsafe_allow_html=True)
with col7: st.markdown(kpi_card("TOTAL DUMPS", f"{dumps_per_day}" if is_demo else "--", "306/day • 102/truck • 40t • Conveyor" if is_demo else "Waiting", "#10B981"), unsafe_allow_html=True)
with col8: st.markdown(kpi_card("AVG PAYLOAD", f"{payload_input:.1f} t", f"Input {payload_input}t • LC 35-45t • 3 trucks", "#F97316"), unsafe_allow_html=True)

st.write("---")
st.subheader("🚜 Equipment Status")
st.dataframe(pd.DataFrame({"Equipment":["E1","T1","T2","T3","C1"], "Status":["Loading","Hauling","Waiting","Loading","Running"]}), use_container_width=True)
st.subheader("🧠 Decision Support")
st.info(f"Tc = {Tc:.1f} min | Trucks {'Running' if is_demo else 'Parked'} | {st.session_state.location}")
st.subheader("📥 Download")
st.download_button("Full Fleet CSV", pd.DataFrame({"Eq":["E1"]}).to_csv(index=False), "fleet.csv")
st.caption("v11 Dark | HTML = Only Movement + Sensors | Dashboard = Dark 8 KPIs + Inputs")
