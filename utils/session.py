"""
Session state management untuk PiringGiziku
"""
import streamlit as st


def initialize_session_state():
    """Inisialisasi semua session state variables"""
    
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "Beranda"

    if 'uploaded_image' not in st.session_state:
        st.session_state.uploaded_image = None

    if 'uploaded_filename' not in st.session_state:
        st.session_state.uploaded_filename = ""

    if 'detected_groups' not in st.session_state:
        st.session_state.detected_groups = None

    if 'detection_image' not in st.session_state:
        st.session_state.detection_image = None

    if 'detection_stats' not in st.session_state:
        st.session_state.detection_stats = None


def set_page(page):
    """Set current page dan trigger rerun"""
    st.session_state.current_page = page
    st.rerun()


def reset_detection_state():
    """Reset semua detection-related state"""
    st.session_state.uploaded_image = None
    st.session_state.uploaded_filename = ""
    st.session_state.detected_groups = None
    st.session_state.detection_image = None
    st.session_state.detection_stats = None