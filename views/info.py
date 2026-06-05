"""
Halaman Informasi Gizi
"""
import streamlit as st
from PIL import Image
from utils.session import set_page
from components.buttons import back_to_home_button
from components.cards import render_nutrition_cards
from config.settings import ISI_PIRINGKU_IMAGE


def render_info():
    """Render halaman informasi gizi"""
    
    back_to_home_button(key="back_info_page")
    
    st.markdown("<h1 style='font-size: 32px; margin-top: 20px;'><i class='fas fa-book-open' style='color: #1B5E20; margin-right: 10px;'></i>Informasi Gizi</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 16px; margin-bottom: 20px;'>Panduan lengkap gizi seimbang untuk gaya hidup sehat</p>", unsafe_allow_html=True)
    
    st.markdown('<div class="info-gizi-container">', unsafe_allow_html=True)
    
    col_piring, col_info = st.columns([0.4, 0.6])
    
    with col_piring:
        try:
            piring_image = Image.open(ISI_PIRINGKU_IMAGE)
            st.image(piring_image, use_container_width=True)
        except:
            st.markdown(f"""
            <div style="display: flex; justify-content: center; align-items: center; height: 350px; background: #f5f5f5; border-radius: 10px;">
                <div style="text-align: center;">
                    <div style="font-size: 60px;"><i class="fas fa-image" style="color: #2E7D32;"></i></div>
                    <p style="color: #666;">{ISI_PIRINGKU_IMAGE}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    with col_info:
        st.markdown("""
        <div class="info-details">
            <div class="info-section">
                <div class="info-section-title"><i class="fas fa-plate-wheat"></i>Isi Piringku</div>
                <div class="info-item">
                    <div class="info-item-icon">🍚</div>
                    <span><strong>Makanan Pokok (⅔ dari ½ piring)</strong><br/>Sumber energi utama tubuh untuk mendukung aktivitas sehari-hari.</span>
                </div>
                <div class="info-item">
                    <div class="info-item-icon">🍗</div>
                    <span><strong>Lauk Pauk (⅓ dari ½ piring)</strong><br/>Sumber protein untuk pertumbuhan, perbaikan jaringan, dan menjaga fungsi tubuh.</span>
                </div>
                <div class="info-item">
                    <div class="info-item-icon">🥬</div>
                    <span><strong>Sayuran (⅔ dari ½ piring)</strong><br/>Sumber vitamin, mineral, dan serat yang membantu menjaga kesehatan serta melancarkan pencernaan.</span>
                </div>
                <div class="info-item">
                    <div class="info-item-icon">🍎</div>
                    <span><strong>Buah-buahan (⅓ dari ½ piring)</strong><br/>Sumber vitamin dan antioksidan yang membantu menjaga daya tahan tubuh.</span>
                </div>
            </div>
            
            <div class="info-section">
                <div class="info-section-title"><i class="fas fa-droplet"></i>Kebutuhan Harian</div>
                <div class="info-item">
                    <div class="info-item-icon">💧</div>
                    <span><strong>Air:</strong> 8 gelas/hari</span>
                </div>
                <div class="info-item">
                    <div class="info-item-icon">🥗</div>
                    <span><strong>Serat:</strong> 25-30 gram/hari</span>
                </div>
                <div class="info-item">
                    <div class="info-item-icon">🏃</div>
                    <span><strong>Aktivitas:</strong> 30 menit/hari</span>
                </div>
            </div>
            
            <div class="info-tips">
                <i class="fas fa-lightbulb" style="color: #2E7D32; margin-right: 8px;"></i>
                <strong>Tip Gizi Seimbang:</strong> Variasikan jenis makanan dari setiap kelompok pangan untuk mendapatkan nutrisi yang lengkap.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    render_nutrition_cards()
    
    st.markdown("""
    <div class="tips-detail-box">
        <div class="tips-detail-text">
            <i class="fas fa-info-circle" style="color: #2E7D32; font-size: 18px;"></i>
            <span>Panduan lebih lengkap mengenai gizi seimbang lihat disini</span>
        </div>
        <a href="https://drive.google.com/file/d/1ypEFToTGQPiX13tJCIeedCdLdwD1xqp0/view?usp=sharing" target="_blank" class="tips-detail-link">
            📄 Lihat PDF
        </a>
    </div>
    """, unsafe_allow_html=True)