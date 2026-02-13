import streamlit as st
import pandas as pd
import numpy as np
import time
import plotly.graph_objects as go
import pydeck as pdk
from datetime import datetime
import pytz

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="ResiliNet: 6G Social Protocol",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- 2. ELITE CSS & THEME ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800;900&display=swap');
    
    .stApp { background-color: #000000; color: #E0E0E0; font-family: 'Montserrat', sans-serif; }
    
    /* LOGO & INTRO */
    .logo-text {
        font-family: 'Montserrat', sans-serif;
        font-size: 6em;
        font-weight: 900;
        letter-spacing: -2px;
        background: linear-gradient(to right, #FFFFFF, #9D00FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        position: fixed;
        top: 50%; left: 50%; transform: translate(-50%, -50%);
        z-index: 9998;
        animation: fadeOutLogo 4s forwards;
        text-shadow: 0 0 50px rgba(157, 0, 255, 0.5);
        pointer-events: none;
    }
    @keyframes sliceReveal {
        0% { clip-path: polygon(0 0, 100% 0, 100% 100%, 0% 100%); background: #1a0033; z-index: 9999; position: fixed; top: 0; left: 0; width: 100%; height: 100%; }
        40% { clip-path: polygon(0 0, 100% 0, 100% 48%, 0 52%); background: #9D00FF; }
        60% { clip-path: polygon(0 0, 100% 0, 100% 0%, 0 0%); opacity: 1; z-index: 9999; }
        100% { opacity: 0; z-index: -1; display: none; }
    }
    @keyframes fadeOutLogo {
        0% { opacity: 0; transform: translate(-50%, -50%) scale(0.9); }
        20% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
        80% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
        100% { opacity: 0; transform: translate(-50%, -50%) scale(1.1); display: none; }
    }
    .flash-intro { animation: sliceReveal 2.8s cubic-bezier(0.85, 0, 0.15, 1) forwards; }

    /* UI ELEMENTS */
    .stButton>button {
        background: linear-gradient(135deg, #6a00ff 0%, #9D00FF 100%);
        color: white; border: none; border-radius: 50px;
        padding: 15px 30px; font-weight: 700; text-transform: uppercase;
        box-shadow: 0 4px 15px rgba(106, 0, 255, 0.4);
    }
    .glass-panel {
        background: rgba(10, 10, 10, 0.8);
        border: 2px solid rgba(157, 0, 255, 0.2);
        backdrop-filter: blur(20px); border-radius: 25px;
        padding: 30px; box-shadow: 0 10px 40px rgba(0, 0, 0, 0.8);
    }
    
    /* CUSTOM THICK SLIDER DESIGN */
    div[data-baseweb="slider"] > div > div {
        height: 16px !important; /* Thick Track */
        border-radius: 10px !important;
        background: #222 !important;
    }
    div[data-baseweb="slider"] > div > div > div {
        background: #9D00FF !important; /* Purple Fill */
        border-radius: 10px !important;
    }
    div[data-baseweb="slider"] div[role="slider"] {
        background-color: #fff !important;
        border: 4px solid #9D00FF !important;
        box-shadow: 0 0 10px #9D00FF;
        height: 28px !important;
        width: 28px !important;
        top: -7px !important; /* Embed inside track */
    }
    
    </style>
    
    <div class="flash-intro"></div>
    <div class="logo-text">RESILINET</div>
    """, unsafe_allow_html=True)

# --- 3. GLOBAL STATE ---
if "page" not in st.session_state: st.session_state.page = "manual"
if "wallet_balance" not in st.session_state: st.session_state.wallet_balance = 1250.00 
if "manual_optimized" not in st.session_state: st.session_state.manual_optimized = False
if "staked_amount" not in st.session_state: st.session_state.staked_amount = 500.00

# --- 4. MAP HELPER ---
def render_3d_map(status):
    # Colors: Magenta (Crit), Neon Purple (Opt), Blue (Stable)
    if status == "CRITICAL FAILURE":
        h_color = [255, 0, 255, 200] # Magenta/Hot Pink (No Red)
        arc_color = [255, 0, 255]
    elif status == "OPTIMIZED":
        h_color = [157, 0, 255, 200] # Neon Purple
        arc_color = [157, 0, 255]
    else:
        h_color = [80, 80, 255, 200] # Blue
        arc_color = [100, 100, 100]

    # VIT VELLORE COORDINATES (Fixed Center)
    VIT_LOCATIONS = [
        {"name": "🏥 HEALTH CENTRE", "lat": 12.9725, "lon": 79.1595, "color": h_color, "height": 400, "radius": 70},
        {"name": "🎓 SJT ACADEMIC", "lat": 12.9718, "lon": 79.1588, "color": [60, 60, 80, 200], "height": 200, "radius": 60},
        {"name": "🏢 TECH TOWER", "lat": 12.9735, "lon": 79.1575, "color": [60, 60, 80, 200], "height": 250, "radius": 60},
        {"name": "🏠 MEN'S HOSTEL", "lat": 12.9695, "lon": 79.1560, "color": [255, 0, 255, 150], "height": 150, "radius": 80}
    ]
    map_data = pd.DataFrame(VIT_LOCATIONS)

    layer_col = pdk.Layer(
        "ColumnLayer", map_data, get_position=["lon", "lat"], get_elevation="height",
        elevation_scale=1, radius=50, get_fill_color="color", pickable=True, auto_highlight=True, extruded=True,
    )
    
    arc_data = [{"source": [79.1560, 12.9695], "target": [79.1595, 12.9725]}]
    layer_arc = pdk.Layer(
        "ArcLayer", arc_data, get_source_position="source", get_target_position="target",
        get_width=10, get_source_color=[157, 0, 255], get_target_color=arc_color, get_tilt=15,
    )

    view_state = pdk.ViewState(latitude=12.9715, longitude=79.1580, zoom=14.5, pitch=60, bearing=20)
    st.pydeck_chart(pdk.Deck(layers=[layer_col, layer_arc], initial_view_state=view_state, tooltip={"text": "{name}"}))

# --- 5. NAVIGATION ---
c1, c2, c3 = st.columns([1, 3, 1])
with c2:
    col_nav1, col_nav2 = st.columns(2)
    with col_nav1:
        if st.button("🎛️ SIMULATION MODE", use_container_width=True, type="primary" if st.session_state.page == "manual" else "secondary"):
            st.session_state.page = "manual"
            st.rerun()
    with col_nav2:
        if st.button("🤖 LIVE AI GUARDIAN", use_container_width=True, type="primary" if st.session_state.page == "live" else "secondary"):
            st.session_state.page = "live"
            st.rerun()
st.markdown("<br>", unsafe_allow_html=True)

# ==============================================================================
# MODE 1: MANUAL SIMULATION
# ==============================================================================
if st.session_state.page == "manual":
    st.title("🎛️ MANUAL CONTROL CENTER")
    
    col_ctrl, col_vis = st.columns([1, 2], gap="large")

    with col_ctrl:
        # WALLET
        st.markdown(f"""
        <div class="glass-panel">
            <h5 style="margin:0; color:#b0b0b0;">NODE WALLET</h5>
            <h1 style="margin:10px 0; color:#9D00FF; font-size:3em;">{st.session_state.wallet_balance:,.0f}</h1>
            <p style="font-size:0.8em; color:#fff;">RNET TOKENS (CONNECTED)</p>
        </div><br>
        """, unsafe_allow_html=True)
        
        # CONTROLS
        st.markdown("### 🚦 TRAFFIC INJECTION")
        ent_load = st.slider("GAMING LOAD", 0, 100, 45)
        crit_load = st.slider("HOSPITAL LOAD", 0, 100, 20)
        
        # CALCULATION
        raw_load = ent_load + crit_load
        if st.session_state.manual_optimized:
            eff_load = (ent_load * 0.4) + crit_load
            status = "OPTIMIZED"
            latency = int(12 + (eff_load * 0.3))
            color = "#9D00FF" # Purple
        else:
            eff_load = raw_load
            if eff_load > 85:
                status = "CRITICAL FAILURE"
                latency = int(150 + (eff_load * 2.5))
                color = "#FF00FF" # Hot Pink / Magenta (No Red)
            else:
                status = "STABLE"
                latency = int(20 + (eff_load * 0.2))
                color = "#444"

        st.markdown(f"""
        <div style="background:{color}; padding:15px; border-radius:15px; text-align:center; margin-top:20px;">
            <h2 style="margin:0; color:white;">{status}</h2>
        </div><br>
        """, unsafe_allow_html=True)
        
        if status == "CRITICAL FAILURE" and not st.session_state.manual_optimized:
            if st.button("⚡ EXECUTE SOCIAL SLICE", type="primary", use_container_width=True):
                with st.spinner("AI NEGOTIATING YIELD..."):
                    time.sleep(1)
                st.session_state.manual_optimized = True
                st.session_state.wallet_balance += 50
                st.rerun()
        
        if st.session_state.manual_optimized:
            if st.button("🔄 RESET SCENARIO", use_container_width=True):
                st.session_state.manual_optimized = False
                st.rerun()

    with col_vis:
        st.markdown("### 📍 DIGITAL TWIN (LIVE 3D)")
        render_3d_map(status)
        
        st.markdown("<br>### 📦 DEEP PACKET INSPECTION", unsafe_allow_html=True)
        dpi_df = pd.DataFrame({
            'PROTOCOL': ['UDP (VIDEO)', 'TCP (WEB)', 'DICOM (MED)', 'SYSTEM'],
            'BANDWIDTH': [f"{(ent_load * 0.4 if st.session_state.manual_optimized else ent_load) * 8} Mbps", f"{ent_load * 1.5} Mbps", f"{crit_load * 40} Mbps", "120 Mbps"],
            'PRIORITY': ['LOW', 'MEDIUM', 'CRITICAL', 'HIGH']
        })
        st.dataframe(dpi_df, use_container_width=True, hide_index=True)

# ==============================================================================
# MODE 2: LIVE AI GUARDIAN
# ==============================================================================
elif st.session_state.page == "live":
    st.title("🤖 AUTONOMOUS AI GUARDIAN")
    
    ist = pytz.timezone('Asia/Kolkata')
    now = datetime.now(ist)
    current_hour = now.hour
    
    live_load = 30 + (max(0, 100 - abs(current_hour - 10) * 15)) + (max(0, 100 - abs(current_hour - 20) * 10)) + 15

    if live_load > 85:
        ai_status = "AI ACTIVE"
        live_latency = int(15 + (live_load * 0.4))
        pkt_loss = "0.01%" 
    else:
        ai_status = "MONITORING"
        live_latency = int(20 + (live_load * 0.2))
        pkt_loss = "0.00%"

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("SYSTEM CLOCK", now.strftime('%H:%M:%S'))
    m2.metric("AI STATUS", ai_status)
    m3.metric("LATENCY", f"{live_latency} ms")
    m4.metric("PACKET LOSS", pkt_loss)
    
    st.markdown("---")
    
    c_left, c_right = st.columns([2, 1], gap="large")
    
    with c_left:
        st.markdown("### 📈 PREDICTIVE TRAFFIC")
        hours = list(range(24))
        y_vals = [30 + (max(0, 100 - abs(h - 10) * 15)) + (max(0, 100 - abs(h - 20) * 10)) for h in hours]
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=hours, y=y_vals, fill='tozeroy', line=dict(color='#9D00FF', width=4), name='Traffic'))
        fig.add_trace(go.Scatter(x=[current_hour], y=[live_load], mode='markers', marker=dict(color='white', size=15), name='NOW'))
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(family="Montserrat", color='white'), height=250, margin=dict(l=0,r=0,t=0,b=0))
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### 📍 LIVE REGION STATUS")
        render_3d_map("CRITICAL FAILURE" if live_load > 85 else "STABLE")

    with c_right:
        st.markdown(f"""
        <div class="glass-panel">
            <h3 style="margin:0; color:#fff;">DEFI LIQUIDITY</h3>
            <h1 style="color:#9D00FF; margin:10px 0; font-size:3em;">{st.session_state.staked_amount:,.0f}</h1>
            <p style="font-weight:700;">RNET STAKED (APY: 12%)</p>
            <hr style="border-color: #333;">
            <p style="color:#888;">WALLET BALANCE: {st.session_state.wallet_balance:,.2f}</p>
        </div><br>
        """, unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["📥 STAKE", "📤 WITHDRAW"])
        with tab1:
            val = st.number_input("AMOUNT", 0.0, 1000.0, step=50.0, key="live_stake")
            if st.button("CONFIRM STAKE", use_container_width=True):
                st.session_state.wallet_balance -= val
                st.session_state.staked_amount += val
                st.rerun()
        with tab2:
            val2 = st.number_input("AMOUNT", 0.0, st.session_state.staked_amount, step=50.0, key="live_unstake")
            if st.button("CONFIRM WITHDRAW", use_container_width=True):
                st.session_state.wallet_balance += val2
                st.session_state.staked_amount -= val2
                st.rerun()
        
        st.markdown("<br>", unsafe_allow_html=True)
        if live_load > 85:
            st.error(f"⚠️ CONGESTION DETECTED")
            st.success(f"⚡ SMART CONTRACT EXECUTED")
        else:
            st.info(f"✅ NETWORK STABLE")