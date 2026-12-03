import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Mining Operations Intelligence",
    page_icon="⛏️",
    layout="wide"
)

# ==========================================
# CUSTOM DESIGN + ANIMATIONS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: Inter, sans-serif;
}

.stApp {
    background: radial-gradient(circle at 15% 0%, #12334b, #071522 48%, #050d17);
    color: #eaf4ff;
}

.block-container {
    padding-top: 1.2rem;
    max-width: 1600px;
}

.hero {
    background: linear-gradient(115deg,#06345a,#075985,#0e7490);
    border: 1px solid #287da2;
    border-radius: 18px;
    padding: 24px;
    margin-bottom: 18px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
}

.hero p {
    color: #d5f1ff;
}

.panel {
    background: linear-gradient(145deg,#0e273c,#071827);
    border: 1px solid #1b5273;
    border-radius: 15px;
    padding: 16px;
    margin-bottom: 12px;
}

.kpi {
    background: linear-gradient(145deg,#103b59,#09243a);
    border: 1px solid #226184;
    border-radius: 14px;
    padding: 16px;
    min-height: 105px;
}

.kpi-label {
    color: #9fc5dd;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
}

.kpi-value {
    color: white;
    font-size: 29px;
    font-weight: 800;
    margin-top: 8px;
}

.kpi-note {
    color: #8ee7d0;
    font-size: 11px;
}

.pill {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
}

.green {
    background: #064e3b;
    color: #86efac;
    border: 1px solid #10b981;
}

.amber {
    background: #713f12;
    color: #fde68a;
    border: 1px solid #f59e0b;
}

.red {
    background: #7f1d1d;
    color: #fecaca;
    border: 1px solid #ef4444;
}

.waitbox {
    background: linear-gradient(120deg,#18354b,#10283c);
    border: 1px solid #36708e;
    border-radius: 14px;
    padding: 22px;
    color: #d9efff;
}

.alertbox {
    background: linear-gradient(120deg,#641d2a,#3e1724);
    border: 1px solid #ef4444;
    border-radius: 12px;
    padding: 16px;
    color: #ffe4e6;
}

.goodbox {
    background: linear-gradient(120deg,#064e3b,#073b3a);
    border: 1px solid #10b981;
    border-radius: 12px;
    padding: 16px;
    color: #d1fae5;
}

.sensor {
    border-radius: 11px;
    padding: 14px;
    background: #0a263b;
    border: 1px solid #1c526e;
    min-height: 105px;
}

.sensor strong {
    display: block;
    color: #e0f2fe;
    font-size: 14px;
}

.sensor span {
    color: #8fb9d2;
    font-size: 11px;
}

.route {
    position: relative;
    overflow: hidden;
    border-radius: 15px;
    min-height: 280px;
    background: linear-gradient(
        180deg,
        #244452 0%,
        #405b50 48%,
        #374638 49%,
        #26382e 100%
    );
    border: 1px solid #36728a;
    margin-bottom: 16px;
}

.route-label {
    position: absolute;
    z-index: 5;
    background: #082f49ed;
    color: #e0f2fe;
    border: 1px solid #38bdf8;
    border-radius: 8px;
    padding: 7px 11px;
    font-size: 12px;
    font-weight: 700;
}

.road {
    position: absolute;
    left: -3%;
    right: -3%;
    top: 62%;
    height: 72px;
    transform: rotate(-3deg);
    background: linear-gradient(#858b8d,#555d62);
    border-top: 4px solid #c5cbd0;
    border-bottom: 4px solid #c5cbd0;
}

.road:after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    top: 32px;
    border-top: 3px dashed #f4f4e8;
}

/* Forward-moving mining dump trucks */

.dumper {
    position: absolute;
    z-index: 4;
    top: 37%;
    width: 190px;
    height: 105px;
    animation: drive-forward 14s linear infinite;
    filter: drop-shadow(0 9px 5px #0009);
}

.dumper.second {
    top: 64%;
    width: 155px;
    animation-duration: 19s;
    animation-delay: -8s;
}

.dumper.third {
    top: 20%;
    width: 140px;
    animation-duration: 22s;
    animation-delay: -13s;
}

@keyframes drive-forward {
    from {
        left: -220px;
    }
    to {
        left: calc(100% + 220px);
    }
}

.flowstep {
    background: #0b3048;
    border: 1px solid #28749a;
    border-radius: 10px;
    text-align: center;
    padding: 14px 7px;
    color: #dff5ff;
    font-size: 12px;
    font-weight: 700;
    min-height: 70px;
}

.muted {
    color: #91b5ca;
    font-size: 11px;
}

.pulse {
    display: inline-block;
    width: 9px;
    height: 9px;
    background: #34d399;
    border-radius: 50%;
    margin-right: 7px;
    animation: pulse 1.5s infinite;
}

@keyframes pulse {
    0% { box-shadow: 0 0 0 0 #34d39999; }
    70% { box-shadow: 0 0 0 9px #34d39900; }
    100% { box-shadow: 0 0 0 0 #34d39900; }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# REALISTIC DUMPER SVG
# ==========================================

def dumper_svg():

    return """
    <svg viewBox="0 0 260 125"
         width="100%" height="100%"
         xmlns="http://www.w3.org/2000/svg">

    <defs>
        <linearGradient id="yellow" x1="0" x2="0" y1="0" y2="1">
            <stop stop-color="#ffd84a"/>
            <stop offset="1" stop-color="#c88712"/>
        </linearGradient>
        <linearGradient id="glass" x1="0" x2="0" y1="0" y2="1">
            <stop stop-color="#b5e4f7"/>
            <stop offset="1" stop-color="#43758e"/>
        </linearGradient>
    </defs>

    <!-- Heavy dumper body -->
    <path d="M18 20 L151 29 L167 75 L28 75 Z"
          fill="url(#yellow)" stroke="#6d4b10" stroke-width="3"/>

    <path d="M24 23 L150 32 L145 43 L25 35 Z"
          fill="#f9e08a"/>

    <!-- Chassis -->
    <path d="M12 74 L188 74 L208 86 L207 96 L17 96 Z"
          fill="#333b40" stroke="#111820" stroke-width="3"/>

    <!-- Driver cabin facing RIGHT -->
    <path d="M164 42 L202 42 L222 59 L231 87 L181 87 L164 73 Z"
          fill="url(#yellow)" stroke="#6d4b10" stroke-width="3"/>

    <!-- Windscreen -->
    <path d="M179 47 L198 47 L213 61 L183 61 Z"
          fill="url(#glass)" stroke="#263d4a" stroke-width="2"/>

    <path d="M185 65 L215 65 L222 81 L185 81 Z"
          fill="#dca32c"/>

    <!-- Headlight -->
    <rect x="220" y="78" width="13" height="7"
          rx="2" fill="#fff5c2"/>

    <!-- Wheels -->
    <circle cx="58" cy="91" r="21"
            fill="#15191c" stroke="#69747b" stroke-width="5"/>
    <circle cx="58" cy="91" r="9" fill="#aeb8bd"/>

    <circle cx="153" cy="91" r="21"
            fill="#15191c" stroke="#69747b" stroke-width="5"/>
    <circle cx="153" cy="91" r="9" fill="#aeb8bd"/>

    <circle cx="204" cy="91" r="17"
            fill="#15191c" stroke="#69747b" stroke-width="4"/>
    <circle cx="204" cy="91" r="7" fill="#aeb8bd"/>

    </svg>
    """


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>⛏️ Mining Operations Intelligence Dashboard</h1>
    <p>
        IoT-Integrated Mining Fleet Optimization |
        Real-Time Monitoring |
        Operational Intelligence
    </p>
    <span class="pill green">
        <span class="pulse"></span>
        DASHBOARD ONLINE
    </span>
    &nbsp;
    <span class="pill amber">
        SENSOR CONNECTION PENDING
    </span>
</div>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("⚙️ Dashboard Settings")

    source = st.radio(
        "Dashboard Mode",
        [
            "Live Sensor Mode",
            "Demo Simulation",
            "Upload Sensor CSV"
        ],
        index=0
    )

    st.caption(
        "Live Sensor Mode is the default. "
        "It waits for actual readings."
    )

    st.markdown("---")

    st.markdown("### Expected sensor data")

    st.write("• ESP32")
    st.write("• RFID reader")
    st.write("• Load cell + HX711")
    st.write("• IR / Proximity sensors")


# ==========================================
# DEMO DATA — OPTIONAL ONLY
# ==========================================

demo = pd.DataFrame({

    "Equipment": ["E1", "T1", "T2", "T3", "C1"],

    "Type": [
        "Excavator",
        "Dump Truck",
        "Dump Truck",
        "Dump Truck",
        "Crusher"
    ],

    "Status": [
        "Loading",
        "Hauling",
        "Waiting",
        "Hauling",
        "Running"
    ],

    "Cycle Time (min)": [8, 25, 32, 27, 0],

    "Idle Time (min)": [2, 3, 12, 5, 1],

    "Material (tonnes)": [0, 35, 30, 38, 0],

    "Load (kg)": [None, 12500, None, 13200, None],

    "RFID": ["-", "T001", "T002", "T003", "-"],

    "Location": [
        "Loading Point",
        "Haul Road",
        "Crusher Queue",
        "Haul Road",
        "Crusher Point"
    ],

    "Event": [
        "Loading",
        "Hauling",
        "Waiting",
        "Hauling",
        "Crushing"
    ],

    "Loading Point": [
        "Detected", "Clear", "Clear", "Clear", "Clear"
    ],

    "Crusher Point": [
        "Clear", "Clear", "Detected", "Clear", "Detected"
    ]
})


# ==========================================
# DATA SOURCE SELECTION
# ==========================================

df = None
mode_label = ""

if source == "Demo Simulation":

    df = demo.copy()
    mode_label = "DEMO SIMULATION — SAMPLE DATA ONLY"

elif source == "Upload Sensor CSV":

    uploaded = st.file_uploader(
        "Upload sensor readings CSV",
        type=["csv"]
    )

    if uploaded is not None:

        try:
            df = pd.read_csv(uploaded)

            required = ["Equipment", "Type", "Status"]

            missing = [
                col for col in required
                if col not in df.columns
            ]

            if missing:
                st.error(
                    "Missing required columns: "
                    + ", ".join(missing)
                )
                st.stop()

            mode_label = "IMPORTED SENSOR DATA"

        except Exception as e:
            st.error(f"Unable to read CSV: {e}")
            st.stop()

    else:
        mode_label = "WAITING FOR CSV DATA"

else:

    mode_label = "LIVE SENSOR MODE — WAITING FOR ESP32"


# ==========================================
# LIVE MODE: WAIT FOR ACTUAL DATA
# ==========================================

if df is None:

    st.markdown(
        f'<div class="muted">DATA MODE: <b>{mode_label}</b> '
        f'| {datetime.now().strftime("%d %b %Y, %H:%M:%S")}</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="waitbox">

        <h3>⏳ Waiting for Actual Sensor Readings</h3>

        <p>
        No live readings have been received yet.
        The dashboard will not display demo values as actual readings.
        </p>

        <span class="pill amber">ESP32: NOT CONNECTED</span>
        <span class="pill amber">RFID: WAITING</span>
        <span class="pill amber">LOAD CELL: WAITING</span>
        <span class="pill amber">IR SENSORS: WAITING</span>

        <br><br>

        <p>
        Once the ESP32 and sensors are connected and actual
        readings are received, the monitoring system and
        decision-support features will become available.
        </p>

    </div>
    """, unsafe_allow_html=True)

    # Empty KPIs — no fabricated readings

    columns = st.columns(5)

    for col, label in zip(
        columns,
        [
            "Equipment",
            "Material Hauled",
            "Average Idle",
            "Waiting Trucks",
            "Latest Load"
        ]
    ):

        col.markdown(
            f"""
            <div class="kpi">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">—</div>
                <div class="kpi-note">No sensor data received</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================
# ACTUAL OR DEMO DATA AVAILABLE
# ==========================================

else:

    defaults = {
        "Cycle Time (min)": 0,
        "Idle Time (min)": 0,
        "Material (tonnes)": 0,
        "Load (kg)": None,
        "RFID": "Not detected",
        "Location": "Unknown",
        "Event": "No event",
        "Loading Point": "No signal",
        "Crusher Point": "No signal"
    }

    for col, value in defaults.items():

        if col not in df.columns:
            df[col] = value

    for col in [
        "Cycle Time (min)",
        "Idle Time (min)",
        "Material (tonnes)",
        "Load (kg)"
    ]:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    for col in ["Equipment", "Type", "Status"]:

        df[col] = df[col].fillna("Unknown").astype(str)

    trucks = df[
        df["Type"].str.contains(
            "truck",
            case=False,
            na=False
        )
    ]

    waiting = int(
        trucks["Status"]
        .str.lower()
        .str.contains("wait|queue")
        .sum()
    )

    average_idle = float(
        df["Idle Time (min)"].fillna(0).mean()
    )

    material_hauled = float(
        trucks["Material (tonnes)"].fillna(0).sum()
    )

    loads = df["Load (kg)"].dropna()

    latest_load = (
        float(loads.iloc[-1])
        if not loads.empty
        else None
    )

    st.markdown(
        f'<div class="muted">DATA MODE: <b>{mode_label}</b> '
        f'| {datetime.now().strftime("%d %b %Y, %H:%M:%S")}</div>',
        unsafe_allow_html=True
    )

    # ======================================
    # KPI SECTION
    # ======================================

    kpis = st.columns(5)

    values = [
        (
            "Equipment",
            str(df["Equipment"].nunique()),
            "Assets in received data"
        ),
        (
            "Material Hauled",
            f"{material_hauled:.1f} T",
            "Truck-reported total"
        ),
        (
            "Average Idle",
            f"{average_idle:.1f} min",
            "Across listed equipment"
        ),
        (
            "Waiting Trucks",
            str(waiting),
            "Queue status"
        ),
        (
            "Latest Load",
            f"{latest_load:,.0f} kg"
            if latest_load is not None else "—",
            "Load cell reading"
        )
    ]

    for col, (label, value, note) in zip(kpis, values):

        col.markdown(
            f"""
            <div class="kpi">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-note">{note}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================
# ANIMATED MINE SITE
# ==========================================

st.markdown("""
<div class="panel">
    <h3>🚛 Mine Haulage Route — Forward Moving Dumpers</h3>
    <div class="muted">
        Illustrative animation only.
        Actual vehicle tracking requires GPS or checkpoint readings.
    </div>
</div>
""", unsafe_allow_html=True)

truck_svg = dumper_svg()

st.markdown(
    f"""
    <div class="route">

        <div class="route-label" style="left:2%;top:8%">
            🚜 EXCAVATOR / LOADING
        </div>

        <div class="route-label" style="left:43%;top:8%">
            HAUL ROAD
        </div>

        <div class="route-label" style="right:2%;top:8%">
            🏭 CRUSHER / PLANT
        </div>

        <div class="route-label" style="left:8%;bottom:7%">
            RFID + LOAD CELL
        </div>

        <div class="route-label" style="right:8%;bottom:7%">
            IR DETECTION
        </div>

        <div class="road"></div>

        <div class="dumper">{truck_svg}</div>
        <div class="dumper second">{truck_svg}</div>
        <div class="dumper third">{truck_svg}</div>

        <div style="
            position:absolute;
            left:3%;
            top:46%;
            font-size:35px;
            z-index:2;">
            🚜
        </div>

        <div style="
            position:absolute;
            right:3%;
            top:43%;
            font-size:38px;
            z-index:2;">
            🏭
        </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# SENSOR CONNECTION STATUS
# ==========================================

if df is None:

    st.markdown("""
    <div class="panel">
        <h3>📡 Hardware Connection Status</h3>
    </div>
    """, unsafe_allow_html=True)

    sensors = st.columns(4)

    hardware = [
        ("ESP32", "USB connection pending"),
        ("RFID Reader", "Truck identification pending"),
        ("Load Cell + HX711", "Payload measurement pending"),
        ("IR / Proximity", "Checkpoint detection pending")
    ]

    for col, (name, description) in zip(sensors, hardware):

        col.markdown(
            f"""
            <div class="sensor">
                <strong>◉ {name}</strong>
                <span>{description}</span>
                <br><br>
                <span class="pill amber">WAITING</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Decision support must remain inactive

    st.markdown("""
    <div class="panel">
        <h3>🧠 Decision Support System</h3>

        <div class="waitbox">

            Decision Support is currently on standby.

            <br><br>

            It will analyse:

            <ul>
                <li>Truck waiting and queue time</li>
                <li>Loading-point performance</li>
                <li>Crusher-point availability</li>
                <li>Payload and material movement</li>
                <li>Equipment idle time and utilization</li>
            </ul>

            <b>
            No recommendations will be generated
            until valid sensor data is received.
            </b>

        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# DATA AVAILABLE: MONITORING + DECISION SUPPORT
# ==========================================

else:

    st.markdown("""
    <div class="panel">
        <h3>📡 Received Sensor & Equipment Data</h3>
    </div>
    """, unsafe_allow_html=True)

    sensor_cols = st.columns(4)

    hardware = [
        ("ESP32", "Gateway data imported"),
        ("RFID Reader", "Identification data"),
        ("Load Cell + HX711", "Payload data"),
        ("IR / Proximity", "Checkpoint data")
    ]

    for col, (name, description) in zip(sensor_cols, hardware):

        col.markdown(
            f"""
            <div class="sensor">
                <strong>◉ {name}</strong>
                <span>{description}</span>
                <br><br>
                <span class="pill green">DATA AVAILABLE</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    # EQUIPMENT TABLE

    st.markdown("""
    <div class="panel">
        <h3>🚦 Equipment Monitoring</h3>
    </div>
    """, unsafe_allow_html=True)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # CHARTS

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 📊 Equipment Status")

        status = df["Status"].value_counts().reset_index()
        status.columns = ["Status", "Count"]

        fig1 = px.pie(
            status,
            names="Status",
            values="Count",
            hole=0.55
        )

        fig1.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#dbeafe"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with col2:

        st.markdown("### ⏱️ Equipment Idle Time")

        fig2 = px.bar(
            df,
            x="Equipment",
            y="Idle Time (min)",
            color="Type"
        )

        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#dbeafe"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    # ======================================
    # DECISION SUPPORT
    # ======================================

    st.markdown("""
    <div class="panel">
        <h3>🧠 Production-Loss Root Cause & Decision Support</h3>
        <div class="muted">
            Rule-based prototype analysis using the received dataset.
        </div>
    </div>
    """, unsafe_allow_html=True)

    if waiting > 0:

        st.markdown(
            f"""
            <div class="alertbox">
                <h4>⚠️ Potential Congestion Detected</h4>

                {waiting} truck(s) show waiting or queue status
                in the received data.

                <br><br>

                Review crusher availability and dispatch balance.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("""
        <div class="goodbox">
            <h4>✓ Suggested Action</h4>

            Review the crusher queue and consider adjusting
            the dispatch sequence after confirming crusher
            operating status.
        </div>
        """, unsafe_allow_html=True)

    elif average_idle > 5:

        st.markdown("""
        <div class="alertbox">
            <h4>⚠️ High Idle-Time Indicator</h4>

            Received data shows elevated average idle time.
            Review equipment allocation and delay events.
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="goodbox">
            <h4>✓ No Major Warning in Received Data</h4>

            Continue monitoring cycle time, payload and
            checkpoint events.
        </div>
        """, unsafe_allow_html=True)

    # DOWNLOAD DATA

    with st.expander("View and download received data"):

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download CSV",
            df.to_csv(index=False).encode("utf-8"),
            file_name="mining_fleet_data.csv",
            mime="text/csv"
        )


# ==========================================
# SYSTEM FLOW
# ==========================================

st.markdown("""
<div class="panel">
    <h3>🔄 Planned Hardware Integration</h3>
</div>
""", unsafe_allow_html=True)

flow = st.columns(5)

steps = [
    ("① Sensors", "RFID • IR • Load Cell"),
    ("② ESP32", "Read and timestamp"),
    ("③ USB Serial", "Laptop Python gateway"),
    ("④ Data Processing", "Validate actual events"),
    ("⑤ Dashboard", "Insights + Decisions")
]

for col, (title, description) in zip(flow, steps):

    col.markdown(
        f"""
        <div class="flowstep">
            {title}
            <br>
            <span class="muted">{description}</span>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div style="
    text-align:center;
    color:#7396ad;
    font-size:11px;
    padding:20px;">

    Mining Operations Intelligence |
    Streamlit Prototype |
    Actual Sensor Integration Pending

</div>
""", unsafe_allow_html=True)
