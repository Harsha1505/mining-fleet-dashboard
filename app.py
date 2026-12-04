import streamlit as st

st.set_page_config(layout="wide", page_title="Mine Dashboard - Animated Excavator")

st.markdown('''
<style>
.haul-road {
    background: linear-gradient(to bottom, #FF6B35 0%, #FF8E53 15%, #FE6B8B 30%, #8E2DE2 55%, #4A00E0 100%);
    height: 320px;
    position: relative;
    overflow: hidden;
    border-radius: 16px;
    box-shadow: 0 0 30px rgba(255,107,53,0.5);
}
.haul-road::before {
    content: '';
    position: absolute;
    top: 25px; left: 60px;
    width: 75px; height: 75px;
    background: radial-gradient(circle, #FFD700 0%, #FF8C00 100%);
    border-radius: 50%;
    box-shadow: 0 0 50px #FFD700;
    z-index: 1;
}
.mine-mountain {
    position: absolute;
    bottom: 75px;
    width: 100%;
    height: 110px;
    background: linear-gradient(to top, #2C1810, transparent);
    clip-path: polygon(0% 100%, 15% 40%, 30% 60%, 45% 20%, 60% 50%, 80% 30%, 100% 70%, 100% 100%);
    opacity: 0.55;
    z-index: 1;
}
.road-surface {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 75px;
    background: linear-gradient(to bottom, #8B4513, #5D2E0F);
    border-top: 4px dashed #FFD700;
    z-index: 2;
}

/* Dumper moving */
.dumper-track {
    position: absolute;
    bottom: 20px;
    width: 130px;
    animation: moveDumper 9s linear infinite;
    z-index: 6;
}
@keyframes moveDumper {
    0% { left: -160px; }
    45% { left: 42%; } /* stop near excavator */
    55% { left: 42%; } /* loading pause */
    100% { left: 110%; }
}

/* Excavator container */
.excavator-base {
    position: absolute;
    bottom: 25px;
    left: 48%;
    width: 220px;
    height: 200px;
    z-index: 10;
}
.excavator-body {
    width: 160px;
    position: absolute;
    bottom: 0;
    left: 0;
    z-index: 2;
    filter: drop-shadow(0 5px 10px rgba(0,0,0,0.5));
}
.excavator-arm-anim {
    position: absolute;
    bottom: 55px;
    left: 75px;
    width: 170px;
    transform-origin: 15% 50%;
    animation: digLoad 3.5s ease-in-out infinite;
    z-index: 3;
    filter: drop-shadow(0 3px 6px rgba(0,0,0,0.4));
}
@keyframes digLoad {
    0% { transform: rotate(5deg) translateY(0px); }
    22% { transform: rotate(-28deg) translateY(18px); }
    42% { transform: rotate(-8deg) translateY(-18px); }
    62% { transform: rotate(18deg) translateY(-22px); }
    78% { transform: rotate(12deg) translateY(-10px); }
    100% { transform: rotate(5deg) translateY(0px); }
}

.dust-puff {
    position: absolute;
    bottom: 85px;
    left: 165px;
    width: 50px;
    height: 25px;
    background: radial-gradient(circle, rgba(255,220,120,0.9) 0%, transparent 70%);
    animation: dustPuff 3.5s ease-in-out infinite;
    opacity: 0;
    z-index: 4;
}
@keyframes dustPuff {
    0%, 50% { opacity: 0; transform: scale(0.3); }
    66% { opacity: 0.9; transform: scale(1.6); }
    85% { opacity: 0; transform: scale(2.8) translateY(-25px); }
    100% { opacity: 0; }
}

.loading-badge {
    position: absolute;
    top: 15px;
    left: 50%;
    transform: translateX(-50%);
    background: rgba(0,0,0,0.75);
    color: #FFD700;
    padding: 6px 18px;
    border-radius: 20px;
    font-weight: bold;
    font-size: 14px;
    z-index: 20;
    animation: blink 1.2s infinite;
    border: 1px solid #FFD700;
}
@keyframes blink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.6; }
}

/* Video support - if you use video later */
.excavator-video {
    position: absolute;
    bottom: 55px;
    left: 75px;
    width: 170px;
    border-radius: 8px;
    transform-origin: 15% 50%;
    animation: digLoad 3.5s ease-in-out infinite;
}
</style>

<div class="haul-road">
    <div class="mine-mountain"></div>
    <div class="loading-badge">⚡ EXCAVATOR LOADING - BUCKET MOVING ⚡</div>
    <div class="road-surface"></div>
    
    <div class="dumper-track">
        <img src="dumper_small.png" style="width:100%;" />
    </div>
    
    <div class="excavator-base">
        <img src="excavator_small.png" class="excavator-body" />
        <img src="excavator_arm.png" class="excavator-arm-anim" />
        <div class="dust-puff"></div>
    </div>
</div>
''', unsafe_allow_html=True)

st.success("✅ Bucket animation active - excavator arm up/down moving!")

col1, col2 = st.columns(2)
with col1:
    st.markdown("#### How to add VIDEO later (if you have mp4):")
    st.code('''<video autoplay loop muted playsinline class="excavator-video">
  <source src="excavator_loading.webm" type="video/webm">
  <source src="excavator_loading.mp4" type="video/mp4">
</video>''', language="html")
with col2:
    st.markdown("#### Current CSS Animation Logic")
    st.code('''@keyframes digLoad {
  0% -> 22% : DIG DOWN
  42% : LIFT UP
  62% : SWING TO DUMPER
  66% : DUST + DUMP
}''')

