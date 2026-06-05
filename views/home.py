"""
Halaman Beranda (Home Page)
"""
import streamlit as st
from PIL import Image
from utils.session import set_page
from components.cards import render_feature_cards
from config.settings import MAKANAN_SEHAT_IMAGE


def render_home():
    """Render halaman beranda"""
    
    col1, col2 = st.columns([1.1, 0.9], gap="large")
    
    with col1:
        st.markdown("""
        <div class="hero-text">
            <div class="welcome-text">Selamat Datang di PiringGiziku!</div>
            <h1>Deteksi Menu Makan Bergizi Gratis<br>& Cek Kelengkapan Isi Piringku</h1>
            <p>Unggah gambar menu MBG mu untuk mendeteksi kelompok pangan secara otomatis dan mengevaluasi kelengkapan sajian berdasarkan Pedoman Isi Piringku</p>
        </div>
        """, unsafe_allow_html=True)
        
        btn1, btn2 = st.columns([1, 1.2], gap="small")
        with btn1:
            if st.button("🔍 Mulai Deteksi", key="deteksi", use_container_width=True):
                set_page("Deteksi Gizi")
        with btn2:
            if st.button("📖 Lihat Informasi", key="info", use_container_width=True):
                set_page("Informasi Gizi")
        
        render_feature_cards()
    
    with col2:
        try:
            image = Image.open(MAKANAN_SEHAT_IMAGE)
            st.markdown('<div class="custom-image">', unsafe_allow_html=True)
            st.image(image, use_container_width=False)
            st.markdown('</div>', unsafe_allow_html=True)
        except:
            st.markdown(f"""
            <div style="display: flex; justify-content: center; align-items: center; height: 280px; background: #f5f5f5; border-radius: 16px;">
                <div style="text-align: center;">
                    <div style="font-size: 60px;"><i class="fas fa-image" style="color: #2E7D32;"></i></div>
                    <p style="color: #666;">{MAKANAN_SEHAT_IMAGE}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)