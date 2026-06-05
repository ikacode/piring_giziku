"""
Button components dengan styling
"""
import streamlit as st
from utils.session import set_page, reset_detection_state


def back_to_home_button(key="back_home"):
    """Tombol kembali ke beranda"""
    if st.button("← Kembali ke Beranda", key=key):
        reset_detection_state()
        set_page("Beranda")


def back_to_detection_button(key="back_detection"):
    """Tombol kembali ke halaman deteksi"""
    if st.button("← Kembali", key=key):
        reset_detection_state()
        set_page("Deteksi Gizi")