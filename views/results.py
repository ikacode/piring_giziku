"""
Halaman Hasil Deteksi
"""
import streamlit as st
from utils.session import set_page, reset_detection_state
from utils.rules import get_status_info_rule_based
from components.buttons import back_to_detection_button
from components.stats import render_detection_stats, render_status_box, render_food_group_list


def render_results():
    """Render halaman hasil deteksi"""
    
    back_to_detection_button(key="back_results_page")

    st.markdown("<h1 style='font-size: 32px; margin-top: 10px;'><i class='fas fa-check-circle' style='color: #2E7D32; margin-right: 10px;'></i>Hasil Deteksi</h1>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 0.9], gap="medium")

    with col1:
        st.markdown('<div class="hasil-image-container">', unsafe_allow_html=True)
        if st.session_state.detection_image is not None:
            st.image(st.session_state.detection_image, use_container_width=False)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        # Render food group list
        render_food_group_list(st.session_state.detected_groups, st.session_state.detection_stats)
        
        # Render detection statistics
        if st.session_state.detection_stats:
            render_detection_stats(st.session_state.detection_stats)

        # Render status box
        status_text, status_class, status_desc = get_status_info_rule_based(st.session_state.detected_groups)
        render_status_box(status_text, status_class, status_desc)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("↻ Deteksi Ulang", key="redetect_button", use_container_width=True):
            reset_detection_state()
            set_page("Deteksi Gizi")