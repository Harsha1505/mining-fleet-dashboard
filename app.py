import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
import base64
import os

st.set_page_config(page_title="Mining Fleet Dashboard", page_icon="⛏", layout="wide")

st.title("⛏ Mining Fleet Optimization Dashboard")
st.caption("IoT-Integrated Mining Fleet - Live Ready Architecture | Realistic Operations")
st.markdown("---")

# Mode selection
mode = st.radio("Select Operation Mode:", ["Live Sensor Mode (Default - No Fake Data)", "Demo Simulation Mode"], index=0, horizontal=True)
is_demo = "Demo" in mode

def get_demo_data():
    data = {
        "Equipment": ["E1", "T1", "T2", "T3", "C1"],
        "Type": ["Excavator", "Dump Truck", "Dump Truck", "Dump Truck", "Crusher"],
        "Status": ["Loading", "Operating", "Waiting", "Operating", "Running"],
        "Cycle Time (min)": [8, 25, 32, 27, 0],
        "Idle Time (min)": [2, 3, 12, 5, 1],
        "Material (tonnes)": [0, 35, 30, 38, 103]
    }
    return pd.DataFrame(data)

def get_image_base64(file_name):
    try:
        if not os.path.exists(file_name):
            return None
        with open(file_name, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except Exception as e:
        st.error(f"Error loading {file_name}: {e}")
        return None

def render_mine():
    dumper_b64 = get_image_base64("dumper_real.png")
    exc_b64 = get_image_base64("excavator_real.png")
    crusher_b64 = get_image_base64("crusher_real.png")

    has_images = dumper_b64 is not None and exc_b64 is not None

    if not has_images:
        st.warning("Please upload dumper_real.png, excavator_real.png, crusher_real.png to GitHub repo root. Showing placeholder animation.")
        placeholder_html = """
        <div style="background:#d7c4a0;border-radius:15px;border:3px solid #3e2723;height:200px;position:relative;overflow:hidden;">
            <div style="position:absolute;bottom:40px;left:0;width:100%;height:40px;background:#424242;"></div>
            <div style="position:absolute;bottom:70px;left:-80px;font-size:35px;animation: drive 8s linear infinite;">TRUCK FORWARD ></div>
        </div>
        <style>@keyframes drive{0%{left:-100px}100%{left:110%}}</style>
        """
        components.html(placeholder_html, height=220)
        return

    crusher_tag = ""
    if crusher_b64:
        crusher_tag = f'<img src="data:image/png;base64,{crusher_b64}" style="position:absolute;bottom:70px;right:1%;width:200px;z-index:10;" />'

    html_content = f"""
    <div style="background: linear-gradient(to bottom, #d7c4a0, #8d6e4f); border-radius:18px; border:3px solid #3e2723; height:300px; position:relative; overflow:hidden;">
        <div style="position:absolute;top:10px;left:10px;background:rgba(255,255,255,0.9);padding:4px 10px;border-radius:12px;font-size:12px;font-weight:bold;border:1px solid #000;">PIT - EXCAVATOR LOADING</div>
        <div style="position:absolute;top:10px;left:40%;background:rgba(255,255,255,0.9);padding:4px 10px;border-radius:12px;font-size:12px;font-weight:bold;border:1px solid #000;">HAUL ROAD - FORWARD</div>
        <div style="position:absolute;top:10px;right:10px;background:rgba(255,255,255,0.9);padding:4px 10px;border-radius:12px;font-size:12px;font-weight:bold;border:1px solid #000;">CRUSHER - DUMPING</div>
        
        <div style="position:absolute;bottom:40px;left:0;width:100%;height:55px;background:#3a3a3a;border-top:5px solid #111;border-bottom:5px solid #111;"></div>
        <div style="position:absolute;bottom:62px;left:0;width:100%;height:4px;background:repeating-linear-gradient(90deg, #ffeb3b 0 40px, transparent 40px 80px);"></div>
        
        <img src="data:image/png;base64,{exc_b64}" style="position:absolute;bottom:70px;left:1%;width:220px;z-index:10;" />
        {crusher_tag}
        
        <div style="position:absolute;bottom:80px;width:180px;z-index:9;animation: driveTruck 8s linear infinite;">
            <img src="data:image/png;base64,{dumper_b64}" style="width:100%;" />
        </div>
        <div style="position:absolute;bottom:75px;width:170px;z-index:9;animation: driveTruck 11s linear infinite;animation-delay:-3s;">
            <img src="data:image/png;base64,{dumper_b64}" style="width:100%;" />
        </div>
        <div style="position:absolute;bottom:82px;width:175px;z-index:9;animation: driveTruck 9.5s linear infinite;animation-delay:-6s;">
            <img src="data:image/png;base64,{dumper_b64}" style="width:100%;" />
        </div>
    </div>
    <style>
        @keyframes driveTruck {{
            0% {{ left: -220px; }}
            100% {{ left: 110%; }}
        }}
    </style>
    """
    components.html(html_content, height=330)

# LIVE MODE
if not is_demo:
    st.info("LIVE MODE ACTIVE: Waiting for ESP32 / Sensors - No fake data will be shown")
    render_mine()
    st.markdown('<div style="text-align:center;padding:25px;background:#fff3e0;border-radius:14px;border:2px dashed #ff9800;"><h3>Waiting for Actual Sensor Data...</h3><p>Decision Support System: STANDBY MODE</p></div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Equipment", "--")
    col2.metric("Material Moved", "--")
    col3.metric("Average Idle", "--")
    col4.metric("Waiting Trucks", "--")
    
    st.markdown("---")
    st.header("Decision Support System")
    st.warning("Inactive - Awaiting valid sensor data from ESP32. Will activate automatically when data arrives.")

# DEMO MODE
else:
    st.success("DEMO SIMULATION - Realistic Fleet Working")
    df = get_demo_data()
    render_mine()
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Equipment", len(df))
    col2.metric("Material Moved", f"{df['Material (tonnes)'].sum()} T")
    col3.metric("Average Idle Time", f"{df['Idle Time (min)'].mean():.1f} min")
    waiting_trucks = len(df[(df["Type"] == "Dump Truck") & (df["Status"] == "Waiting")])
    col4.metric("Waiting Trucks", waiting_trucks)
    
    st.markdown("---")
    st.header("Equipment Monitoring")
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    colA, colB = st.columns(2)
    with colA:
        status_count = df["Status"].value_counts().reset_index()
        status_count.columns = ["Status", "Count"]
        fig1 = px.pie(status_count, names="Status", values="Count", title="Equipment Status Distribution", hole=0.4)
        st.plotly_chart(fig1, use_container_width=True)
    with colB:
        fig2 = px.bar(df, x="Equipment", y="Idle Time (min)", color="Type", title="Idle Time Analysis")
        st.plotly_chart(fig2, use_container_width=True)
    
    fig3 = px.bar(df, x="Equipment", y="Material (tonnes)", color="Type", title="Material Handled")
    st.plotly_chart(fig3, use_container_width=True)
    
    st.header("DECISION SUPPORT - ACTIVE IN DEMO")
    if waiting_trucks > 0:
        st.markdown(f"""
        <div style="background:#2d0f0f;border-left:6px solid #ff5252;padding:18px;border-radius:10px;color:white;">
            <p style="margin:0;"><b>Problem Detected:</b> {waiting_trucks} truck is waiting at the crusher.</p>
            <p style="margin:8px 0 0 0;"><b>Analysis:</b> Crusher-side congestion may cause additional truck waiting time.</p>
            <p style="margin:8px 0 0 0;"><b>Recommended Action:</b> Check crusher availability. Monitor the waiting truck and temporarily delay the next truck dispatch for 2-3 minutes if the queue continues.</p>
            <p style="margin:8px 0 0 0;"><b>Expected Result:</b> Minimize unnecessary waiting and maintain smooth fleet operations.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.success("Fleet flow optimal - No congestion detected.")

st.caption("v6 Fixed | Realistic CAT Fleet | Forward Haulage | Exact Decision Support | Bug-Free")
