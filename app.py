import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components

st.set_page_config(page_title="Mining Fleet Dashboard", page_icon="⛏", layout="wide")
st.title("⛏ Mining Fleet Optimization Dashboard")
st.caption("IoT-Integrated Mining Fleet - Live Ready Architecture")
st.markdown("---")

mode = st.radio("Operation Mode:", ["🟢 Live Sensor Mode (Default - No Fake Data)", "🟡 Demo Simulation Mode"], index=0, horizontal=True)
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

def render_realistic_mine():
    html_code = """
    <style>
    .mine-wrapper { background: linear-gradient(#e6d7b8, #d2b48c); border-radius: 18px; border: 3px solid #4e342e; height: 260px; position: relative; overflow: hidden; }
    .road { position:absolute; bottom:35px; left:0; width:100%; height:50px; background:#424242; border-top:4px solid #212121; border-bottom:4px solid #212121; }
    .road-line { position:absolute; bottom:56px; left:0; width:100%; height:4px; background: repeating-linear-gradient(90deg, #ffeb3b 0 40px, transparent 40px 80px); }
    .excavator { position:absolute; bottom:70px; left:6%; width:110px; height:90px; z-index:10; }
    .exc-base { position:absolute; bottom:0; left:10px; width:70px; height:14px; background:#ff9800; border:2px solid #000; }
    .exc-body { position:absolute; bottom:14px; left:5px; width:80px; height:38px; background:#ffb74d; border:2px solid #000; border-radius:6px; }
    .exc-arm1 { position:absolute; bottom:30px; left:65px; width:50px; height:10px; background:#4e342e; transform-origin: left center; animation: arm1 2.8s ease-in-out infinite; border:2px solid #000; }
    .exc-arm2 { position:absolute; bottom:10px; left:45px; width:45px; height:8px; background:#6d4c41; transform-origin: left center; animation: arm2 2.8s ease-in-out infinite; border:2px solid #000; }
    .exc-bucket { position:absolute; width:20px; height:16px; background:#3e2723; border:2px solid #000; border-radius:0 0 6px 6px; animation: bucket 2.8s ease-in-out infinite; }
    @keyframes arm1 { 0%,100%{transform: rotate(-15deg);} 50%{transform: rotate(-45deg);} }
    @keyframes arm2 { 0%,100%{transform: rotate(25deg);} 50%{transform: rotate(-15deg);} }
    @keyframes bucket { 0%,100%{bottom:12px; left:85px;} 50%{bottom:0px; left:75px; transform: rotate(35deg);} }
    .dumper { position:absolute; bottom: 78px; width: 86px; height: 42px; z-index:9; animation: driveForward linear infinite; }
    .dumper-bed { position:absolute; left:0; bottom:14px; width:48px; height:20px; background:#616161; border:2px solid #000; transform: skew(-8deg); }
    .dumper-cab { position:absolute; left:48px; bottom:12px; width:28px; height:20px; background:#ffc107; border:2px solid #000; border-radius:3px 7px 2px 2px; }
    .dumper-cab::after { content:''; position:absolute; left:3px; top:2px; width:12px; height:8px; background:#81d4fa; border:1px solid #000; }
    .dumper-wheel1, .dumper-wheel2 { position:absolute; bottom:-6px; width:15px; height:15px; background:#212121; border:2px solid #000; border-radius:50%; }
    .dumper-wheel1 { left:8px; } .dumper-wheel2 { left:52px; }
    @keyframes driveForward { 0% { left: -100px; } 100% { left: 105%; } }
    .label { position:absolute; top:10px; font-weight:800; font-size:12px; background:rgba(255,255,255,0.9); padding:3px 8px; border-radius:12px; border:1px solid #000; font-family: sans-serif; }
    </style>
    <div class="mine-wrapper">
        <div class="label" style="left:10px;">⛏ LOADING - E1 EXCAVATOR WORKING</div>
        <div class="label" style="left:40%;">🛣 HAUL ROAD - FORWARD</div>
        <div class="label" style="right:10px;">🏭 CRUSHER</div>
        <div class="road"></div><div class="road-line"></div>
        <div class="excavator"><div class="exc-base"></div><div class="exc-body"></div><div class="exc-arm1"></div><div class="exc-arm2"><div class="exc-bucket"></div></div></div>
        <div class="dumper" style="animation-duration: 7s;"><div class="dumper-bed"></div><div class="dumper-cab"></div><div class="dumper-wheel1"></div><div class="dumper-wheel2"></div></div>
        <div class="dumper" style="animation-duration: 10s; animation-delay: -3s; bottom:72px;"><div class="dumper-bed" style="background:#424242"></div><div class="dumper-cab"></div><div class="dumper-wheel1"></div><div class="dumper-wheel2"></div></div>
        <div class="dumper" style="animation-duration: 8.5s; animation-delay: -6s;"><div class="dumper-bed"></div><div class="dumper-cab"></div><div class="dumper-wheel1"></div><div class="dumper-wheel2"></div></div>
    </div>
    """
    components.html(html_code, height=290)

if not is_demo:
    st.info("📡 **LIVE MODE:** Waiting for ESP32 - No fake data will be shown")
    render_realistic_mine()
    st.markdown("<div style='text-align:center; padding:25px; background:#fff3e0; border-radius:15px; border:2px dashed #ff9800;'><h3>⏳ Waiting for Actual Sensor Data...</h3><p>Decision Support: STANDBY</p></div>", unsafe_allow_html=True)
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Equipment","--"); c2.metric("Material Moved","--"); c3.metric("Average Idle","--"); c4.metric("Waiting Trucks","--")
    st.markdown("---")
    st.warning("Decision Support is inactive - waiting for valid ESP32 data.")
else:
    st.success("🟡 DEMO SIMULATION - Sample Working Data")
    df = get_demo_data()
    render_realistic_mine()
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Equipment", len(df))
    c2.metric("Material Moved", f"{df['Material (tonnes)'].sum()} T")
    c3.metric("Average Idle Time", f"{df['Idle Time (min)'].mean():.1f} min")
    c4.metric("Waiting Trucks", len(df[(df["Type"]=="Dump Truck") & (df["Status"]=="Waiting")]))
    st.markdown("---")
    st.dataframe(df, use_container_width=True, hide_index=True)
    col1, col2 = st.columns(2)
    with col1:
        sc = df["Status"].value_counts().reset_index(); sc.columns=["Status","Count"]
        st.plotly_chart(px.pie(sc, names="Status", values="Count", title="Status Distribution", hole=0.45), use_container_width=True)
    with col2:
        st.plotly_chart(px.bar(df, x="Equipment", y="Idle Time (min)", color="Type", title="Idle Time"), use_container_width=True)
    st.plotly_chart(px.bar(df, x="Equipment", y="Material (tonnes)", color="Type", title="Material Handled"), use_container_width=True)
    st.header("💡 Decision Support (Active in Demo)")
    waiting_trucks = len(df[(df["Type"]=="Dump Truck") & (df["Status"]=="Waiting")])
    if waiting_trucks>0:
        st.error(f"⚠ Congestion: {waiting_trucks} truck waiting at crusher")
        st.info("✓ Action: Reassign or hold dispatch for 3 min")
    else:
        st.success("Fleet flow optimal")
st.caption("Prototype v3 | Forward Haulage Fixed | No Raw Code Display")
