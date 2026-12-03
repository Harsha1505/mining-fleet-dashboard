
import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
import base64, os

st.set_page_config(page_title="Mining Fleet Dashboard", page_icon="⛏", layout="wide")
st.title("Mining Fleet Optimization Dashboard")
st.caption("IoT-Integrated Mining Fleet - Live Ready Architecture | Realistic Operations")
st.markdown("---")

mode = st.radio("Operation Mode:", ["Live Sensor Mode (Default - No Fake Data)", "Demo Simulation Mode"], index=0, horizontal=True)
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

def img_to_base64(path):
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def render_real_mine():
    dumper_b64 = img_to_base64("dumper_real.png")
    exc_b64 = img_to_base64("excavator_real.png")
    crusher_b64 = img_to_base64("crusher_real.png")
    if not dumper_b64 or not exc_b64:
        st.warning("Upload dumper_real.png, excavator_real.png, crusher_real.png to GitHub for realistic view. Showing placeholder.")
        html = '''
        <style>.mine{background:#d7c4a0;border-radius:18px;border:3px solid #3e2723;height:200px;position:relative;overflow:hidden}.road{position:absolute;bottom:40px;left:0;width:100%;height:40px;background:#3a3a3a}.truck{position:absolute;bottom:75px;font-size:40px;animation:driveReal linear infinite}@keyframes driveReal{0%{left:-80px}100%{left:110%}}</style>
        <div class="mine"><div class="road"></div><div class="truck" style="animation-duration:8s;">TRUCK</div></div>
        '''
        components.html(html, height=250)
        return

    crusher_html = f'<img src="data:image/png;base64,{crusher_b64}" style="position:absolute;bottom:75px;right:1%;width:210px;z-index:10;filter:drop-shadow(3px 3px 5px rgba(0,0,0,0.5));"/>' if crusher_b64 else ""

    html = f'''
    <style>
    .mine{{background:linear-gradient(to bottom,#d7c4a0 0%,#b89a6a 25%,#8d6e4f 26%,#4e342e 100%);border-radius:18px;border:3px solid #3e2723;height:300px;position:relative;overflow:hidden}}
    .road{{position:absolute;bottom:40px;left:0;width:100%;height:56px;background:#3a3a3a;border-top:5px solid #1a1a1a;border-bottom:5px solid #1a1a1a}}
    .road-line{{position:absolute;bottom:63px;left:0;width:100%;height:5px;background:repeating-linear-gradient(90deg,#ffeb3b 0 45px,transparent 45px 90px)}}
    .exc-img{{position:absolute;bottom:75px;left:1%;width:220px;z-index:10;filter:drop-shadow(4px 4px 6px rgba(0,0,0,0.5))}}
    .dumper-real{{position:absolute;bottom:85px;width:185px;z-index:9;animation:driveReal linear infinite;filter:drop-shadow(3px 5px 4px rgba(0,0,0,0.6))}}
    @keyframes driveReal{{0%{{left:-220px}}100%{{left:110%}}}}
    .label{{position:absolute;top:10px;font-weight:800;font-size:12px;background:rgba(255,255,255,0.92);padding:5px 10px;border-radius:14px;border:1px solid #000;font-family:sans-serif}}
    </style>
    <div class="mine">
        <div class="label" style="left:10px;">PIT - CAT 6060 LOADING</div>
        <div class="label" style="left:40%;">HAUL ROAD - FORWARD</div>
        <div class="label" style="right:10px;">CRUSHER C1 - DUMPING</div>
        <div class="road"></div><div class="road-line"></div>
        <img src="data:image/png;base64,{exc_b64}" class="exc-img"/>
        {crusher_html}
        <div class="dumper-real" style="animation-duration:8s;"><img src="data:image/png;base64,{dumper_b64}" style="width:100%;"/></div>
        <div class="dumper-real" style="animation-duration:11s;animation-delay:-3.5s;bottom:78px;width:170px;"><img src="data:image/png;base64,{dumper_b64}" style="width:100%;"/></div>
        <div class="dumper-real" style="animation-duration:9.2s;animation-delay:-7s;width:180px;"><img src="data:image/png;base64,{dumper_b64}" style="width:100%;"/></div>
    </div>
    '''
    components.html(html, height=330)

if not is_demo:
    st.info("LIVE MODE: Waiting for ESP32 - No fake data")
    render_real_mine()
    st.markdown("<div style='text-align:center;padding:25px;background:#fff3e0;border-radius:14px;border:2px dashed #ff9800;'><h3>Waiting for Actual Sensor Data...</h3><p>Decision Support: STANDBY</p></div>", unsafe_allow_html=True)
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Equipment","--"); c2.metric("Material Moved","--"); c3.metric("Average Idle","--"); c4.metric("Waiting Trucks","--")
    st.warning("Decision Support inactive - awaiting valid ESP32 data.")
else:
    st.success("DEMO SIMULATION - Realistic Fleet Working")
    df = get_demo_data()
    render_real_mine()
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Equipment", len(df))
    c2.metric("Material Moved", f"{df['Material (tonnes)'].sum()} T")
    c3.metric("Average Idle Time", f"{df['Idle Time (min)'].mean():.1f} min")
    c4.metric("Waiting Trucks", len(df[(df['Type']=='Dump Truck') & (df['Status']=='Waiting')]))
    st.markdown("---")
    st.dataframe(df, use_container_width=True, hide_index=True)
    col1,col2 = st.columns(2)
    with col1:
        sc = df["Status"].value_counts().reset_index(); sc.columns=["Status","Count"]
        st.plotly_chart(px.pie(sc, names="Status", values="Count", title="Equipment Status", hole=0.45), use_container_width=True)
    with col2:
        st.plotly_chart(px.bar(df, x="Equipment", y="Idle Time (min)", color="Type", title="Idle Time"), use_container_width=True)
    st.plotly_chart(px.bar(df, x="Equipment", y="Material (tonnes)", color="Type", title="Material Handled"), use_container_width=True)
    st.header("DECISION SUPPORT - ACTIVE IN DEMO")
    wt = len(df[(df['Type']=='Dump Truck') & (df['Status']=='Waiting')])
    if wt>0:
        st.markdown(f'''
        <div style="background:#2d0f0f;border-left:6px solid #ff5252;padding:18px;border-radius:10px;color:#fff;">
            <p style="margin:0;"><b>Problem Detected:</b> {wt} truck is waiting at the crusher.</p>
            <p style="margin:8px 0 0 0;"><b>Analysis:</b> Crusher-side congestion may cause additional truck waiting time.</p>
            <p style="margin:8px 0 0 0;"><b>Recommended Action:</b> Check crusher availability. Monitor the waiting truck and temporarily delay the next truck dispatch for 2-3 minutes if the queue continues.</p>
            <p style="margin:8px 0 0 0;"><b>Expected Result:</b> Minimize unnecessary waiting and maintain smooth fleet operations.</p>
        </div>
        ''', unsafe_allow_html=True)
    else:
        st.success("Fleet flow optimal")

st.caption("v5.2 Complete Realistic Mine | Dumper + Excavator + Crusher | Forward Haulage")
