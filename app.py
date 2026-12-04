
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import streamlit.components.v1 as components
from datetime import datetime, timedelta
from pathlib import Path
import json, random

st.set_page_config(page_title="Mining Fleet Dashboard", page_icon="⛏", layout="wide")

# CACHED HTML LOAD - prevents website continuous loading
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
        border: 1px solid #1E4A8A; border-radius: 14px; padding: 16px; color: white;
        box-shadow: 0 6px 18px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.1);
    }
    .equipment-row { display:flex; justify-content:space-between; padding:10px 14px; border-radius:8px; margin:6px 0; font-size:13px; border:1px solid #1E4A8A; background: linear-gradient(90deg, #0F274E, #12325E); color:white; }
    .decision-card { background: linear-gradient(145deg, #0F274E, #1A3A6E); border:1px solid #1E4A8A; border-radius:12px; padding:14px; color:white; margin:8px 0; }
</style>
""", unsafe_allow_html=True)

# HEADER - SAME AS BEFORE
st.markdown("""
<div style="background: linear-gradient(90deg, #081E3A 0%, #0A2F5C 30%, #123C73 70%, #1A4A8A 100%); padding: 22px 32px; border-radius: 14px; color: white; border: 2px solid #1E4A8A; border-left: 6px solid #FF6B35; box-shadow: 0 6px 25px rgba(0,0,0,0.5); margin-bottom: 18px;">
    <div style="display:flex; align-items:center; gap:14px;">
        <span style="font-size:34px;">⛏</span>
        <div>
            <div style="font-size:28px; font-weight:900; letter-spacing:0.5px;">Mining Fleet Optimization Dashboard</div>
            <div style="font-size:13px; margin-top:4px; color:#A8C6F0; letter-spacing:0.3px;">IoT-Integrated Mining Fleet - Live Ready Architecture | Realistic Operations | ESP32 + RFID + IR + Load Cell</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

if "mode" not in st.session_state:
    st.session_state.mode = "Live Sensor Mode (Default)"

mode = st.radio("Select Operation Mode:", ["Live Sensor Mode (Default)", "Demo Simulation Mode"], 
                index=0 if st.session_state.mode.startswith("Live") else 1, horizontal=True, key="mode_radio")
st.session_state.mode = mode
is_demo = "Demo" in mode

if is_demo:
    badge = "🟢 MODE: DEMO SIMULATION | DATA: SIMULATED | TRUCKS: RUNNING REALISTIC SLOW | SENSORS: ALL CONNECTED"
    badge_color = "#0F5C3E"; border_color = "#2ECC71"
else:
    badge = "🔴 MODE: LIVE SENSOR | ESP32: DISCONNECTED | STATUS: STANDBY - TRUCKS PARKED, WAITING FOR INPUTS"
    badge_color = "#7A1F2A"; border_color = "#FF4D5A"

st.markdown(f'<div style="display:flex; justify-content:flex-end; margin-bottom:12px;"><div style="font-size:12px; background:{badge_color}; padding:6px 14px; border-radius:20px; border:1px solid {border_color}; color:white;">{badge}</div></div>', unsafe_allow_html=True)

# ISOMETRIC - ONLY THIS AREA REPLACED, EVERYTHING ELSE BELOW SAME AS BEFORE
def render_mine(is_demo_mode):
    html = load_isometric_html()
    if html is None:
        st.error("isometric.html not found - upload lowercase isometric.html")
        return
    state = {"mode": "DEMO" if is_demo_mode else "LIVE"}
    inject = f"<script>window.miningState={json.dumps(state)}; window.dispatchEvent(new Event('miningStateUpdate'));</script></body>"
    html_display = html.replace("</body>", inject) if "</body>" in html else html + inject
    key = f"isometric_{'demo' if is_demo_mode else 'live'}"
    components.html(html_display, height=950, scrolling=False)

render_mine(is_demo)
st.write("")

# === BELOW HTML - ORIGINAL WEBSITE AS BEFORE - RESTORED ===

def get_demo_data():
    return pd.DataFrame({
        "Equipment": ["E1", "T1", "T2", "T3", "C1"],
        "Type": ["Excavator", "Dump Truck", "Dump Truck", "Dump Truck", "Crusher"],
        "Status": ["Loading", "Hauling", "Waiting (Crusher Queue)", "Loading", "Running"],
        "Cycle Time (min)": [8, 25, 32, 27, 0],
        "Idle Time (min)": [2, 3, 12, 5, 1],
        "Material (tonnes)": [0, 35, 30, 38, 103],
        "Truck ID (RFID)": ["EX01", "T001", "T002", "T003", "CR01"],
        "Travel Time": ["0 min", "4.8 min", "5.1 min", "4.5 min", "0 min"],
        "Waiting Time": ["0 min", "2.1 min", "12.5 min", "1.2 min", "0 min"],
        "Current (A)": [12.5, 3.2, 3.1, 3.4, 18.6],
        "Location": ["Pit North - Bench 4", "Haul Road - Sec 2", "Crusher Queue", "Pit North - Bench 4", "Crusher Point"]
    })

df = get_demo_data()

# KPI SECTION - ORIGINAL
if not is_demo:
    st.markdown('<div style="background: linear-gradient(90deg, #0E3A6E, #1A4A8A); padding:10px 18px; border-radius:10px; color:#FF8E8E; border:1px solid #7A1F2A; font-size:13px; text-align:center;">🔴 LIVE MODE ACTIVE: Waiting for ESP32 - Enter Production Target, Road Distance, Location in Isometric Live Panel Above</div>', unsafe_allow_html=True)
    st.write("")
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown('<div class="kpi-card"><div style="font-size:11px; color:#8AB4F8;">Production</div><div style="font-size:22px; font-weight:800; margin-top:6px;">-- t/day</div><div style="font-size:10px; color:#6CA0E0; margin-top:4px;">Target: Enter in Live Panel</div></div>', unsafe_allow_html=True)
    with c2:
        fig = go.Figure(go.Indicator(mode="gauge+number", value=0, title={'text':"Equipment Utilization", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#333"}, 'bgcolor':"#0F274E"}))
        fig.update_layout(height=160, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig, use_container_width=True, key="util_live")
    with c3:
        fig2 = go.Figure(go.Indicator(mode="gauge+number", value=0, title={'text':"Idle Time", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#333"}, 'bgcolor':"#0F274E"}))
        fig2.update_layout(height=160, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig2, use_container_width=True, key="idle_live")
    with c4: st.markdown('<div class="kpi-card" style="height:160px;"><div style="font-size:11px; color:#8AB4F8;">Energy Consumption</div><div style="font-size:22px; font-weight:800; margin-top:6px;">-- kWh</div><div style="font-size:10px; color:#6CA0E0; margin-top:4px;">Waiting for sensor inputs</div></div>', unsafe_allow_html=True)
else:
    st.markdown('<div style="background: linear-gradient(90deg, #0F5C3E, #14966B); padding:10px 18px; border-radius:10px; color:white; border:1px solid #2ECC71; font-size:13px; text-align:center;">🟢 DEMO SIMULATION ACTIVE - Cycle Time Tc = t_spot+t_load+t_haul+t_dump+t_return+t_wait | Realistic Slow Speed 20km/h</div>', unsafe_allow_html=True)
    st.write("")
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown('<div class="kpi-card"><div style="font-size:11px; color:#8AB4F8;">Production</div><div style="font-size:22px; font-weight:800; margin-top:6px;">8,250 t/day</div><div style="font-size:10px; color:#FF6B6B; margin-top:4px;">Target: 10,000 | <b>-18% loss</b></div></div>', unsafe_allow_html=True)
    with c2:
        fig = go.Figure(go.Indicator(mode="gauge+number", value=72, title={'text':"Equipment Utilization", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#4FC3F7"}, 'bgcolor':"#0F274E"}))
        fig.update_layout(height=160, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig, use_container_width=True, key="util_demo")
    with c3:
        fig2 = go.Figure(go.Indicator(mode="gauge+number", value=18, title={'text':"Idle Time", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#81D4FA"}, 'bgcolor':"#0F274E"}))
        fig2.update_layout(height=160, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig2, use_container_width=True, key="idle_demo")
    with c4: st.markdown('<div class="kpi-card" style="height:160px;"><div style="font-size:11px; color:#8AB4F8;">Energy Consumption</div><div style="font-size:22px; font-weight:800; margin-top:6px;">1,240 kWh</div><div style="font-size:10px; color:#6CA0E0; margin-top:4px;">(per shift) ACS712</div></div>', unsafe_allow_html=True)

st.write("---")

# EQUIPMENT STATUS - ORIGINAL
st.subheader("🚜 Equipment Status - Live Fleet")
for _, row in df.iterrows():
    color = "#0F5C3E" if "Running" in row["Status"] or "Hauling" in row["Status"] or "Loading" in row["Status"] else "#7A1F2A" if "Waiting" in row["Status"] else "#0E3A6E"
    st.markdown(f'<div class="equipment-row" style="border-left:4px solid {color};"><span><b>{row["Equipment"]}</b> - {row["Type"]} | {row["Truck ID (RFID)"]} | {row["Location"]}</span><span>{row["Status"]} | Cycle: {row["Cycle Time (min)"]} min | Travel: {row["Travel Time"]}</span></div>', unsafe_allow_html=True)

st.write("---")

# DECISION SUPPORT - ORIGINAL
st.subheader("🧠 Decision Support System")
col1, col2 = st.columns(2)
with col1:
    st.markdown('<div class="decision-card"><b>⚠ Crusher Queue Alert</b><br><span style="font-size:12px; color:#FFB74D;">T2 waiting 12.5 min at crusher - Consider staggering dispatch<br>Avg Queue Time: 5.2 min | Trucks affected: 1/3</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="decision-card"><b>📊 Production Optimization</b><br><span style="font-size:12px; color:#81D4FA;">Current cycle 25-32 min, target <28 min<br>Recommendation: Reduce t_wait, increase to 4 trucks</span></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="decision-card"><b>⛽ Fuel & Energy</b><br><span style="font-size:12px; color:#A5D6A7;">Avg payload 35-45t (Load Cell) | Energy 1,240 kWh/shift<br>Haul distance 1.2km @ 20km/h = 3.6 min theoretical</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="decision-card"><b>🔧 Hardware Status</b><br><span style="font-size:12px;">ESP32: {"Connected (DEMO)" if is_demo else "Disconnected (LIVE - Awaiting)"} | RFID: {"4 tags active" if is_demo else "Awaiting"} | IR: {"3 sensors active" if is_demo else "Awaiting"} | Load Cell: {"45t reading" if is_demo else "Waiting - Truck parked"}</span></div>', unsafe_allow_html=True)

st.write("---")

# PRODUCTION TREND - ORIGINAL
st.subheader("📈 Production Trend (Last 7 Days)")
dates = [(datetime.now() - timedelta(days=i)).strftime("%m/%d") for i in range(6,-1,-1)]
prod_vals = [7200, 8100, 8250, 7900, 8350, 8250, 8500] if is_demo else [0,0,0,0,0,0,0]
fig_trend = go.Figure()
fig_trend.add_trace(go.Scatter(x=dates, y=prod_vals, mode='lines+markers', line=dict(color='#4FC3F7', width=3), marker=dict(size=8)))
fig_trend.update_layout(height=250, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"), margin=dict(l=20,r=20,t=20,b=20), xaxis=dict(gridcolor="#1E4A8A"), yaxis=dict(gridcolor="#1E4A8A", title="Tonnes/day"))
st.plotly_chart(fig_trend, use_container_width=True)

st.write("---")

# DOWNLOAD - ORIGINAL
st.subheader("📥 Download Production Data")
df_all = get_demo_data()
df_dumper = df_all[df_all["Type"]=="Dump Truck"]
df_exc = df_all[df_all["Type"]=="Excavator"]
col1, col2, col3, col4 = st.columns(4)
with col1: st.download_button("📄 Full Fleet Data (CSV)", df_all.to_csv(index=False), "mining_fleet_full_data.csv", "text/csv")
with col2: st.download_button("🚛 Dumper Data (CSV)", df_dumper.to_csv(index=False), "dumper_data.csv", "text/csv")
with col3: st.download_button("🏗 Excavator Data (CSV)", df_exc.to_csv(index=False), "excavator_data.csv", "text/csv")
with col4:
    prod_summary = pd.DataFrame({"Metric":["Production","Target","Loss","Equipment Utilization","Idle Time","Energy","Avg Queue Time","Avg Payload"], "Value":["8250 t/day","10000 t/day","-18% (1750 t/day)","72%","18%","1240 kWh","5.2 min","38t (35-45t Load Cell)"], "Source":["IR+LoadCell","Setpoint","Calculated","RFID+IR","IR Sensors","ACS712","IR Sensors","Load Cell"]})
    st.download_button("📊 Production Summary (CSV)", prod_summary.to_csv(index=False), "production_summary.csv", "text/csv")

st.caption("Mining Fleet Optimization | v10.7.1 Fixed No Continuous Loading | Website Original Restored | Isometric Only Replaced | Single Principle Control | Harsha | 2026")
