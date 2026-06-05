"""
Halaman Deteksi Gizi
"""
import streamlit as st
import io
import base64
from PIL import Image
from utils.session import set_page, reset_detection_state
from utils.model_loader import load_model
from utils.detection import draw_detections_on_image
from utils.statistics import format_detection_stats
from components.buttons import back_to_home_button
from config.settings import CONFIDENCE_THRESHOLD


def render_detection():
    """Render halaman deteksi gizi"""
    
    back_to_home_button(key="back_detection_page")
    
    st.markdown("<h1 style='font-size: 32px; margin-top: 10px;'><i class='fas fa-magnifying-glass' style='color: #2E7D32; margin-right: 10px;'></i>Deteksi Menu</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    tab1, tab2 = st.tabs(["📤 Upload Gambar", "📷 Ambil Foto Kamera"])

    with tab1:
        uploaded_file = st.file_uploader("Pilih gambar makanan", type=["jpg", "jpeg", "png"], key="file_uploader")
        if uploaded_file is not None:
            st.session_state.uploaded_image = Image.open(uploaded_file)
            st.session_state.uploaded_filename = uploaded_file.name

    with tab2:
        camera_image = st.camera_input("Ambil foto", key="camera_input")
        if camera_image is not None:
            st.session_state.uploaded_image = Image.open(camera_image)
            st.session_state.uploaded_filename = "Camera Image"

    if st.session_state.uploaded_image is not None:
        img_bytes = io.BytesIO()
        st.session_state.uploaded_image.save(img_bytes, format="PNG")
        img_base64 = base64.b64encode(img_bytes.getvalue()).decode()

        st.markdown(f"""
        <div class="upload-preview-box">
            <div class="upload-image-wrapper">
                <img src="data:image/png;base64,{img_base64}" alt="preview">
            </div>
            <div class="upload-image-name">{st.session_state.uploaded_filename}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="center-button-wrapper">', unsafe_allow_html=True)
        col_detect = st.columns([0.3, 0.4, 0.3])

        with col_detect[1]:
            if st.button("Deteksi", key="detect_button", use_container_width=True):
                loading_placeholder = st.empty()
                
                with loading_placeholder.container():
                    st.markdown("""
                    <div class="loading-container">
                        <div class="loading-spinner"></div>
                        <div class="loading-text">Sedang Mendeteksi Menu...</div>
                        <div class="loading-subtext">Sistem AI sedang menganalisis gambar Anda</div>
                    </div>
                    """, unsafe_allow_html=True)

                # Load model dan deteksi
                model = load_model()
                results = model.predict(st.session_state.uploaded_image, conf=CONFIDENCE_THRESHOLD, save=False)
                detection_image, stats = draw_detections_on_image(
                    st.session_state.uploaded_image, 
                    results, 
                    model,
                    conf_threshold=CONFIDENCE_THRESHOLD
                )
                formatted_stats = format_detection_stats(stats)
                
                st.session_state.detection_image = detection_image
                st.session_state.detection_stats = formatted_stats

                # Deteksi kelas-kelas yang ada
                detected_classes = []
                for result in results:
                    for box in result.boxes:
                        conf = float(box.conf[0])
                        if conf >= CONFIDENCE_THRESHOLD:
                            cls_id = int(box.cls[0])
                            cls_name = model.names[cls_id]
                            detected_classes.append(cls_name)

                detected_classes = list(set(detected_classes))

                st.session_state.detected_groups = [
                    {"nama": "Makanan Pokok", "ada": "makanan_pokok" in detected_classes},
                    {"nama": "Lauk Pauk", "ada": "lauk_pauk" in detected_classes},
                    {"nama": "Sayuran", "ada": "sayur" in detected_classes},
                    {"nama": "Buah", "ada": "buah" in detected_classes}
                ]

                loading_placeholder.empty()
                set_page("Hasil Deteksi")

        st.markdown("</div>", unsafe_allow_html=True)