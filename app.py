
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit.components.v1 as components
import base64, os, random
from datetime import datetime, timedelta

st.set_page_config(page_title="AI-Based Production-Loss Root-Cause & Decision Support", page_icon="⛏", layout="wide")

# COLOURFUL DARK THEME CSS - Like prototype laptop dashboard
st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0A1929 0%, #0F2F4F 100%); }
    .main-header {
        background: linear-gradient(90deg, #0A2F5C 0%, #123C73 100%);
        padding: 18px 25px; border-radius: 12px; color: white;
        border: 1px solid #1E4A8A; box-shadow: 0 4px 20px rgba(0,0,0,0.4);
        margin-bottom: 18px;
    }
    .kpi-card {
        background: linear-gradient(145deg, #0F274E 0%, #12325E 100%);
        border: 1px solid #1E4A8A; border-radius: 14px; padding: 18px;
        color: white; text-align: left; height: 140px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.1);
    }
    .kpi-title { font-size: 12px; color: #8AB4F8; text-transform: uppercase; letter-spacing: 0.8px; }
    .kpi-value { font-size: 26px; font-weight: 800; margin: 8px 0 4px 0; color: #FFFFFF; }
    .kpi-sub { font-size: 11px; color: #6CA0E0; }
    .equipment-row { display:flex; justify-content:space-between; padding:7px 10px; border-radius:8px; margin:4px 0; font-size:13px; }
    .alert-card-red {
        background: linear-gradient(135deg, #7A1F2A 0%, #B42333 100%);
        border: 1px solid #FF4D5A; border-radius: 12px; padding: 14px; color: white;
    }
    .alert-card-orange {
        background: linear-gradient(135deg, #7A2F1F 0%, #A63C28 100%);
        border: 1px solid #FF6B4A; border-radius: 12px; padding: 14px; color: white; margin-top:10px;
    }
    .alert-card-green {
        background: linear-gradient(135deg, #0F5C3E 0%, #14966B 100%);
        border: 1px solid #2ECC71; border-radius: 12px; padding: 14px; color: white; margin-top:10px;
    }
    div[data-testid="stMetric"] { 
        background: linear-gradient(145deg, #0F274E 0%, #12325E 100%);
        border: 1px solid #1E4A8A; border-radius: 12px; padding: 12px;
    }
</style>
""", unsafe_allow_html=True)

# HEADER like prototype
st.markdown("""
<div class="main-header">
    <div style="display:flex; justify-content:space-between; align-items:center;">
        <div>
            <div style="font-size:22px; font-weight:800; letter-spacing:0.5px;">AI-Based Production-Loss Root-Cause & Decision Support</div>
            <div style="font-size:13px; margin-top:4px; color:#A8C6F0;">Real-time Monitoring &nbsp;|&nbsp; Root Cause Analysis &nbsp;|&nbsp; Smart Recommendations</div>
        </div>
        <div style="text-align:right;">
            <div style="font-size:12px; background:#0E3A6E; padding:5px 12px; border-radius:20px; border:1px solid #2A6CB6;">🟢 Real-time &nbsp;|&nbsp; ESP32 Connected</div>
            <div style="font-size:11px; margin-top:6px; color:#8AB4F8;">Prototype - Sensor Setup & Working</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

mode = st.radio("Select Operation Mode:", ["Live Sensor Mode (Default)", "Demo Simulation Mode"], index=0, horizontal=True)
is_demo = "Demo" in mode

def get_image_base64(file_name):
    try:
        if not os.path.exists(file_name):
            return None
        with open(file_name, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except: return None

def render_mine():
    dumper_b64 = get_image_base64("dumper_small.png") or get_image_base64("dumper_real.png")
    exc_b64 = get_image_base64("excavator_small.png") or get_image_base64("excavator_real.png")
    crusher_b64 = get_image_base64("crusher_small.png") or get_image_base64("crusher_real.png")
    if not dumper_b64 or not exc_b64:
        st.warning("Upload dumper_small.png, excavator_small.png, crusher_small.png")
        return
    crusher_tag = f'<img src="data:image/png;base64,{crusher_b64}" style="position:absolute;bottom:68px;right:0.5%;width:235px;z-index:10;filter:drop-shadow(0 0 12px rgba(0,0,0,0.7)) drop-shadow(0 0 20px rgba(255,120,40,0.3)) brightness(1.05)(0 0 12px rgba(0,0,0,0.7));" />' if crusher_b64 else ""
    html = f"""
    <div style="
        background: 
            radial-gradient(ellipse at 18% 18%, rgba(255,240,100,0.95) 0%, rgba(255,200,50,0.6) 12%, rgba(255,120,40,0.4) 25%, transparent 48%),
            radial-gradient(ellipse at 78% 12%, rgba(255,180,120,0.7) 0%, rgba(255,100,150,0.35) 30%, transparent 55%),
            radial-gradient(ellipse at 45% 5%, rgba(255,140,80,0.5) 0%, transparent 40%),
            linear-gradient(to bottom, 
                #FF7A3D 0%, 
                #FF8E53 12%, 
                #FF6B9D 28%, 
                #C94C8C 42%,
                #8E4585 58%, 
                #5D3A7A 75%,
                #FF9A5C 88%,
                #E8B86C 100%);
        border-radius:20px; border:3px solid #1E3A5F; height:380px; position:relative; overflow:hidden;
        box-shadow:0 10px 35px rgba(0,0,0,0.6), inset 0 1px 0 rgba(255,255,255,0.3);
    ">
        <!-- SUN with intense glow -->
        <div style="position:absolute;top:18px;left:16%;width:75px;height:75px;background:radial-gradient(circle, #FFFFCC 0%, #FFEE88 20%, #FFD700 40%, #FF8C00 75%, #FF6B35 100%);border-radius:50%;box-shadow:0 0 20px #FFD700, 0 0 45px #FF8E53, 0 0 80px #FF6B35;z-index:1;"></div>
        <div style="position:absolute;top:28px;left:17%;width:90px;height:90px;background:radial-gradient(circle, rgba(255,240,100,0.3) 0%, transparent 70%);border-radius:50%;z-index:1;"></div>
        
        <!-- Colourful sunset clouds -->
        <div style="position:absolute;top:32px;left:32%;width:140px;height:28px;background:linear-gradient(90deg, rgba(255,180,120,0.8), rgba(255,80,80,0.6), rgba(200,80,255,0.3));border-radius:25px;filter:blur(0.5px);"></div>
        <div style="position:absolute;top:55px;left:58%;width:110px;height:20px;background:linear-gradient(90deg, rgba(255,220,150,0.7), rgba(255,100,120,0.5));border-radius:18px;filter:blur(0.5px);"></div>
        <div style="position:absolute;top:22px;left:72%;width:80px;height:16px;background:linear-gradient(90deg, rgba(255,200,100,0.6), rgba(255,80,80,0.4));border-radius:12px;"></div>
        
        <!-- Distant mine hills with sunset colours -->
        <div style="position:absolute;bottom:125px;left:0;width:100%;height:95px;background: linear-gradient(to top, #3E2723 0%, #5D4037 40%, transparent 100%);clip-path: polygon(0 85%, 8% 35%, 18% 65%, 28% 20%, 42% 55%, 55% 15%, 68% 45%, 82% 25%, 92% 50%, 100% 35%, 100% 100%, 0 100%); opacity:0.75; z-index:2;"></div>
        <div style="position:absolute;bottom:125px;left:0;width:100%;height:75px;background: linear-gradient(to top, #2C1810 0%, transparent 100%);clip-path: polygon(0 90%, 15% 40%, 32% 70%, 50% 30%, 72% 60%, 85% 35%, 100% 55%, 100% 100%, 0 100%); opacity:0.5; z-index:2;"></div>

        <!-- Green vegetation spots - like prototype miniature -->
        <div style="position:absolute;bottom:135px;left:22%;width:28px;height:18px;background:radial-gradient(ellipse, #4A7C3F 0%, #2E5930 70%);border-radius:50%;opacity:0.8;z-index:3;"></div>
        <div style="position:absolute;bottom:132px;left:62%;width:32px;height:20px;background:radial-gradient(ellipse, #5A8A4A 0%, #3A6B35 70%);border-radius:50%;opacity:0.7;z-index:3;"></div>
        <div style="position:absolute;bottom:138px;left:78%;width:24px;height:16px;background:radial-gradient(ellipse, #4A7C3F 0%, #2E5930 70%);border-radius:50%;opacity:0.75;z-index:3;"></div>

        <!-- LABELS with sunset style -->
        <div style="position:absolute;top:12px;left:12px;background:linear-gradient(135deg, #FFF9E6, #FFDDAA);padding:6px 14px;border-radius:20px;font-size:10px;font-weight:900;border:2px solid #FF6B35;letter-spacing:0.5px;box-shadow:0 3px 12px rgba(0,0,0,0.4), 0 0 15px rgba(255,107,53,0.4);z-index:20;">PIT - EXCAVATOR LOADING</div>
        <div style="position:absolute;top:12px;left:50%;transform:translateX(-50%);background:linear-gradient(135deg, #FFF9E6, #FFDDAA);padding:6px 14px;border-radius:20px;font-size:10px;font-weight:900;border:2px solid #FF6B35;letter-spacing:0.5px;box-shadow:0 3px 12px rgba(0,0,0,0.4), 0 0 15px rgba(255,107,53,0.4);z-index:20;">HAUL ROAD - FORWARD ➔</div>
        <div style="position:absolute;top:12px;right:12px;background:linear-gradient(135deg, #FFF9E6, #FFDDAA);padding:6px 14px;border-radius:20px;font-size:10px;font-weight:900;border:2px solid #FF6B35;letter-spacing:0.5px;box-shadow:0 3px 12px rgba(0,0,0,0.4), 0 0 15px rgba(255,107,53,0.4);z-index:20;">CRUSHER - DUMPING</div>
        
        <!-- Upper terrain - warm sunset lit brown -->
        <div style="position:absolute;bottom:98px;left:0;width:100%;height:55px;background: linear-gradient(to bottom, #E8A87C 0%, #D4A76A 40%, #B8834A 100%);box-shadow: inset 0 2px 0 rgba(255,220,150,0.5);"></div>
        <div style="position:absolute;bottom:148px;left:0;width:100%;height:15px;background: linear-gradient(90deg, transparent, rgba(255,180,100,0.6), transparent);"></div>
        
        <!-- HAUL ROAD with sunset reflections -->
        <div style="position:absolute;bottom:28px;left:0;width:100%;height:74px;background: linear-gradient(to bottom, #3A3A3A 0%, #2A2A2A 50%, #1E1E1E 100%);border-top:6px solid #111;border-bottom:6px solid #111;box-shadow: inset 0 3px 12px rgba(255,107,53,0.25), 0 2px 8px rgba(0,0,0,0.5);"></div>
        <div style="position:absolute;bottom:57px;left:0;width:100%;height:4px;background:repeating-linear-gradient(90deg, #FFD700 0 44px, transparent 44px 88px);box-shadow:0 0 10px #FFD700, 0 0 20px rgba(255,215,0,0.5);z-index:5;"></div>
        <div style="position:absolute;bottom:32px;left:0;width:100%;height:20px;background: linear-gradient(to top, rgba(255,140,50,0.15), transparent);z-index:4;"></div>
        
        <!-- Lower ground with sunset shadow -->
        <div style="position:absolute;bottom:0;left:0;width:100%;height:28px;background: linear-gradient(to bottom, #8B5A2B, #5D4037, #3E2723);"></div>
        
        <!-- Warm dust/haze layer - sunset lighting effect -->
        <div style="position:absolute;bottom:80px;left:0;width:100%;height:35px;background: linear-gradient(to top, rgba(255,160,60,0.35), rgba(255,120,40,0.15), transparent); z-index:4; filter: blur(0.5px);"></div>
        <div style="position:absolute;bottom:90px;left:15%;width:25%;height:20px;background: radial-gradient(ellipse, rgba(255,200,100,0.25), transparent 70%); z-index:4;"></div>

        <!-- REAL MACHINES with sunset warm filter -->
        <img src="data:image/png;base64,{exc_b64}" style="position:absolute;bottom:92px;left:0.8%;width:255px;z-index:10;filter: drop-shadow(0 6px 18px rgba(0,0,0,0.6)) brightness(1.08) contrast(1.08) saturate(1.15) sepia(0.1);" />
        {crusher_tag}
        
        <div style="position:absolute;bottom:94px;width:195px;z-index:9;animation: driveTruck 7s linear infinite;filter: drop-shadow(0 5px 15px rgba(0,0,0,0.6)) brightness(1.05) saturate(1.1);">
            <img src="data:image/png;base64,{dumper_b64}" style="width:100%;" />
        </div>
        <div style="position:absolute;bottom:89px;width:185px;z-index:9;animation: driveTruck 10s linear infinite;animation-delay:-2.5s;filter: drop-shadow(0 5px 15px rgba(0,0,0,0.6)) brightness(1.05) saturate(1.1);">
            <img src="data:image/png;base64,{dumper_b64}" style="width:100%;" />
        </div>
        <div style="position:absolute;bottom:97px;width:180px;z-index:9;animation: driveTruck 8.5s linear infinite;animation-delay:-5s;filter: drop-shadow(0 5px 15px rgba(0,0,0,0.6)) brightness(1.05) saturate(1.1);">
            <img src="data:image/png;base64,{dumper_b64}" style="width:100%;" />
        </div>
    </div>
    <style>@keyframes driveTruck{{0%{{left:-240px}}100%{{left:110%}}}}</style>
    """
    components.html(html, height=370)

# ----- LIVE MODE -----
if not is_demo:
    st.markdown('<div style="background: linear-gradient(90deg, #0E3A6E, #1A4A8A); padding:10px 18px; border-radius:10px; color:#8AB4F8; border:1px solid #2A6CB6; font-size:13px;">LIVE MODE ACTIVE: Waiting for ESP32 / Sensors - Real-time data from IR, RFID, Load Cell, Current Sensor</div>', unsafe_allow_html=True)
    st.write("")
    render_mine()
    
    # Colourful KPI placeholder - STANDBY
    c1,c2,c3,c4 = st.columns(4)
    with c1:
        st.markdown('<div class="kpi-card"><div class="kpi-title">Production</div><div class="kpi-value">-- t/day</div><div class="kpi-sub">Target: 10,000 | Waiting sensor</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="kpi-card"><div class="kpi-title">Equipment Utilization</div><div class="kpi-value" style="color:#4FC3F7;">-- %</div><div class="kpi-sub"><span style="border:3px solid #4FC3F7; border-radius:50%; padding:2px 8px;">STBY</span> Awaiting IR/RFID</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="kpi-card"><div class="kpi-title">Idle Time</div><div class="kpi-value" style="color:#81D4FA;">-- %</div><div class="kpi-sub">Idle sensors inactive</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="kpi-card"><div class="kpi-title">Energy Consumption</div><div class="kpi-value">-- kWh</div><div class="kpi-sub">(per shift) ACS712 standby</div></div>', unsafe_allow_html=True)

    st.write("")
    col_left, col_right = st.columns([1.3, 1])
    with col_left:
        st.markdown('<div class="kpi-card" style="height:380px;"><div class="kpi-title">Live Equipment Status</div><div style="margin-top:18px; text-align:center; padding:30px;"><div style="font-size:42px;">📡</div><div style="margin-top:12px; font-size:15px; color:#8AB4F8;">Waiting for Actual Sensor Data...</div><div style="margin-top:8px; font-size:12px; color:#5A8AC0;">IR sensors: loading point, haul road, crusher<br>RFID: truck ID &nbsp;|&nbsp; Load Cell: payload<br>Current sensor: energy monitoring</div></div></div>', unsafe_allow_html=True)
    with col_right:
        st.markdown("""
        <div class="kpi-card" style="height:380px; padding:0; overflow:hidden;">
            <div style="padding:14px;">
                <div class="alert-card-red">
                    <div style="display:flex; align-items:center; gap:8px;"><span style="font-size:18px;">💡</span><b>Decision Support</b> <span style="margin-left:auto; background:#FF4D5A; padding:2px 8px; border-radius:10px; font-size:10px;">STANDBY MODE</span></div>
                    <div style="margin-top:10px; font-size:13px;">Production Loss Detection: Awaiting data</div>
                    <div style="font-size:11px; opacity:0.8; margin-top:4px;">--% (-- t/day)</div>
                </div>
                <div class="alert-card-orange">
                    <div style="font-size:12px; font-weight:700;">⚠️ Root Cause Analysis</div>
                    <div style="font-size:11px; margin-top:6px; line-height:1.4;">• Inactive - Awaiting valid sensor data from ESP32. Will activate automatically when IR/RFID data arrives.</div>
                </div>
                <div class="alert-card-green">
                    <div style="font-size:12px; font-weight:700;">💡 Recommended Action</div>
                    <div style="font-size:11px; margin-top:6px; line-height:1.4;">• System in STANDBY - No recommendation until live data.<br>• Connect ESP32 via Wi-Fi to start monitoring.</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="kpi-card" style="height:220px;"><div class="kpi-title">Production Trend &nbsp; <span style="float:right; font-size:10px;">● Actual &nbsp; ● Target</span></div><div style="text-align:center; padding:50px; color:#5A8AC0;">Chart will appear when ESP32 sends real-time data via Wi-Fi</div></div>', unsafe_allow_html=True)

else:
    # ----- DEMO MODE - COLOURFUL FULL -----
    st.markdown('<div style="background: linear-gradient(90deg, #0F5C3E, #14966B); padding:10px 18px; border-radius:10px; color:white; border:1px solid #2ECC71; font-size:13px;">DEMO SIMULATION - Realistic Fleet Working | Production-Loss Analysis Active</div>', unsafe_allow_html=True)
    st.write("")
    render_mine()

    # Generate demo trend
    now = datetime.now()
    times = [now - timedelta(hours=i) for i in range(12,0,-1)]
    actual = [8200 + random.randint(-400,600) for _ in times]
    target = [10000]*len(times)

    # KPI ROW like prototype image
    k1,k2,k3,k4 = st.columns(4)
    with k1:
        st.markdown("""
        <div class="kpi-card">
            <div class="kpi-title">Production</div>
            <div class="kpi-value">8,250 t/day</div>
            <div class="kpi-sub">(Target: 10,000) &nbsp; <span style="color:#FF6B6B;">-18% loss</span></div>
        </div>
        """, unsafe_allow_html=True)
    with k2:
        fig_gauge = go.Figure(go.Indicator(mode="gauge+number", value=72, title={'text':"Equipment Utilization", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#4FC3F7"}, 'bgcolor':"#0F274E", 'borderwidth':0}))
        fig_gauge.update_layout(height=140, margin=dict(l=10,r=10,t=30,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig_gauge, use_container_width=True)
    with k3:
        fig_gauge2 = go.Figure(go.Indicator(mode="gauge+number", value=18, title={'text':"Idle Time", 'font':{'size':11,'color':'#8AB4F8'}}, gauge={'axis':{'range':[0,100]}, 'bar':{'color':"#81D4FA"}, 'bgcolor':"#0F274E"}))
        fig_gauge2.update_layout(height=140, margin=dict(l=10,r=10,t=30,b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color':"white"})
        st.plotly_chart(fig_gauge2, use_container_width=True)
    with k4:
        st.markdown("""
        <div class="kpi-card">
            <div class="kpi-title">Energy Consumption</div>
            <div class="kpi-value">1,240 kWh</div>
            <div class="kpi-sub">(per shift) ACS712 sensor</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1.2, 1])
    with left:
        df_status = pd.DataFrame({
            "Equipment": ["Excavator", "Truck 1", "Truck 2", "Truck 3", "Crusher", "Conveyor"],
            "Status": ["Working", "Hauling", "Waiting (Crusher Queue)", "Loading", "Idle", "Running"],
            "Icon": ["🟢","🔵","🔴","⚪","🟣","🟢"]
        })
        st.markdown('<div class="kpi-card" style="height:420px;"><div class="kpi-title">Live Equipment Status</div>', unsafe_allow_html=True)
        for _, r in df_status.iterrows():
            color = "#0E3A6E" if "Waiting" not in r["Status"] else "#4A1F2A"
            st.markdown(f'<div class="equipment-row" style="background:{color}; border:1px solid #1E4A8A;"><span>{r["Icon"]} {r["Equipment"]}</span><span style="color:#4FC3F7;">{r["Status"]}</span></div>', unsafe_allow_html=True)
        
        # Production trend chart
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(x=times, y=actual, mode='lines+markers', name='Actual', line=dict(color='#4FC3F7', width=2)))
        fig_trend.add_trace(go.Scatter(x=times, y=target, mode='lines', name='Target', line=dict(color='#FF6B6B', dash='dash')))
        fig_trend.update_layout(title="Production Trend", height=200, margin=dict(l=10,r=10,t=40,b=20), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white", size=10), xaxis=dict(gridcolor="#1E3A5F"), yaxis=dict(gridcolor="#1E3A5F"))
        st.plotly_chart(fig_trend, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div style="display:flex; flex-direction:column; gap:0;">
            <div class="alert-card-red">
                <div style="display:flex; align-items:center; gap:8px;"><span style="font-size:20px;">💡</span><div><b>Production Loss Detected</b><div style="font-size:18px; font-weight:800;">-18%</div><div style="font-size:11px; opacity:0.9;">(1,750 t/day)</div></div></div>
            </div>
            <div class="alert-card-orange">
                <div style="font-size:13px; font-weight:700;">⚠️ Root Cause Analysis</div>
                <div style="font-size:12px; margin-top:8px; line-height:1.5;">
                    • <b>Problem Detected:</b> Truck queue at crusher<br>
                    • Truck 2 waiting (High waiting time & low crusher utilization)<br>
                    • Analysis: Crusher-side congestion may cause additional truck waiting time.
                </div>
            </div>
            <div class="alert-card-green">
                <div style="font-size:13px; font-weight:700;">💡 Recommended Action</div>
                <div style="font-size:12px; margin-top:8px; line-height:1.5;">
                    • Redirect Truck 2 to Stockpile B<br>
                    • Adjust dispatch sequence<br>
                    • Increase crusher availability<br>
                    <br>
                    <b>Expected Result:</b> Minimize waiting, smooth fleet flow, +12% production recovery.
                </div>
            </div>
            <div class="kpi-card" style="height:140px; margin-top:12px;">
                <div class="kpi-title">Real-time Data Example (Sensor Readings)</div>
                <div style="font-size:11px; margin-top:10px; line-height:1.6; color:#A8C6F0;">
                    Truck 1 ID (RFID): T001 - 12.5 ton - 3.2A<br>
                    Truck 1 Travel: 4.8 min | Waiting: 2.1 min<br>
                    Crusher Motor Current: 18.6A | Conveyor: 1.2 m/s
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("---")
    st.markdown("""
    <div style="background: linear-gradient(90deg, #0A2F5C, #123C73); padding:14px; border-radius:10px; display:flex; gap:10px; color:white; font-size:11px;">
        <span style="background:#1E6CB6; padding:5px 10px; border-radius:6px;">Data Collection<br><b>Sensors + RFID + ESP32</b></span>
        <span>→</span>
        <span style="background:#6A3FB5; padding:5px 10px; border-radius:6px;">Transmission<br><b>Wi-Fi (Real-time)</b></span>
        <span>→</span>
        <span style="background:#14966B; padding:5px 10px; border-radius:6px;">Analysis<br><b>AI / ML Algorithms</b></span>
        <span>→</span>
        <span style="background:#D47A1F; padding:5px 10px; border-radius:6px;">Decision Support<br><b>Root Cause + Recommendations</b></span>
    </div>
    """, unsafe_allow_html=True)

st.caption("v8 Colourful Prototype | AI-Based Production-Loss Root-Cause & Decision Support | Dark Theme Dashboard | Sunset Mine Animation | Live + Demo")
