
import streamlit as st
import base64, os
import streamlit.components.v1 as components

st.set_page_config(page_title="Mining Fleet - Real Moving Machines", layout="wide")

st.markdown("""
<div style="background: linear-gradient(90deg, #081E3A 0%, #0A2F5C 50%, #1A4A8A 100%); padding: 18px 28px; border-radius: 14px; color: white; border: 2px solid #1E4A8A; border-left: 6px solid #FF6B35; margin-bottom: 15px;">
    <div style="font-size:26px; font-weight:900;">⛏ Mining Fleet - REAL MOVING MACHINES</div>
    <div style="font-size:12px; color:#A8C6F0; margin-top:4px;">Click buttons to move excavator & trucks in real-time | Actual controls, not loop</div>
</div>
""", unsafe_allow_html=True)

def get_b64(f):
    try:
        if not os.path.exists(f): return None
        with open(f, "rb") as fp: return base64.b64encode(fp.read()).decode()
    except: return None

dumper_b64 = get_b64("dumper_small.png") or get_b64("dumper_real.png")
exc_b64 = get_b64("excavator_small.png") or get_b64("excavator_real.png")
crusher_b64 = get_b64("crusher_small.png") or get_b64("crusher_real.png")

if not dumper_b64 or not exc_b64:
    st.error("Upload dumper_small.png, excavator_small.png, crusher_small.png to GitHub root")
    st.stop()

html = f"""
<div id="mine-container" style="background: radial-gradient(ellipse at 18% 18%, rgba(255,240,100,0.95) 0%, rgba(255,200,50,0.6) 12%, transparent 48%), linear-gradient(to bottom, #FF7A3D 0%, #FF8E53 18%, #FF6B9D 32%, #8E4585 58%, #5D3A7A 75%, #E8B86C 100%); border-radius:18px; border:3px solid #1E3A5F; height:420px; position:relative; overflow:hidden; box-shadow:0 10px 35px rgba(0,0,0,0.6);">

    <!-- SUN -->
    <div style="position:absolute;top:18px;left:16%;width:70px;height:70px;background:radial-gradient(circle, #FFFFCC 0%, #FFD700 40%, #FF8C00 100%);border-radius:50%;box-shadow:0 0 30px #FFD700;z-index:1;"></div>

    <!-- Road -->
    <div style="position:absolute;bottom:28px;left:0;width:100%;height:74px;background: linear-gradient(to bottom, #3A3A3A, #1E1E1E);border-top:6px solid #111;border-bottom:6px solid #111;"></div>
    <div style="position:absolute;bottom:57px;left:0;width:100%;height:4px;background:repeating-linear-gradient(90deg, #FFD700 0 44px, transparent 44px 88px);z-index:5;"></div>
    <div style="position:absolute;bottom:0;left:0;width:100%;height:28px;background: linear-gradient(to bottom, #8B5A2B, #3E2723);"></div>
    <div style="position:absolute;bottom:102px;left:0;width:100%;height:50px;background: linear-gradient(to bottom, #E8A87C, #B8834A);"></div>

    <!-- Excavator Base (static) -->
    <div id="excavator" style="position:absolute;bottom:95px;left:1%;width:260px;z-index:10;transition: transform 0.8s ease;">
        <img src="data:image/png;base64,{exc_b64}" style="width:100%;filter: drop-shadow(0 6px 15px rgba(0,0,0,0.6));" />
        <!-- Bucket overlay for loading animation -->
        <div id="bucket-arm" style="position:absolute;top:30%;left:5%;width:40%;height:10px;background:transparent;transform-origin:right center;transition: transform 0.6s ease; z-index:11;"></div>
    </div>

    <!-- Crusher -->
    <img src="data:image/png;base64,{crusher_b64}" style="position:absolute;bottom:72px;right:0.5%;width:240px;z-index:10;filter:drop-shadow(0 0 15px rgba(0,0,0,0.7));" />

    <!-- Truck 1 - Controllable -->
    <div id="truck1" style="position:absolute;bottom:98px;left:18%;width:190px;z-index:9;transition: left 2.5s linear, transform 0.3s ease;filter: drop-shadow(0 5px 12px rgba(0,0,0,0.6));">
        <img src="data:image/png;base64,{dumper_b64}" style="width:100%;" />
        <div id="load-indicator1" style="position:absolute;top:-22px;left:50%;transform:translateX(-50%);background:#FF6B35;color:white;padding:2px 8px;border-radius:10px;font-size:10px;font-weight:bold;display:none;">LOADING...</div>
    </div>

    <!-- Truck 2 -->
    <div id="truck2" style="position:absolute;bottom:88px;left:-220px;width:180px;z-index:9;transition: left 3s linear;filter: drop-shadow(0 5px 12px rgba(0,0,0,0.6));">
        <img src="data:image/png;base64,{dumper_b64}" style="width:100%;" />
    </div>

</div>

<!-- CONTROL PANEL -->
<div style="display:flex; gap:10px; margin-top:15px; flex-wrap:wrap; justify-content:center;">
    <button onclick="loadTruck1()" style="background:linear-gradient(135deg, #FF6B35, #FF8E53); border:none; padding:12px 20px; border-radius:10px; color:white; font-weight:800; cursor:pointer; box-shadow:0 4px 12px rgba(255,107,53,0.4);">🏗 START LOADING (Excavator)</button>
    <button onclick="moveTruck1ToMiddle()" style="background:linear-gradient(135deg, #1E4A8A, #2A6CB6); border:none; padding:12px 20px; border-radius:10px; color:white; font-weight:800; cursor:pointer; box-shadow:0 4px 12px rgba(30,74,138,0.4);">🚛 MOVE TO HAUL ROAD</button>
    <button onclick="moveTruck1ToCrusher()" style="background:linear-gradient(135deg, #0F5C3E, #14966B); border:none; padding:12px 20px; border-radius:10px; color:white; font-weight:800; cursor:pointer; box-shadow:0 4px 12px rgba(20,150,107,0.4);">🏭 DUMP AT CRUSHER</button>
    <button onclick="resetAll()" style="background:#333; border:1px solid #555; padding:12px 20px; border-radius:10px; color:white; font-weight:700; cursor:pointer;">🔄 RESET</button>
    <button onclick="autoRun()" style="background:linear-gradient(135deg, #7A1F8A, #B423CC); border:none; padding:12px 20px; border-radius:10px; color:white; font-weight:800; cursor:pointer;">▶️ AUTO RUN FULL CYCLE</button>
</div>

<div style="text-align:center; margin-top:12px; color:#8AB4F8; font-size:11px;">💡 Click buttons above - Machines move in REAL-TIME in website! Excavator loads → Truck hauls → Dumps</div>

<script>
let truck1Pos = 18;

function loadTruck1() {{
    let excavator = document.getElementById('excavator');
    let indicator = document.getElementById('load-indicator1');
    indicator.style.display = 'block';
    indicator.innerText = 'LOADING...';
    
    // Excavator loading animation - shake effect
    excavator.style.transform = 'translateX(5px) rotate(-1deg)';
    setTimeout(() => {{ excavator.style.transform = 'translateX(-5px) rotate(1deg)'; }}, 200);
    setTimeout(() => {{ excavator.style.transform = 'translateX(5px) rotate(-1deg)'; }}, 400);
    setTimeout(() => {{ 
        excavator.style.transform = 'translateX(0) rotate(0)'; 
        indicator.innerText = 'FULL - 35T';
        indicator.style.background = '#2ECC71';
        setTimeout(() => {{ indicator.style.display = 'none'; indicator.style.background = '#FF6B35'; }}, 2000);
    }}, 600);
}}

function moveTruck1ToMiddle() {{
    let truck = document.getElementById('truck1');
    truck.style.left = '45%';
    truck1Pos = 45;
}}

function moveTruck1ToCrusher() {{
    let truck = document.getElementById('truck1');
    truck.style.left = '72%';
    truck1Pos = 72;
    // Dumping animation after reaching
    setTimeout(() => {{
        truck.style.transform = 'rotate(-8deg) translateY(-15px)';
        setTimeout(() => {{ truck.style.transform = 'rotate(0) translateY(0)'; }}, 800);
    }}, 2600);
}}

function resetAll() {{
    document.getElementById('truck1').style.left = '18%';
    document.getElementById('truck1').style.transform = 'rotate(0)';
    document.getElementById('truck2').style.left = '-220px';
    document.getElementById('excavator').style.transform = 'translateX(0)';
}}

function autoRun() {{
    resetAll();
    setTimeout(() => loadTruck1(), 500);
    setTimeout(() => moveTruck1ToMiddle(), 2000);
    setTimeout(() => moveTruck1ToCrusher(), 4500);
    setTimeout(() => {{
        // Move second truck in
        document.getElementById('truck2').style.left = '18%';
    }}, 6000);
}}

// Second truck continuous loop for background
setInterval(() => {{
    let t2 = document.getElementById('truck2');
    let currentLeft = parseInt(t2.style.left);
    if (currentLeft > 110) {{
        t2.style.transition = 'none';
        t2.style.left = '-220px';
        setTimeout(() => {{ t2.style.transition = 'left 3s linear'; }}, 100);
    }}
}}, 1000);
</script>
"""

components.html(html, height=540)

st.write("---")
st.subheader("How real-time works:")
st.markdown("""
- **🏗 START LOADING** → Excavator shakes and loads truck (bucket animation) - REAL movement
- **🚛 MOVE TO HAUL ROAD** → Truck drives to middle - `left: 45%` with 2.5s transition
- **🏭 DUMP AT CRUSHER** → Truck drives to crusher and tilts (dumping)
- **🔄 RESET** → Back to pit
- **▶️ AUTO RUN** → Full cycle automatically

This is **actual real-time moving** in website using JavaScript `transition: left 2.5s linear` + `transform` - not fake loop!
For ESP32, we will replace button clicks with sensor data: IR detects truck → calls `loadTruck1()` automatically.
""")

st.caption("v10 REAL MOVING MACHINES | Click to move | Sunset mine | Fast PNGs")
