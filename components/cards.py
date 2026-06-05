"""
Card components untuk berbagai UI elements
"""
import streamlit as st


def render_feature_cards():
    """Render feature cards di halaman beranda"""
    st.markdown("""
    <div class="section-title"><i class="fas fa-cogs" style="margin-right: 10px; color: #1B5E20;"></i>Cara Kerja Sistem</div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="features-container">
        <div class="feature-grid">
            <div class="feature-item">
                <div class="feature-icon"><i class="fas fa-cloud-arrow-up"></i></div>
                <div class="feature-title">1. Upload Gambar</div>
                <div class="feature-desc">Unggah foto menu MBG mu ke sistem</div>
            </div>
            <div class="feature-item">
                <div class="feature-icon"><i class="fas fa-brain"></i></div>
                <div class="feature-title">2. Deteksi Menu</div>
                <div class="feature-desc">YOLOv11 mengenali kelompok pangan</div>
            </div>
            <div class="feature-item">
                <div class="feature-icon"><i class="fas fa-list-check"></i></div>
                <div class="feature-title">3. Cek Kelengkapan</div>
                <div class="feature-desc">Sistem memvalidasi kelengkapan berdasarkan Isi Piringku</div>
            </div>
            <div class="feature-item">
                <div class="feature-icon"><i class="fas fa-chart-pie"></i></div>
                <div class="feature-title">4. Hasil Analisis</div>
                <div class="feature-desc">Tampilkan hasil deteksi dan analisis kelengkapan</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_nutrition_cards():
    """Render nutrition information cards"""
    st.markdown("""
    <div class="nutrition-cards-container">
        <div class="nutrition-card">
            <div class="card-icon"><i class="fas fa-person-hiking"></i></div>
            <div class="card-title">Aktivitas Fisik</div>
            <div class="card-description">Aktif bergerak minimal 30 menit setiap hari.</div>
        </div>
        <div class="nutrition-card">
            <div class="card-icon"><i class="fas fa-droplet"></i></div>
            <div class="card-title">Minum Air Putih</div>
            <div class="card-description">Minum 8 gelas air putih setiap hari.</div>
        </div>
        <div class="nutrition-card">
            <div class="card-icon"><i class="fas fa-hands-praying"></i></div>
            <div class="card-title">Cuci Tangan Pakai Sabun</div>
            <div class="card-description">Cuci tangan sebelum makan dan setelah beraktivitas.</div>
        </div>
        <div class="nutrition-card">
            <div class="card-icon"><i class="fas fa-utensils"></i></div>
            <div class="card-title">GGL 4-1-5</div>
            <div class="card-description">Batasi 4 sdm gula, 1 sdt garam, dan 5 sdm lemak per hari.</div>
        </div>
        <div class="nutrition-card">
            <div class="card-icon"><i class="fas fa-weight-scale"></i></div>
            <div class="card-title">Pantau Berat Badan</div>
            <div class="card-description">Pantau berat badan secara rutin.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)