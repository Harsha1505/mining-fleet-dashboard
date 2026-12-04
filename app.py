
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit.components.v1 as components
import base64, os, random, json
from datetime import datetime, timedelta
from pathlib import Path

st.set_page_config(page_title="Mining Fleet Dashboard", page_icon="⛏", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #0A1929 0%, #0F2F4F 100%); }
.main-header {
background: linear-gradient(90deg, #0A2F5C 0%, #123C73 100%);
padding: 14px 20px; border-radius: 12px; color: white;
border: 1px solid #1E4A8A; box-shadow: 0 4px 20px rgba(0,0,0,0.4);
margin-bottom: 15px;
}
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
<div style="font-size:13px; margin-top:4px; color:#A8C6F0; letter-spacing:0.3px;">IoT-Integrated Mining Fleet - Live Ready Architecture | Realistic Operations | Isometric Clean v12.2 + Live Inputs from HTML</div>
</div>
</div>
</div>
""", unsafe_allow_html=True)

mode = st.radio("Select Operation Mode:", ["Live Sensor Mode (Default)", "Demo Simulation Mode"], index=0, horizontal=True)
is_demo = "Demo" in mode

if is_demo:
    esp32_badge = "🟢 Real-time | ESP32 Connected (Demo) | Trucks Running"
    badge_color = "#0F5C3E"
    border_color = "#2ECC71"
else:
    esp32_badge = "🔴 Not Connected - Waiting for ESP32 | Trucks Parked"
    badge_color = "#7A1F2A"
    border_color = "#FF4D5A"

st.markdown(f"""
<div style="display:flex; justify-content:flex-end; margin-bottom:12px;">
<div style="font-size:12px; background:{badge_color}; padding:6px 14px; border-radius:20px; border:1px solid {border_color}; color:white;">{esp32_badge}</div>
</div>
""", unsafe_allow_html=True)

# === HTML INPUTS INSERTED HERE - NO OTHER CHANGE ===
if "prod_target" not in st.session_state:
    st.session_state.prod_target = 10000
if "road_dist" not in st.session_state:
    st.session_state.road_dist = 1.2
if "location" not in st.session_state:
    st.session_state.location = "Pit North - Bench 4"
if "payload" not in st.session_state:
    st.session_state.payload = 40
if "t_spot" not in st.session_state:
    st.session_state.t_spot = 0.6
if "t_load" not in st.session_state:
    st.session_state.t_load = 2.5
if "t_haul" not in st.session_state:
    st.session_state.t_haul = 3.6
if "t_dump" not in st.session_state:
    st.session_state.t_dump = 1.0
if "t_return" not in st.session_state:
    st.session_state.t_return = 3.2
if "t_wait" not in st.session_state:
    st.session_state.t_wait = 0.6

# INSERTED INPUTS FROM HTML - EXACT SAME AS HTML
with st.expander("📝 Live Inputs - From HTML (Production, Roadway, Location, Cycle Times)", expanded=not is_demo):
    c1,c2,c3,c4 = st.columns(4)
    with c1:
        prod_target = st.number_input("Daily Production Target (t/day)", 1000, 50000, st.session_state.prod_target, step=500, key="prod_target_input")
        st.session_state.prod_target = prod_target
    with c2:
        road_dist = st.number_input("Roadway Distance (km)", 0.1, 10.0, st.session_state.road_dist, step=0.1, key="road_dist_input")
        st.session_state.road_dist = road_dist
    with c3:
        location = st.text_input("Mine Location (Editable)", st.session_state.location, key="location_input")
        st.session_state.location = location
    with c4:
        payload = st.number_input("Payload per Truck (t) - LC 35-45t", 20, 60, st.session_state.payload, step=1, key="payload_input")
        st.session_state.payload = payload
    c5,c6,c7,c8,c9,c10 = st.columns(6)
    with c5:
        t_spot = st.number_input("t_spot (min)", 0.1, 5.0, st.session_state.t_spot, step=0.1, key="t_spot_input")
        st.session_state.t_spot = t_spot
    with c6:
        t_load = st.number_input("t_load (min)", 0.5, 10.0, st.session_state.t_load, step=0.1, key="t_load_input")
        st.session_state.t_load = t_load
    with c7:
        t_haul = st.number_input("t_haul (min)", 1.0, 20.0, st.session_state.t_haul, step=0.1, key="t_haul_input")
        st.session_state.t_haul = t_haul
    with c8:
        t_dump = st.number_input("t_dump (min)", 0.5, 5.0, st.session_state.t_dump, step=0.1, key="t_dump_input")
        st.session_state.t_dump = t_dump
    with c9:
        t_return = st.number_input("t_return (min)", 1.0, 20.0, st.session_state.t_return, step=0.1, key="t_return_input")
        st.session_state.t_return = t_return
    with c10:
        t_wait = st.number_input("t_wait (min)", 0.1, 10.0, st.session_state.t_wait, step=0.1, key="t_wait_input")
        st.session_state.t_wait = t_wait

    Tc = st.session_state.t_spot + st.session_state.t_load + st.session_state.t_haul + st.session_state.t_dump + st.session_state.t_return + st.session_state.t_wait
    st.markdown(f"""
    <div style="background:#0F274E; border:1px solid #1E4A8A; border-radius:8px; padding:10px; margin-top:10px; color:white; font-size:12px;">
        <b>Cycle Time Tc = t_spot({st.session_state.t_spot}) + t_load({st.session_state.t_load}) + t_haul({st.session_state.t_haul}) + t_dump({st.session_state.t_dump}) + t_return({st.session_state.t_return}) + t_wait({st.session_state.t_wait}) = {Tc:.1f} min</b> | 
        Location: {st.session_state.location} | Road: {st.session_state.road_dist} km | Payload: {st.session_state.payload}t (LC 35-45t) | Production Target: {st.session_state.prod_target} t/day
    </div>
    """, unsafe_allow_html=True)

@st.cache_data
def load_isometric():
    for fname in ["isometric.html", "isometric_v11_clean_pit_only.html", "Isometric.html"]:
        p = Path(__file__).parent / fname
        if p.exists():
            return p.read_text(encoding="utf-8")
    return None

def render_mine(is_demo_mode):
    html = load_isometric()
    if not html:
        st.error("isometric.html not found - Upload lowercase isometric.html (clean version)")
        return
    state = {"mode": "DEMO" if is_demo_mode else "LIVE"}
    inject = f"<script>window.miningState={json.dumps(state)}; window.dispatchEvent(new Event('miningStateUpdate'));</script></body>"
    if "</body>" in html:
        html_display = html.replace("</body>", inject)
    else:
        html_display = html + inject
    components.html(html_display, height=680, scrolling=False)

def get_demo_data():
    data = {
        "Equipment": ["E1", "T1", "T2", "T3", "C1"],
        "Type": ["Excavator", "Dump Truck", "Dump Truck", "Dump Truck", "Crusher"],
        "Status": ["Loading", "Hauling", "Waiting (Crusher Queue)", "Loading", "Running"],
        "Cycle Time (min)": [8, 25, 32, 27, 0],
        "Idle Time (min)": [2, 3, 12, 5, 1],
        "Material (tonnes)": [0, 35, 30, 38, 103],
        "Truck ID (RFID)": ["EX01", "T001", "T002", "T003", "CR01"],
        "Travel Time": ["0 min", "4.8 min", "5.1 min", "4.5 min", "0 min"],
        "Waiting Time": ["0 min", "2.1 min", "12.5 min", "1.2 min", "0 min"],
        "Current (A)": [12.5, 3.2, 3.1, 3.4, 18.6]
    }
    return pd.DataFrame(data)

render_mine(is_demo)
st.write("")

if not is_demo:
    st.markdown('<div style="background: linear-gradient(90deg, #0E3A6E, #1A4A8A); padding:10px 18px; border-radius:10px; color:#FF8E8E; border:1px solid #7A1F2A; font-size:13px; text-align:center;">🔴 LIVE MODE ACTIVE: Waiting for ESP32 / Sensors - No data yet | Decision Support STANDBY | Machinery Movement Paused - Trucks Parked at Pit</div>', unsafe_allow_html=True)
    st.write("")
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown(f'<div class="kpi-card"><div style="font-size:11px; color:#8AB4F8;">Production</div><div style="font-size:22px; font-weight:800; margin-top:6px;">-- t/day</div><div style="font-size:10px; color:#6CA0E0; margin-top:4px;">Target: {st.session_state.prod_target} | Waiting sensor</div></div>', unsafe_allow_html=True)
    with c2:
        fig = go.Figure(go.Indicator(mode="gauge+number", value=0, title={'text':"Equipment Utilization", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#333"}, 'bgcolor':"#0F274E"}))
        fig.update_layout(height=160, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig, use_container_width=True)
    with c3:
        fig2 = go.Figure(go.Indicator(mode="gauge+number", value=0, title={'text':"Idle Time", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#333"}, 'bgcolor':"#0F274E"}))
        fig2.update_layout(height=160, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig2, use_container_width=True)
    with c4: st.markdown('<div class="kpi-card" style="height:160px;"><div style="font-size:11px; color:#8AB4F8;">Energy Consumption</div><div style="font-size:22px; font-weight:800; margin-top:6px;">-- kWh</div><div style="font-size:10px; color:#6CA0E0; margin-top:4px;">(per shift) ACS712 standby</div></div>', unsafe_allow_html=True)
    st.write("")
    left, right = st.columns([1.2, 1])
    with left:
        st.markdown("""
        <div class="kpi-card" style="min-height:420px;">
        <div style="font-size:12px; color:#8AB4F8; font-weight:700; letter-spacing:0.5px; margin-bottom:15px;">LIVE EQUIPMENT STATUS</div>
        <div style="text-align:center; padding:40px 20px;">
        <div style="font-size:48px;">📡</div>
        <div style="margin-top:15px; font-size:15px; color:#8AB4F8; font-weight:600;">Waiting for Actual Sensor Data...</div>
        </div>
        </div>
        """, unsafe_allow_html=True)
    with right:
        st.markdown("""
        <div style="display:flex; flex-direction:column; gap:10px;">
        <div style="background: linear-gradient(135deg, #4A1F2A 0%, #7A1F2A 100%); border:1px solid #FF4D5A; border-radius:12px; padding:14px; color:white;">
        <div style="display:flex; gap:8px; align-items:center;"><span>💡</span><b>Decision Support</b> <span style="margin-left:auto; background:#FF4D5A; padding:2px 8px; border-radius:10px; font-size:9px;">STANDBY</span></div>
        <div style="margin-top:10px; font-size:12px;">Production Loss Detection: Awaiting data</div>
        </div>
        </div>
        """, unsafe_allow_html=True)
else:
    st.markdown(f'<div style="background: linear-gradient(90deg, #0F5C3E, #14966B); padding:10px 18px; border-radius:10px; color:white; border:1px solid #2ECC71; font-size:13px; text-align:center;">🟢 DEMO SIMULATION ACTIVE - Realistic Fleet Working | Cycle Time Tc = {st.session_state.t_spot + st.session_state.t_load + st.session_state.t_haul + st.session_state.t_dump + st.session_state.t_return + st.session_state.t_wait:.1f} min | Trucks Running | {st.session_state.location}</div>', unsafe_allow_html=True)
    st.write("")
    df = get_demo_data()
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown(f'<div class="kpi-card"><div style="font-size:11px; color:#8AB4F8;">Production</div><div style="font-size:22px; font-weight:800; margin-top:6px;">8,250 t/day</div><div style="font-size:10px; color:#FF6B6B; margin-top:4px;">Target: {st.session_state.prod_target} | <b>-18% loss</b></div></div>', unsafe_allow_html=True)
    with c2:
        fig = go.Figure(go.Indicator(mode="gauge+number", value=72, title={'text':"Equipment Utilization", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#4FC3F7"}, 'bgcolor':"#0F274E"}))
        fig.update_layout(height=160, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig, use_container_width=True)
    with c3:
        fig2 = go.Figure(go.Indicator(mode="gauge+number", value=18, title={'text':"Idle Time", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#81D4FA"}, 'bgcolor':"#0F274E"}))
        fig2.update_layout(height=160, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig2, use_container_width=True)
    with c4: st.markdown('<div class="kpi-card" style="height:160px;"><div style="font-size:11px; color:#8AB4F8;">Energy Consumption</div><div style="font-size:22px; font-weight:800; margin-top:6px;">1,240 kWh</div><div style="font-size:10px; color:#6CA0E0; margin-top:4px;">(per shift) ACS712 sensor</div></div>', unsafe_allow_html=True)
    st.write("")
    left, right = st.columns([1.2, 1])
    with left:
        equipment_html = ""
        colors = {"Working":"#0E3A6E", "Hauling":"#0E3A6E", "Waiting (Crusher Queue)":"#4A1F2A", "Loading":"#0E3A6E", "Running":"#0E3A6E"}
        icons = {"E1":"🟢 Excavator", "T1":"🔵 Truck 1", "T2":"🔴 Truck 2", "T3":"⚪ Truck 3", "C1":"🟣 Crusher"}
        for _, row in df.iterrows():
            bg = colors.get(row["Status"], "#0E3A6E")
            icon_name = icons.get(row["Equipment"], row["Equipment"])
            equipment_html += f'<div class="equipment-row" style="background:{bg};"><span>{icon_name}</span><span style="color:#4FC3F7;">{row["Status"]}</span></div>'
        now = datetime.now()
        times = [now - timedelta(hours=i) for i in range(12,0,-1)]
        actual = [8200 + random.randint(-400,600) for _ in times]
        target = [10000]*len(times)
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(x=times, y=actual, mode='lines+markers', name='Actual', line=dict(color='#4FC3F7', width=2)))
        fig_trend.add_trace(go.Scatter(x=times, y=target, mode='lines', name='Target', line=dict(color='#FF6B6B', dash='dash')))
        fig_trend.update_layout(title="Production Trend", height=200, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white", size=10), xaxis=dict(gridcolor="#1E3A5F"), yaxis=dict(gridcolor="#1E3A5F"))
        st.markdown(f"""
        <div class="kpi-card" style="min-height:520px;">
        <div style="font-size:12px; color:#8AB4F8; font-weight:700; letter-spacing:0.5px; margin-bottom:12px;">LIVE EQUIPMENT STATUS</div>
        {equipment_html}
        </div>
        """, unsafe_allow_html=True)
        st.plotly_chart(fig_trend, use_container_width=True)
    with right:
        st.markdown("""
        <div style="display:flex; flex-direction:column; gap:10px;">
        <div style="background: linear-gradient(135deg, #7A1F2A 0%, #B42333 100%); border:1px solid #FF4D5A; border-radius:12px; padding:14px; color:white;">
        <div style="display:flex; gap:8px;"><span style="font-size:20px;">💡</span><div><div style="font-weight:700;">Production Loss Detected</div><div style="font-size:20px; font-weight:800;">-18%</div><div style="font-size:11px;">(1,750 t/day)</div></div></div>
        </div>
        </div>
        """, unsafe_allow_html=True)

st.write("---")
st.header("📥 Download Production Data")
df_all = get_demo_data()
df_dumper = df_all[df_all["Type"]=="Dump Truck"]
df_exc = df_all[df_all["Type"]=="Excavator"]
col1, col2, col3, col4 = st.columns(4)
with col1: st.download_button("📄 Full Fleet Data (CSV)", df_all.to_csv(index=False), "mining_fleet_full_data.csv", "text/csv")
with col2: st.download_button("🚛 Dumper Data (CSV)", df_dumper.to_csv(index=False), "dumper_data.csv", "text/csv")
with col3: st.download_button("🏗 Excavator Data (CSV)", df_exc.to_csv(index=False), "excavator_data.csv", "text/csv")
with col4:
    prod_summary = pd.DataFrame({"Metric":["Production","Target","Loss","Equipment Utilization","Idle Time","Energy"], "Value":["8250 t/day","10000 t/day","-18% (1750 t/day)","72%","18%","1240 kWh"], "Source":["IR+LoadCell","Setpoint","Calculated","RFID+IR","IR Sensors","ACS712"]})
    st.download_button("📊 Production Summary (CSV)", prod_summary.to_csv(index=False), "production_summary.csv", "text/csv")

st.caption("v12.2 + HTML Inputs Inserted | Original Code Same | Only Inputs Added from HTML | No Other Change | Isometric Clean No KPI Cards No Buttons")
