import streamlit as st

st.set_page_config(layout="wide", page_title="Mine Dashboard")

st.markdown("""
<style>
.haul-road {
    background: linear-gradient(to bottom, #FF6B35 0%, #FF8E53 20%, #FE6B8B 40%, #8E2DE2 70%, #4A00E0 100%);
    height: 340px;
    position: relative;
    overflow: hidden;
    border-radius: 16px;
}
.road-surface {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 80px;
    background: #5D2E0F;
    border-top: 4px dashed #FFD700;
    z-index: 2;
}
.dumper-track {
    position: absolute;
    bottom: 20px;
    width: 130px;
    animation: moveDumper 9s linear infinite;
    z-index: 6;
}
@keyframes moveDumper {
    0% { left: -150px; }
    45% { left: 42%; }
    55% { left: 42%; }
    100% { left: 110%; }
}
.excavator-base {
    position: absolute;
    bottom: 25px;
    left: 48%;
    width: 220px;
    height: 200px;
    z-index: 10;
}
.excavator-body {
    width: 150px;
    position: absolute;
    bottom: 0;
    left: 0;
    z-index: 2;
}
.excavator-arm-anim {
    position: absolute;
    bottom: 55px;
    left: 70px;
    width: 165px;
    transform-origin: 15% 50%;
    animation: digLoad 3.5s ease-in-out infinite;
    z-index: 3;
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
}
@keyframes dustPuff {
    0%, 50% { opacity: 0; transform: scale(0.3); }
    66% { opacity: 0.9; transform: scale(1.6); }
    85% { opacity: 0; transform: scale(2.8) translateY(-25px); }
    100% { opacity: 0; }
}
</style>

<div class="haul-road">
    <div class="road-surface"></div>
    <div class="dumper-track">
        <img src="dumper_small.png" style="width:100%;" />
    </div>
    <div class="excavator-base">
        <img src="excavator_small.png" class="excavator-body" />
        <img src="excavator_arm_small.png" class="excavator-arm-anim" />
        <div class="dust-puff"></div>
    </div>
</div>
""", unsafe_allow_html=True)

st.success("✅ Bucket animation active - Excavator loading!")

