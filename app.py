import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="Mining Operations Intelligence", page_icon="⛏️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html,body,[class*="css"]{font-family:Inter,sans-serif}
.stApp{background:radial-gradient(circle at 15% 0%,#12334b 0,#071522 42%,#050d17 100%);color:#eaf4ff}
.block-container{padding-top:1.2rem;max-width:1600px}
.hero{background:linear-gradient(115deg,#06345a,#075985 55%,#0e7490);border:1px solid #287da2;border-radius:18px;padding:22px 26px;margin-bottom:16px;box-shadow:0 12px 35px #0006}
.hero h1{color:white;font-size:clamp(25px,3vw,38px);font-weight:800;margin:0}
.hero p{color:#d5f1ff;margin:8px 0 0;font-size:15px}
.kpi{background:linear-gradient(145deg,#103b59,#09243a);border:1px solid #226184;border-radius:14px;padding:15px;min-height:105px;box-shadow:0 6px 18px #0003}
.kpi-label{color:#9fc5dd;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.6px}
.kpi-value{color:white;font-size:29px;font-weight:800;margin-top:7px}
.kpi-note{color:#8ee7d0;font-size:11px}
.panel{background:linear-gradient(145deg,rgba(14,39,60,.96),rgba(7,24,39,.96));border:1px solid #1b5273;border-radius:15px;padding:15px;margin-bottom:12px}
.panel h3{margin:0 0 10px;color:#dff5ff;font-size:17px}
.pill{display:inline-block;padding:5px 10px;border-radius:20px;font-size:11px;font-weight:700}
.green{background:#064e3b;color:#86efac;border:1px solid #10b981}
.amber{background:#713f12;color:#fde68a;border:1px solid #f59e0b}
.red{background:#7f1d1d;color:#fecaca;border:1px solid #ef4444}
.route{position:relative;overflow:hidden;border-radius:14px;min-height:220px;background:linear-gradient(180deg,#173b4c 0%,#244b50 48%,#293b35 49%,#172a2a 100%);border:1px solid #36728a;padding:16px;margin-bottom:12px}
.route-label{position:absolute;z-index:2;background:#082f49e8;color:#e0f2fe;border:1px solid #38bdf8;border-radius:8px;padding:6px 10px;font-size:12px;font-weight:700}
.road{position:absolute;left:-3%;right:-3%;top:58%;height:48px;transform:rotate(-5deg);background:#6b7280;border-top:4px dashed #e5e7eb;border-bottom:4px solid #9ca3af}
.truck{position:absolute;top:43%;left:-12%;font-size:34px;z-index:3;animation:drive 12s linear infinite;filter:drop-shadow(0 5px 4px #0009)}
.truck.t2{top:65%;animation-duration:16s;animation-delay:-7s;font-size:29px}
.truck.t3{top:30%;animation-duration:19s;animation-delay:-11s;font-size:26px}
@keyframes drive{from{left:-12%;transform:translateY(0)}to{left:110%;transform:translateY(0)}}
.pulse{width:9px;height:9px;display:inline-block;background:#34d399;border-radius:50%;box-shadow:0 0 0 0 #34d39999;animation:pulse 1.6s infinite;margin-right:7px}
@keyframes pulse{0%{box-shadow:0 0 0 0 #34d39999}70%{box-shadow:0 0 0 9px #34d39900}100%{box-shadow:0 0 0 0 #34d39900}}
.sensor{border-radius:11px;padding:11px;background:#0a263b;border:1px solid #1c526e;min-height:88px}
.sensor strong{display:block;color:#e0f2fe;font-size:13px}.sensor span{color:#8fb9d2;font-size:11px}
.alertbox{background:linear-gradient(120deg,#641d2a,#3e1724);border:1px solid #ef4444;border-radius:12px;padding:14px;color:#ffe4e6}
.goodbox{background:linear-gradient(120deg,#064e3b,#073b3a);border:1px solid #10b981;border-radius:12px;padding:14px;color:#d1fae5}
.flowstep{background:#0b3048;border:1px solid #28749a;border-radius:10px;text-align:center;padding:12px 7px;color:#dff5ff;font-size:12px;font-weight:700;min-height:65px}
.muted{color:#91b5ca;font-size:11px}
div[data-testid="stMetric"]{background:#0d2b43;border:1px solid #205573;padding:10px 14px;border-radius:12px}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>⛏️ Mining Operations Intelligence Dashboard</h1>
<p>IoT-Integrated Mining Fleet Optimization • Real-Time Monitoring • Operational Intelligence</p>
<div style="margin-top:13px"><span class="pill green"><span class="pulse"></span>DASHBOARD ONLINE</span> &nbsp; <span class="pill amber">PROTOTYPE MODE</span></div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("⚙️ Dashboard Settings")
    source = st.radio("Data source", ["Demo simulation", "Upload sensor CSV"])
    st.caption("Demo values are illustrative, not actual mine readings.")
    st.markdown("Required CSV columns: `Equipment`, `Type`, `Status`")
    st.markdown("Optional: `Cycle Time (min)`, `Idle Time (min)`, `Material (tonnes)`, `Load (kg)`, `RFID`, `Location`, `Event`, `Timestamp`, `Loading Point`, `Crusher Point`")

demo = pd.DataFrame({
    "Equipment":["E1","T1","T2","T3","C1"],
    "Type":["Excavator","Dump Truck","Dump Truck","Dump Truck","Crusher"],
    "Status":["Loading","Hauling","Waiting","Hauling","Running"],
    "Cycle Time (min)":[8,25,32,27,0],
    "Idle Time (min)":[2,3,12,5,1],
    "Material (tonnes)":[0,35,30,38,103],
    "Load (kg)":[None,12500,None,13200,None],
    "RFID":["—","T001","T002","T003","—"],
    "Location":["Loading point","Haul road","Crusher queue","Haul road","Crusher point"],
    "Event":["Loading","Hauling","Waiting at crusher","Hauling","Crushing"],
    "Timestamp":["Demo"]*5,
    "Loading Point":["Detected","Clear","Clear","Clear","Clear"],
    "Crusher Point":["Clear","Clear","Detected","Clear","Detected"]
})

uploaded = None
if source == "Upload sensor CSV":
    uploaded = st.file_uploader("Upload sensor data CSV", type=["csv"])
if uploaded is not None:
    try:
        df = pd.read_csv(uploaded)
        missing = [c for c in ["Equipment","Type","Status"] if c not in df.columns]
        if missing:
            st.error("Missing required columns: " + ", ".join(missing))
            st.stop()
        defaults = {"Cycle Time (min)":0,"Idle Time (min)":0,"Material (tonnes)":0,"Load (kg)":None,
                    "RFID":"Not detected","Location":"Unknown","Event":"No event","Timestamp":"Not available",
                    "Loading Point":"No signal","Crusher Point":"No signal"}
        for c,v in defaults.items():
            if c not in df.columns: df[c] = v
        mode = "UPLOADED SENSOR DATA"
    except Exception as exc:
        st.error(f"Could not read CSV: {exc}")
        st.stop()
else:
    df = demo.copy()
    mode = "DEMO SIMULATION — NOT LIVE SENSOR DATA" if source == "Demo simulation" else "WAITING FOR SENSOR CSV — DEMO PREVIEW"

for c in ["Cycle Time (min)","Idle Time (min)","Material (tonnes)","Load (kg)"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
for c in ["Equipment","Type","Status"]:
    df[c] = df[c].fillna("Unknown").astype(str)

trucks = df[df["Type"].str.contains("truck",case=False,na=False)]
waiting = int(trucks["Status"].str.lower().str.contains("wait|queue").sum())
avg_idle = float(df["Idle Time (min)"].fillna(0).mean()) if len(df) else 0
transported = float(trucks["Material (tonnes)"].fillna(0).sum())
loads = df["Load (kg)"].dropna()
load_value = float(loads.iloc[-1]) if not loads.empty else None
demo_mode = mode.startswith("DEMO") or mode.startswith("WAITING")

st.markdown(f'<div class="muted">DATA MODE: <b>{mode}</b> &nbsp; • &nbsp; Updated: {datetime.now().strftime("%d %b %Y, %H:%M:%S")}</div>',unsafe_allow_html=True)

kpis = st.columns(5)
for col,(label,value,note) in zip(kpis,[
    ("Equipment",str(df["Equipment"].nunique()),"Tracked assets"),
    ("Material hauled",f"{transported:,.0f} T","Truck-reported total"),
    ("Average idle",f"{avg_idle:.1f} min","Across listed assets"),
    ("Waiting trucks",str(waiting),"Queue monitoring"),
    ("Latest load",f"{load_value:,.0f} kg" if load_value is not None else "—","Load cell / HX711")
]):
    col.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-note">{note}</div></div>',unsafe_allow_html=True)

st.markdown('<div class="panel"><h3>🗺️ Animated Mine Site — Fleet Movement Simulation</h3><div class="muted">Decorative prototype animation. Truck movement is not GPS tracking.</div></div>',unsafe_allow_html=True)
st.markdown("""
<div class="route">
 <div class="route-label" style="left:3%;top:10%">🚜 EXCAVATOR / LOADING</div>
 <div class="route-label" style="left:43%;top:8%">🛣️ HAUL ROAD</div>
 <div class="route-label" style="right:3%;top:10%">🏭 CRUSHER / PLANT</div>
 <div class="route-label" style="left:12%;bottom:8%">📡 RFID + LOAD CELL</div>
 <div class="route-label" style="right:12%;bottom:8%">📍 IR DETECTION</div>
 <div class="road"></div><div class="truck">🚛</div><div class="truck t2">🚚</div><div class="truck t3">🚛</div>
 <div style="position:absolute;left:5%;top:48%;font-size:35px;z-index:2">🚜</div>
 <div style="position:absolute;right:5%;top:43%;font-size:38px;z-index:2">🏭</div>
 <div style="position:absolute;left:45%;top:82%;color:#b6d7e7;font-size:11px">ANIMATED HAUL ROUTE</div>
</div>
""",unsafe_allow_html=True)

st.markdown('<div class="panel"><h3>📡 IoT Sensor & Hardware Monitoring</h3></div>',unsafe_allow_html=True)
sensor_cols=st.columns(4)
sensor_rows=[
    ("ESP32 Controller","USB / Wi-Fi gateway","Awaiting hardware" if demo_mode else "CSV data loaded"),
    ("RFID Reader","Truck identity tags","Awaiting hardware" if demo_mode else "Check RFID values"),
    ("Load Cell + HX711","Payload measurement","Awaiting hardware" if demo_mode else ("Reading available" if load_value is not None else "No load data")),
    ("IR / Proximity","Point presence detection","Awaiting hardware" if demo_mode else "CSV fields available")
]
for col,(name,desc,status) in zip(sensor_cols,sensor_rows):
    col.markdown(f'<div class="sensor"><strong>◉ {name}</strong><span>{desc}</span><div style="margin-top:9px"><span class="pill {"amber" if demo_mode else "green"}">{status}</span></div></div>',unsafe_allow_html=True)

left,right=st.columns([1.35,1])
with left:
    st.markdown('<div class="panel"><h3>🚦 Live Equipment Status</h3></div>',unsafe_allow_html=True)
    st.dataframe(df[["Equipment","Type","Status","Location","Event"]],use_container_width=True,hide_index=True)
with right:
    st.markdown('<div class="panel"><h3>📍 Operational Checkpoints</h3></div>',unsafe_allow_html=True)
    for title,colname in [("Loading point","Loading Point"),("Crusher point","Crusher Point")]:
        vals=df[colname].fillna("No signal").astype(str).str.lower()
        detected=int(vals.isin(["detected","present","occupied","yes","1","true"]).sum())
        st.metric(title,f"{detected} detection(s)")
    st.caption("Counts are calculated from the selected dataset, not direct device connection.")

chart_a,chart_b=st.columns(2)
with chart_a:
    st.markdown('<div class="panel"><h3>📊 Equipment Status Distribution</h3></div>',unsafe_allow_html=True)
    counts=df["Status"].value_counts().reset_index()
    counts.columns=["Status","Count"]
    fig=px.pie(counts,names="Status",values="Count",hole=.58,color_discrete_sequence=["#22d3ee","#34d399","#f59e0b","#f87171","#818cf8"])
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#dbeafe",margin=dict(t=10,b=5,l=5,r=5),legend_title="")
    st.plotly_chart(fig,use_container_width=True)
with chart_b:
    st.markdown('<div class="panel"><h3>⏱️ Idle Time by Equipment</h3></div>',unsafe_allow_html=True)
    fig2=px.bar(df,x="Equipment",y="Idle Time (min)",color="Type",color_discrete_sequence=["#38bdf8","#2dd4bf","#fbbf24"])
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#dbeafe",margin=dict(t=10,b=5,l=5,r=5),xaxis=dict(gridcolor="#24445b"),yaxis=dict(gridcolor="#24445b"))
    st.plotly_chart(fig2,use_container_width=True)

st.markdown("---")
st.markdown('<div class="panel"><h3>🧠 Production-Loss Root Cause & Decision Support</h3><div class="muted">Rule-based prototype insights from the selected data; this is not a trained AI model.</div></div>',unsafe_allow_html=True)
if waiting:
    st.markdown(f'<div class="alertbox"><b>⚠️ Potential congestion detected</b><br>{waiting} truck(s) have a waiting/queue status. Review crusher availability, dispatch sequence and loading balance.</div>',unsafe_allow_html=True)
    st.markdown('<div class="goodbox" style="margin-top:10px"><b>✓ Suggested action</b><br>Check the crusher queue first; consider reassigning or holding trucks to reduce unnecessary waiting.</div>',unsafe_allow_html=True)
elif avg_idle>5:
    st.markdown('<div class="alertbox"><b>⚠️ High idle-time indicator</b><br>Average idle time exceeds the prototype threshold. Review equipment allocation and operating delays.</div>',unsafe_allow_html=True)
else:
    st.markdown('<div class="goodbox"><b>✓ No major warning in selected data</b><br>Continue monitoring cycle time, waiting events and equipment availability.</div>',unsafe_allow_html=True)

st.markdown("---")
st.markdown('<div class="panel"><h3>🔄 Planned Hardware Integration</h3></div>',unsafe_allow_html=True)
flow=st.columns(5)
for col,(title,sub) in zip(flow,[("① Sensors","RFID • IR • Load cell"),("② ESP32","Read and timestamp"),("③ USB / Wi-Fi","Python gateway"),("④ Data service","Store and validate"),("⑤ Dashboard","Monitor and analyze")]):
    col.markdown(f'<div class="flowstep">{title}<br><span class="muted">{sub}</span></div>',unsafe_allow_html=True)

with st.expander("📄 View selected data and download CSV"):
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.download_button("Download displayed data",df.to_csv(index=False).encode("utf-8"),file_name="mining_fleet_data.csv",mime="text/csv")

st.markdown('<div style="text-align:center;color:#7396ad;font-size:11px;padding:18px">Mining Operations Intelligence • Streamlit Prototype • Animation is visual only; real sensor integration is pending.</div>',unsafe_allow_html=True)
