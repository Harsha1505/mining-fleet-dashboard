import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Mining Fleet Dashboard",
    page_icon="⛏",
    layout="wide"
)

st.title("⛏ Mining Fleet Optimization Dashboard")
st.markdown("IoT-Integrated Mining Fleet - Live Ready Architecture")
st.markdown("---")

mode = st.radio(
    "Operation Mode:",
    ["🟢 Live Sensor Mode (Default - No Fake Data)", "🟡 Demo Simulation Mode"],
    index=0, horizontal=True
)
is_demo = "Demo" in mode

def get_demo_data():
    return pd.DataFrame({
        "Equipment": ["E1", "T1", "T2", "T3", "C1"],
        "Type": ["Excavator", "Dump Truck", "Dump Truck", "Dump Truck", "Crusher"],
        "Status": ["Loading", "Operating", "Waiting", "Operating", "Running"],
        "Cycle Time (min)": [8, 25, 32, 27, 0],
        "Idle Time (min)": [2, 3, 12, 5, 1],
        "Material (tonnes)": [0, 35, 30, 38, 103]
    })

# ========== REALISTIC MINE ANIMATION ==========
def realistic_mine_animation():
    st.markdown("""
    <style>
    .mine-wrapper {
        background: #e6d7b8;
        border-radius: 18px;
        border: 3px solid #4e342e;
        height: 280px;
        position: relative;
        overflow: hidden;
        margin: 10px 0 25px 0;
        box-shadow: inset 0 0 30px rgba(0,0,0,0.2);
    }
    /* Ground layers */
    .pit { position:absolute; bottom:0; left:0; width:35%; height:100%; background: linear-gradient(180deg, #8d6e63 0%, #5d4037 100%); clip-path: polygon(0 30%, 100% 0, 100% 100%, 0 100%); }
    .road { position:absolute; bottom:35px; left:0; width:100%; height:55px; background: #424242; border-top: 5px solid #212121; border-bottom: 5px solid #212121; }
    .road-line { position:absolute; bottom:58px; left:0; width:100%; height:4px; background: repeating-linear-gradient(90deg, #ffeb3b 0 40px, transparent 40px 80px); }
    
    /* EXCAVATOR - Working */
    .excavator { position:absolute; bottom:75px; left: 8%; width: 110px; height: 90px; z-index:10; }
    .exc-base { position:absolute; bottom:0; left:10px; width:70px; height:18px; background:#ff9800; border:2px solid #000; border-radius:4px; }
    .exc-body { position:absolute; bottom:18px; left:5px; width:80px; height:40px; background:#ffb74d; border:2px solid #000; border-radius:6px; }
    .exc-arm1 { position:absolute; bottom:35px; left:65px; width:55px; height:10px; background:#4e342e; transform-origin: left center; animation: arm1 3s ease-in-out infinite; border:2px solid #000; }
    .exc-arm2 { position:absolute; bottom:10px; left:50px; width:50px; height:8px; background:#6d4c41; transform-origin: left center; animation: arm2 3s ease-in-out infinite; border:2px solid #000; }
    .exc-bucket { position:absolute; width:22px; height:18px; background:#3e2723; border:2px solid #000; border-radius:0 0 8px 8px; animation: bucket 3s ease-in-out infinite; }
    
    @keyframes arm1 { 0%,100%{transform: rotate(-20deg);} 50%{transform: rotate(-45deg);} }
    @keyframes arm2 { 0%,100%{transform: rotate(30deg);} 50%{transform: rotate(-10deg);} }
    @keyframes bucket { 0%,100%{bottom:18px; left:95px; transform: rotate(0deg);} 50%{bottom:5px; left:85px; transform: rotate(40deg);} }
    
    /* REALISTIC DUMPER - SVG Styled Div Moving FORWARD (Left to Right) */
    .dumper {
        position:absolute;
        bottom: 88px;
        width: 86px;
        height: 42px;
        z-index: 9;
        animation: driveForward linear infinite;
    }
    .dumper-body { position:absolute; bottom:0; left:0; width:86px; height:42px; }
    .dumper-cab { position:absolute; left:48px; bottom:12px; width:28px; height:22px; background:#ffc107; border:2px solid #000; border-radius:3px 8px 2px 2px; }
    .dumper-cab::after { content:''; position:absolute; left:4px; top:3px; width:12px; height:10px; background:#81d4fa; border:1px solid #000; }
    .dumper-bed { position:absolute; left:0; bottom:14px; width:48px; height:22px; background:#616161; border:2px solid #000; transform: skew(-10deg); }
    .dumper-wheel1, .dumper-wheel2 { position:absolute; bottom:-6px; width:16px; height:16px; background:#212121; border:2px solid #000; border-radius:50%; }
    .dumper-wheel1 { left:8px; } .dumper-wheel2 { left:52px; }
    
    @keyframes driveForward {
        0% { left: -100px; transform: scaleX(1); } /* Facing Right */
        100% { left: 110%; transform: scaleX(1); }
    }
    
    /* Labels */
    .label { position:absolute; top:12px; font-weight:800; font-size:13px; background:rgba(255,255,255,0.9); padding:4px 10px; border-radius:20px; border:1px solid #000; }
    .mat-flow { position:absolute; bottom:100px; left:18%; width:6px; height:6px; background:#5d4037; border-radius:50%; animation: matDrop 3s infinite; }
    @keyframes matDrop { 0%{transform: translateY(0) translateX(0); opacity:1;} 100%{transform: translateY(25px) translateX(15px); opacity:0;} }
    </style>
    
    <div class="mine-wrapper">
        <div class="label" style="left:10px;">⛏ LOADING PIT - EXCAVATOR E1 WORKING</div>
        <div class="label" style="left:44%;">🛣 HAUL ROAD - FORWARD MOVEMENT</div>
        <div class="label" style="right:10px;">🏭 CRUSHER C1</div>
        
        <div class="pit"></div>
        <div class="road"></div>
        <div class="road-line"></div>
        
        <!-- Working Excavator -->
        <div class="excavator">
            <div class="exc-base"></div>
            <div class="exc-body"></div>
            <div class="exc-arm1"></div>
            <div class="exc-arm2"><div class="exc-bucket"></div></div>
        </div>
        <div class="mat-flow" style="animation-delay:0.2s"></div>
        <div class="mat-flow" style="animation-delay:0.6s"></div>
        
        <!-- 3 Dumpers Moving FORWARD Left to Right - Realistic -->
        <div class="dumper" style="animation-duration: 9s;">
            <div class="dumper-body"><div class="dumper-bed"></div><div class="dumper-cab"></div><div class="dumper-wheel1"></div><div class="dumper-wheel2"></div></div>
        </div>
        <div class="dumper" style="animation-duration: 12s; animation-delay: -4s; bottom: 82px; opacity:0.95">
            <div class="dumper-body"><div class="dumper-bed" style="background:#424242"></div><div class="dumper-cab"></div><div class="dumper-wheel1"></div><div class="dumper-wheel2"></div></div>
        </div>
        <div class="dumper" style="animation-duration: 10s; animation-delay: -7s;">
            <div class="dumper-body"><div class="dumper-bed"></div><div class="dumper-cab"></div><div class="dumper-wheel1"></div><div class="dumper-wheel2"></div></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ========== LIVE MODE ==========
if not is_demo:
    st.info("📡 **LIVE MODE:** Waiting for ESP32 Sensor Data - Dashboard shows NO fake readings")
    realistic_mine_animation()
    st.markdown("""
    <div style="text-align:center; padding:30px; background:#fff3e0; border-radius:15px; border:2px dashed #ff9800;">
    <h3>⏳ Waiting for Actual Sensor Data...</h3>
    <p>Load Cell | RFID | IR Sensors | ESP32</p>
    <p><b>Decision Support System: STANDBY MODE</b></p>
    </div>
    """, unsafe_allow_html=True)
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Equipment","--"); c2.metric("Material Moved","--"); c3.metric("Average Idle","--"); c4.metric("Waiting Trucks","--")
    st.markdown("---")
    st.header("💡 Decision Support System")
    st.warning("Inactive - No valid sensor data received yet. It will activate automatically when ESP32 connects.")

# ========== DEMO MODE ==========
else:
    st.success("🟡 DEMO SIMULATION: Showing sample working")
    df = get_demo_data()
    realistic_mine_animation()
    
    total_equipment = len(df)
    total_material = df["Material (tonnes)"].sum()
    average_idle = df["Idle Time (min)"].mean()
    waiting_trucks = len(df[(df["Type"]=="Dump Truck") & (df["Status"]=="Waiting")])

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Equipment", total_equipment)
    c2.metric("Material Moved", f"{total_material} T")
    c3.metric("Average Idle Time", f"{average_idle:.1f} min")
    c4.metric("Waiting Trucks", waiting_trucks)
    st.markdown("---")
    
    st.header("🚜 Equipment Monitoring")
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    colA, colB = st.columns(2)
    with colA:
        status_count = df["Status"].value_counts().reset_index()
        status_count.columns = ["Status","Count"]
        fig1 = px.pie(status_count, names="Status", values="Count", title="Status Distribution", hole=0.45)
        st.plotly_chart(fig1, use_container_width=True)
    with colB:
        fig2 = px.bar(df, x="Equipment", y="Idle Time (min)", color="Type", title="Idle Time Analysis")
        st.plotly_chart(fig2, use_container_width=True)
    
    fig3 = px.bar(df, x="Equipment", y="Material (tonnes)", color="Type", title="Material Handled by Equipment")
    st.plotly_chart(fig3, use_container_width=True)

    st.header("💡 Decision Support System - ACTIVE (Demo Data)")
    if waiting_trucks > 0:
        st.error(f"⚠ Congestion: {waiting_trucks} truck(s) waiting at crusher. Check crusher availability.")
        st.info("✓ Suggested Action: Reassign truck T2 to alternate dump point or hold dispatch for 3 min.")
    else:
        st.success("Fleet flow optimal - No congestion.")

st.caption("Prototype v2 | Realistic Forward Haulage | Excavator Loading Cycle | Live-Ready for ESP32")
