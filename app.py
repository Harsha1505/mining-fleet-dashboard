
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

# TITLE ON TOP - Broad header
st.markdown("""
<div style="background: linear-gradient(90deg, #081E3A 0%, #0A2F5C 30%, #123C73 70%, #1A4A8A 100%); padding: 22px 32px; border-radius: 14px; color: white; border: 2px solid #1E4A8A; border-left: 6px solid #FF6B35; box-shadow: 0 6px 25px rgba(0,0,0,0.5); margin-bottom: 18px;">
    <div style="display:flex; align-items:center; gap:14px;">
        <span style="font-size:34px;">⛏</span>
        <div>
            <div style="font-size:28px; font-weight:900; letter-spacing:0.5px;">Mining Fleet Optimization Dashboard</div>
            <div style="font-size:13px; margin-top:4px; color:#A8C6F0; letter-spacing:0.3px;">IoT-Integrated Mining Fleet - Live Ready Architecture | Realistic Operations | Sunset Mine Model</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

mode = st.radio("Select Operation Mode:", ["Live Sensor Mode (Default)", "Demo Simulation Mode"], index=0, horizontal=True)
is_demo = "Demo" in mode

if is_demo:
    esp32_badge = "🟢 Real-time | ESP32 Connected (Demo)"
    badge_color = "#0F5C3E"
    border_color = "#2ECC71"
else:
    esp32_badge = "🔴 Not Connected - Waiting for ESP32"
    badge_color = "#7A1F2A"
    border_color = "#FF4D5A"

st.markdown(f"""
<div style="display:flex; justify-content:flex-end; margin-bottom:12px;">
    <div style="font-size:12px; background:{badge_color}; padding:6px 14px; border-radius:20px; border:1px solid {border_color}; color:white;">{esp32_badge}</div>
</div>
""", unsafe_allow_html=True)

# ========== ONLY CHANGE IS HERE - REPLACED PNG SUNSET WITH ISOMETRIC ==========
def render_mine(is_demo_mode):
    # Load new isometric.html - works with both lowercase and uppercase
    for fname in ["isometric.html", "Isometric.html"]:
        html_path = Path(__file__).parent / fname
        if html_path.exists():
            html_content = html_path.read_text(encoding="utf-8")
            state = {"mode": "DEMO" if is_demo_mode else "LIVE", "sensors": {"esp32": "Connected" if is_demo_mode else "Disconnected", "valid": is_demo_mode}}
            html_content = html_content.replace("</body>", f"<script>window.miningState={json.dumps(state)}; window.dispatchEvent(new Event('miningStateUpdate'));</script></body>")
            components.html(html_content, height=820, scrolling=False)
            return
    st.warning("isometric.html not found - please ensure isometric.html is uploaded (lowercase)")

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

# RENDER MINE - Pass is_demo flag
render_mine(is_demo)
st.write("")

# ----- LIVE MODE -----
if not is_demo:
    st.markdown('<div style="background: linear-gradient(90deg, #0E3A6E, #1A4A8A); padding:10px 18px; border-radius:10px; color:#FF8E8E; border:1px solid #7A1F2A; font-size:13px; text-align:center;">🔴 LIVE MODE ACTIVE: Waiting for ESP32 / Sensors - No data yet | Decision Support STANDBY | Machinery Movement Paused</div>', unsafe_allow_html=True)
    st.write("")
    
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown('<div class="kpi-card"><div style="font-size:11px; color:#8AB4F8;">Production</div><div style="font-size:22px; font-weight:800; margin-top:6px;">-- t/day</div><div style="font-size:10px; color:#6CA0E0; margin-top:4px;">Target: 10,000 | Waiting sensor</div></div>', unsafe_allow_html=True)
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
                <div style="margin-top:10px; font-size:11px; color:#5A8AC0; line-height:1.6;">
                    IR sensors: loading point, haul road, crusher<br>
                    RFID: truck ID | Load Cell: payload<br>
                    Current sensor: energy monitoring<br><br>
                    System will auto-activate when ESP32 connects via Wi-Fi
                </div>
                <div style="margin-top:20px; background:#1A2F4F; padding:10px; border-radius:8px; font-size:10px; color:#6CA0E0;">
                    🔴 ESP32 Status: Not Connected<br>
                    📍 Awaiting IR/RFID data...<br>
                    🚛 Dumpers parked until ESP32 connects
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with right:
        st.markdown("""
        <div style="display:flex; flex-direction:column; gap:10px;">
            <div style="background: linear-gradient(135deg, #4A1F2A 0%, #7A1F2A 100%); border:1px solid #FF4D5A; border-radius:12px; padding:14px; color:white;">
                <div style="display:flex; gap:8px; align-items:center;"><span>💡</span><b>Decision Support</b> <span style="margin-left:auto; background:#FF4D5A; padding:2px 8px; border-radius:10px; font-size:9px;">STANDBY</span></div>
                <div style="margin-top:10px; font-size:12px;">Production Loss Detection: Awaiting data</div>
                <div style="font-size:10px; opacity:0.7; margin-top:4px;">--% (-- t/day) - ESP32 not connected</div>
            </div>
            <div style="background: linear-gradient(135deg, #4A2F1F 0%, #7A2F1F 100%); border:1px solid #FF8E53; border-radius:12px; padding:14px; color:white;">
                <div style="font-size:12px; font-weight:700;">⚠ Root Cause Analysis</div>
                <div style="font-size:11px; margin-top:8px; line-height:1.4;">• Inactive - Awaiting valid sensor data from ESP32. Will activate automatically when IR/RFID data arrives.</div>
            </div>
            <div style="background: linear-gradient(135deg, #1A4A3A 0%, #0F5C3E 100%); border:1px solid #2ECC71; border-radius:12px; padding:14px; color:white;">
                <div style="font-size:12px; font-weight:700;">💡 Recommended Action</div>
                <div style="font-size:11px; margin-top:8px; line-height:1.4;">• System in STANDBY - No recommendation until live data.<br>• Connect ESP32 via Wi-Fi to start monitoring.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

else:
    st.markdown('<div style="background: linear-gradient(90deg, #0F5C3E, #14966B); padding:10px 18px; border-radius:10px; color:white; border:1px solid #2ECC71; font-size:13px; text-align:center;">🟢 DEMO SIMULATION ACTIVE - Realistic Fleet Working | Production-Loss Analysis Active | Trucks Running</div>', unsafe_allow_html=True)
    st.write("")
    df = get_demo_data()
    
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown('<div class="kpi-card"><div style="font-size:11px; color:#8AB4F8;">Production</div><div style="font-size:22px; font-weight:800; margin-top:6px;">8,250 t/day</div><div style="font-size:10px; color:#FF6B6B; margin-top:4px;">Target: 10,000 | <b>-18% loss</b></div></div>', unsafe_allow_html=True)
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
            <div style="margin-top:20px; font-size:10px; color:#5A8AC0; background:#0A1E3A; padding:8px; border-radius:6px;">
                📊 Cycle Times: E1=8min, T1=25min, T2=32min (waiting), T3=27min<br>
                ⚡ Currents: Truck avg 3.2A | Crusher 18.6A | Conveyor 1.2 m/s
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.plotly_chart(fig_trend, use_container_width=True)

    with right:
        st.markdown("""
        <div style="display:flex; flex-direction:column; gap:10px;">
            <div style="background: linear-gradient(135deg, #7A1F2A 0%, #B42333 100%); border:1px solid #FF4D5A; border-radius:12px; padding:14px; color:white;">
                <div style="display:flex; gap:8px;"><span style="font-size:20px;">💡</span><div><div style="font-weight:700;">Production Loss Detected</div><div style="font-size:20px; font-weight:800;">-18%</div><div style="font-size:11px;">(1,750 t/day)</div></div></div>
            </div>
            <div style="background: linear-gradient(135deg, #7A2F1F 0%, #A63C28 100%); border:1px solid #FF6B4A; border-radius:12px; padding:14px; color:white;">
                <div style="font-size:12px; font-weight:700;">⚠ Root Cause Analysis</div>
                <div style="font-size:11px; margin-top:8px; line-height:1.5;">
                    • <b>Problem Detected:</b> Truck queue at crusher<br>
                    • Truck 2 waiting (High waiting time & low crusher utilization)<br>
                    • Analysis: Crusher-side congestion may cause additional truck waiting time.
                </div>
            </div>
            <div style="background: linear-gradient(135deg, #0F5C3E 0%, #14966B 100%); border:1px solid #2ECC71; border-radius:12px; padding:14px; color:white;">
                <div style="font-size:12px; font-weight:700;">💡 Recommended Action</div>
                <div style="font-size:11px; margin-top:8px; line-height:1.5;">
                    • Redirect Truck 2 to Stockpile B<br>
                    • Adjust dispatch sequence<br>
                    • Increase crusher availability<br><br>
                    <b>Expected Result:</b> Minimize waiting, smooth fleet flow, +12% production recovery.
                </div>
            </div>
            <div class="kpi-card">
                <div style="font-size:11px; color:#8AB4F8; font-weight:700;">REAL-TIME DATA EXAMPLE (SENSOR READINGS)</div>
                <div style="font-size:10px; margin-top:10px; line-height:1.6; color:#A8C6F0;">
                    Truck 1 ID (RFID): T001 - 12.5 ton - 3.2A<br>
                    Truck 1 Travel: 4.8 min | Waiting: 2.1 min<br>
                    Crusher Motor Current: 18.6A | Conveyor: 1.2 m/s
                </div>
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

st.caption("v10 Fixed THIS Version | Live Mode Trucks NOT Running - Parked Waiting for ESP32 | Demo Mode Trucks Running | Sunset Mine Colourful | Isometric Upgrade Preserving Original Dashboard")
