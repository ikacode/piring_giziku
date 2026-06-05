"""
PiringGiziku - Aplikasi Deteksi Menu Bergizi dengan YOLOv11 dan Rule-Based System
Author: Research Project
"""

import streamlit as st
from config.settings import PAGE_TITLE, PAGE_ICON, PAGE_LAYOUT, SIDEBAR_STATE
from components.styles import load_styles
from components.navbar import render_navbar
from utils.session import initialize_session_state
from views.home import render_home
from views.detection import render_detection
from views.results import render_results
from views.info import render_info

# ============ PAGE CONFIG ============
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=PAGE_LAYOUT,
    initial_sidebar_state=SIDEBAR_STATE
)

# ============ LOAD STYLES ============
load_styles()

# ============ INITIALIZE SESSION STATE ============
initialize_session_state()

# ============ RENDER NAVBAR ============
render_navbar()

# ============ PAGE ROUTING ============
if st.session_state.current_page == "Beranda":
    render_home()

elif st.session_state.current_page == "Deteksi Gizi":
    render_detection()

elif st.session_state.current_page == "Hasil Deteksi":
    render_results()

elif st.session_state.current_page == "Informasi Gizi":
    render_info()