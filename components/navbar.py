"""
Navbar component untuk PiringGiziku
"""
import streamlit as st


def render_navbar():
    """Render navbar di bagian atas halaman"""
    st.markdown("""
    <div class="navbar">
        <div class="logo">
            <span class="logo-icon">🥗</span>
            <span class="logo-text">PiringGiziku</span>
        </div>
    </div>
    """, unsafe_allow_html=True)