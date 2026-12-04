
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import streamlit.components.v1 as components
from pathlib import Path
import json
from datetime import datetime, timedelta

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
    .mine-card { background: #0B1F3A; border:1px solid #1E4A8A; border-radius:10px; padding:12px; color:white; }
    .loss-box { background: #7A1F2A; border:1px solid #FF4D5A; border-radius:10px; padding:12px; color:white; }
    .action-box { background: #0F5C3E; border:1px solid #2ECC71; border-radius:10px; padding:12px; color:white; }
    .sensor-table { background: #F5F5F0; color: #1A1A1A; border-radius:10px; padding:12px; }
    .kpi-dark {
        background: linear-gradient(145deg, #1A2744 0%, #1E2F4F 100%);
        border: 1px solid #2A3A5A; border-radius: 16px; padding: 16px 18px;
        height: 140px;
    }
    .kpi-title { font-size: 11px; font-weight: 700; color: #8B9BB8; display: flex; justify-content: space-between; }
    .kpi-value { font-size: 22px; font-weight: 800; color: #FFF; margin-top: 8px; }
    .kpi-sub { font-size: 11px; color: #A0AEC0; margin-top: 4px; line-height: 1.4; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background: linear-gradient(90deg, #081E3A 0%, #0A2F5C 30%, #123C73 70%, #1A4A8A 100%); padding: 18px 24px; border-radius: 12px; color: white; border: 2px solid #1E4A8A; border-left: 6px solid #FF6B35; margin-bottom:12px;">
    <div style="font-size:24px; font-weight:900;">⛏ Mining Fleet Optimization Dashboard</div>
    <div style="font-size:11px; color:#A8C6F0;">IoT-Integrated | Laptop Dashboard (Real-time Monitoring) | ESP32 + RFID + IR + Load Cell + ACS712</div>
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
    with c5: t_spot = st.number_input("t_spot", 0.1, 5.0, 0.6, step=0.1)
    with c6: t_load = st.number_input("t_load", 0.5, 10.0, 2.5, step=0.1)
    with c7: t_haul = st.number_input("t_haul", 1.0, 20.0, 3.6, step=0.1)
    with c8: t_dump = st.number_input("t_dump", 0.5, 5.0, 1.0, step=0.1)
    with c9: t_return = st.number_input("t_return", 1.0, 20.0, 3.2, step=0.1)
    with c10: t_wait = st.number_input("t_wait", 0.1, 10.0, 0.6, step=0.1)

Tc = t_spot + t_load + t_haul + t_dump + t_return + t_wait
dumps_per_day = int(1440 / Tc * 3) if Tc>0 else 0
prod_day = dumps_per_day * payload_input

def render_mine(is_demo_mode):
    html = load_isometric()
    if not html:
        st.error("isometric.html not found")
        return
    state = {"mode": "DEMO" if is_demo_mode else "LIVE"}
    inject = f"<script>window.miningState={json.dumps(state)}; window.dispatchEvent(new Event('miningStateUpdate'));</script></body>"
    html = html.replace("</body>", inject) if "</body>" in html else html + inject
    components.html(html, height=680, scrolling=False)

render_mine(is_demo)
st.write("")

# 8 DARK KPIs
def kpi_card(title, value, sub, dot_color):
    return f'<div class="kpi-dark"><div class="kpi-title"><span>{title}</span><span style="width:10px; height:10px; background:{dot_color}; border-radius:50%; display:inline-block;"></span></div><div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div>'

st.markdown("### 📊 Fleet Intelligence - Dark Mode 8 KPIs")
c1,c2,c3,c4 = st.columns(4)
with c1: st.markdown(kpi_card("PRODUCTION", f"{prod_day:,} t/day", f"Target {st.session_state.prod_target:,} • 100% • {payload_input}t • LC 40t", "#2ECC71"), unsafe_allow_html=True)
with c2: st.markdown(kpi_card("FLEET UTILIZATION", "100%" if is_demo else "0%", "3/3 Active • E1 LOADING • C1 RUNNING" if is_demo else "Awaiting", "#3B82F6"), unsafe_allow_html=True)
with c3: st.markdown(kpi_card("IDLE TIME", f"{t_wait+t_spot:.1f} min", f"t_wait {t_wait}m + t_spot {t_spot}m • IR#1-6", "#F59E0B"), unsafe_allow_html=True)
with c4: st.markdown(kpi_card("ENERGY", "7589 kWh" if is_demo else "--", "12240t x0.62 • ACS712 • ESP32", "#000"), unsafe_allow_html=True)
c5,c6,c7,c8 = st.columns(4)
with c5: st.markdown(kpi_card("AVG CYCLE TIME", f"{Tc:.1f} min", f"Real slow • {st.session_state.location}", "#8B5CF6"), unsafe_allow_html=True)
with c6: st.markdown(kpi_card("CRUSHER QUEUE", "0.6 min/truck", "5.7m / 8 waited • 0 in queue • IR#5", "#6B7280"), unsafe_allow_html=True)
with c7: st.markdown(kpi_card("TOTAL DUMPS", f"{dumps_per_day}", "306/day • 102/truck • Conveyor", "#10B981"), unsafe_allow_html=True)
with c8: st.markdown(kpi_card("AVG PAYLOAD", f"{payload_input:.1f} t", f"Input {payload_input}t • LC 35-45t • 3 trucks", "#F97316"), unsafe_allow_html=True)

st.write("---")
st.markdown("### 🖥️ Laptop Dashboard (Real-time Monitoring) - As per Screenshot")

# ROW 1 - Mine Operations Dashboard like screenshot
col_left, col_right = st.columns([2.2,1])

with col_left:
    st.markdown('<div style="background:#081E3A; border:2px solid #1E4A8A; border-radius:12px; padding:14px; color:white;"><div style="font-size:14px; font-weight:800; margin-bottom:10px;">Mine Operations Dashboard</div></div>', unsafe_allow_html=True)
    st.write("")
    k1,k2,k3,k4,k5 = st.columns(5)
    with k1:
        st.markdown(f'<div class="mine-card"><div style="font-size:10px; color:#8AB4F8;">Production</div><div style="font-size:18px; font-weight:800; margin-top:6px;">{prod_day:,} t/day</div><div style="font-size:9px; color:#6CA0E0; margin-top:4px;">(Target {st.session_state.prod_target:,})</div></div>', unsafe_allow_html=True)
    with k2:
        fig = go.Figure(go.Indicator(mode="gauge+number", value=72 if is_demo else 0, number={'font':{'size':20, 'color':'white'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#4FC3F7"}, 'bgcolor':"#0F274E", 'borderwidth':0}))
        fig.update_layout(height=110, margin=dict(l=10,r=10,t=25,b=5), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig, use_container_width=True, key="g1")
        st.markdown('<div style="text-align:center; font-size:10px; color:#8AB4F8; margin-top:-15px;">Equipment Utilization</div>', unsafe_allow_html=True)
    with k3:
        fig2 = go.Figure(go.Indicator(mode="gauge+number", value=18 if is_demo else 0, number={'font':{'size':20, 'color':'white'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#81D4FA"}, 'bgcolor':"#0F274E", 'borderwidth':0}))
        fig2.update_layout(height=110, margin=dict(l=10,r=10,t=25,b=5), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig2, use_container_width=True, key="g2")
        st.markdown('<div style="text-align:center; font-size:10px; color:#8AB4F8; margin-top:-15px;">Idle Time</div>', unsafe_allow_html=True)
    with k4:
        st.markdown(f'<div class="mine-card" style="height:110px;"><div style="font-size:10px; color:#8AB4F8;">Energy Consumption</div><div style="font-size:18px; font-weight:800; margin-top:6px;">1,240 kWh</div><div style="font-size:9px; color:#6CA0E0; margin-top:4px;">(per shift)</div></div>', unsafe_allow_html=True)
    with k5:
        loss_pct = int((1 - prod_day/st.session_state.prod_target)*100) if prod_day < st.session_state.prod_target else -18
        st.markdown(f'<div class="loss-box" style="height:110px;"><div style="font-size:10px;">Production Loss Detected</div><div style="font-size:16px; font-weight:800; margin-top:6px;">{loss_pct}% (-1,750 t/day)</div><div style="font-size:8px; margin-top:6px;">Root Cause: Truck queue at crusher<br>High material delay due to<br>low crusher availability</div></div>', unsafe_allow_html=True)
    
    st.write("")
    e1,e2,e3 = st.columns([1,1.5,1])
    with e1:
        st.markdown("""
        <div class="mine-card">
            <div style="font-size:11px; font-weight:700; margin-bottom:8px;">Live Equipment Status</div>
            <div style="font-size:11px; line-height:1.8;">
                🟩 Excavator &nbsp;&nbsp; Working<br>
                🟦 Truck 1 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Hauling<br>
                🟨 Truck 2 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Waiting (Crusher Queue)<br>
                🟩 Truck 3 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Loading<br>
                🟦 Crusher &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Idle<br>
                ⬜ Conveyor &nbsp;&nbsp;&nbsp; Running
            </div>
        </div>
        """, unsafe_allow_html=True)
    with e2:
        dates = [(datetime.now() - timedelta(hours=i*4)).strftime("%H:%M") for i in range(5,-1,-1)]
        actual = [5.2, 6.8, 7.5, 8.0, 8.1, prod_day/1000]
        target = [6,6,6,6,6,6]
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(x=dates, y=actual, mode='lines+markers', name='Actual', line=dict(color='#4FC3F7')))
        fig_trend.add_trace(go.Scatter(x=dates, y=target, mode='lines', name='Target', line=dict(color='#FF6B35', dash='dash')))
        fig_trend.update_layout(height=180, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white", size=9), margin=dict(l=10,r=10,t=20,b=20), showlegend=True, legend=dict(orientation="h", y=1.1, font=dict(size=8)), xaxis=dict(gridcolor="#1E4A8A"), yaxis=dict(gridcolor="#1E4A8A"))
        st.markdown('<div class="mine-card"><div style="font-size:11px; font-weight:700;">Production Trend</div></div>', unsafe_allow_html=True)
        st.plotly_chart(fig_trend, use_container_width=True, key="trend_main")
    with e3:
        st.markdown(f"""
        <div class="action-box">
            <div style="font-size:11px; font-weight:700;">Recommended Action</div>
            <div style="font-size:10px; margin-top:8px; line-height:1.5;">
                • Redirect Truck 2 to Stockpile 6<br>
                • Adjust dispatch sequencing<br>
                • Increase crusher availability<br><br>
                <b>Cycle:</b> {Tc:.1f} min = t_spot {t_spot} + t_load {t_load} + t_haul {t_haul} + t_dump {t_dump} + t_return {t_return} + t_wait {t_wait}<br>
                <b>Location:</b> {st.session_state.location}<br>
                <b>Dumps:</b> {dumps_per_day}/day
            </div>
        </div>
        """, unsafe_allow_html=True)

with col_right:
    st.markdown("""
    <div class="sensor-table">
        <div style="font-size:13px; font-weight:800; margin-bottom:8px;">Real-time Data Example (Sensor Readings)</div>
        <table style="width:100%; font-size:11px; border-collapse:collapse;">
            <tr style="border-bottom:1px solid #CCC;"><th style="text-align:left; padding:4px;">Sensor / Source</th><th>Value</th><th>Unit</th></tr>
            <tr><td style="padding:4px;">Truck 1 (RFID ID)</td><td>T001</td><td>-</td></tr>
            <tr style="background:#EEE;"><td style="padding:4px;">Truck 1 Load (Load cell)</td><td>12.5</td><td>ton</td></tr>
            <tr><td style="padding:4px;">Truck 1 Current (ACS712)</td><td>3.2</td><td>A</td></tr>
            <tr style="background:#EEE;"><td style="padding:4px;">Truck 1 Travel Time</td><td>4.8</td><td>min</td></tr>
            <tr><td style="padding:4px;">Truck 1 Waiting Time</td><td>2.1</td><td>min</td></tr>
            <tr style="background:#EEE;"><td style="padding:4px;">Crusher Motor Current</td><td>18.6</td><td>A</td></tr>
            <tr><td style="padding:4px;">Conveyor Speed</td><td>1.2</td><td>m/s</td></tr>
            <tr style="background:#EEE;"><td style="padding:4px;">Power Supply</td><td>12.0</td><td>V</td></tr>
        </table>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    st.markdown("""
    <div class="sensor-table">
        <div style="font-size:13px; font-weight:800; margin-bottom:8px;">Prototype Working (Example Scenario)</div>
        <div style="display:flex; align-items:center; gap:6px; font-size:10px; flex-wrap:wrap;">
            <div style="background:#D6EAF8; padding:6px 8px; border-radius:8px; border:1px solid #AED6F1;">Truck reaches loading point (IR + RFID)</div> → 
            <div style="background:#D5F5E3; padding:6px 8px; border-radius:8px;">Load material (Load cell)</div> → 
            <div style="background:#FCF3CF; padding:6px 8px; border-radius:8px;">Travels on haul road (IR sensors)</div> → 
            <div style="background:#FADBD8; padding:6px 8px; border-radius:8px;">Waits at crusher (IR sensor)</div> → 
            <div style="background:#E8DAEF; padding:6px 8px; border-radius:8px;">Data sent to ESP32 (via Wi-Fi)</div> → 
            <div style="background:#D6EAF8; padding:6px 8px; border-radius:8px;">💻 Laptop dashboard shows live status</div> → 
            <div style="background:#F9E79F; padding:6px 8px; border-radius:8px;">AI detects root cause (e.g., truck queue)</div> → 
            <div style="background:#A9DFBF; padding:6px 8px; border-radius:8px;">System recommends (e.g., redirect truck)</div>
        </div>
        <div style="background:#1ABC9C; color:white; padding:8px; border-radius:8px; margin-top:10px; text-align:center; font-size:11px; font-weight:700;">
            Result: Reduced idle time &nbsp;|&nbsp; Better equipment utilization &nbsp;|&nbsp; Higher production
        </div>
    </div>
    """, unsafe_allow_html=True)

st.write("---")

# DOWNLOADS - RESTORED
st.subheader("📥 Download Production Data")
df_all = pd.DataFrame({
    "Equipment": ["E1", "T1", "T2", "T3", "C1"],
    "Type": ["Excavator", "Dump Truck", "Dump Truck", "Dump Truck", "Crusher"],
    "Status": ["Working", "Hauling", "Waiting (Crusher Queue)", "Loading", "Idle"],
    "Cycle Time (min)": [8, 25, 32, 27, 0],
    "Truck ID (RFID)": ["EX01", "T001", "T002", "T003", "CR01"],
    "Load (ton)": [0, 35, 30, 38, 0],
    "Current (A)": [12.5, 3.2, 3.1, 3.4, 18.6],
    "Travel Time": ["0", "4.8", "5.1", "4.5", "0"],
    "Waiting Time": ["0", "2.1", "12.5", "1.2", "0"],
})
df_dumper = df_all[df_all["Type"]=="Dump Truck"]
df_exc = df_all[df_all["Type"]=="Excavator"]

c1,c2,c3,c4 = st.columns(4)
with c1: st.download_button("📄 Full Fleet Data (CSV)", df_all.to_csv(index=False), "mining_fleet_full_data.csv", "text/csv")
with c2: st.download_button("🚛 Dumper Data (CSV)", df_dumper.to_csv(index=False), "dumper_data.csv", "text/csv")
with c3: st.download_button("🏗 Excavator Data (CSV)", df_exc.to_csv(index=False), "excavator_data.csv", "text/csv")
with c4:
    summary = pd.DataFrame({"Metric":["Production","Target","Loss","Utilization","Idle Time","Energy","Cycle Time","Location","Road Dist","Total Dumps","Avg Payload","Truck 1 Load","Truck 1 Current","Travel Time","Waiting Time","Crusher Current"], "Value":[prod_day, st.session_state.prod_target, "-18%", "72%", "18%", "1240 kWh", f"{Tc:.1f} min", st.session_state.location, f"{st.session_state.road_dist} km", dumps_per_day, f"{payload_input}t", "12.5 ton", "3.2 A", "4.8 min", "2.1 min", "18.6 A"]})
    st.download_button("📊 Production Summary (CSV)", summary.to_csv(index=False), "production_summary.csv", "text/csv")

st.caption("v12 - Exact Laptop Dashboard as per Screenshot | Top: 8 Dark KPIs | Middle: Mine Operations Dashboard with Gauges + Trend + Loss + Action | Right: Sensor Table + Prototype Flow | Harsha 2026")
