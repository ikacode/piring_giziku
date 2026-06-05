"""
Statistics display components
"""
import streamlit as st


def render_detection_stats(detection_stats):
    """Render detection statistics"""
    if not detection_stats:
        return
    
    total_objects = sum(
        detection_stats.get(cls, {}).get("count", 0) 
        for cls in ["makanan_pokok", "lauk_pauk", "sayur", "buah"]
    )
    
    avg_confidence = 0
    if total_objects > 0:
        total_conf = sum(
            sum(detection_stats.get(cls, {}).get("confidences", [])) 
            for cls in ["makanan_pokok", "lauk_pauk", "sayur", "buah"]
        )
        avg_confidence = total_conf / total_objects
    
    st.markdown(f"""
    <div class="detection-stats">
        <div class="stats-label">
            <i class="fas fa-chart-pie" style="font-size: 18px;"></i>
            Statistik Deteksi
        </div>
        <div class="stats-content">
            <div class="stat-item">
                <div class="stat-value">{total_objects}</div>
                <div class="stat-label-item">Total Objek Terdeteksi</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">{avg_confidence:.1%}</div>
                <div class="stat-label-item">Rata-rata Confidence</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_status_box(status_text, status_class, status_desc):
    """Render status kelengkapan pangan"""
    status_colors = {
        "status-complete": ("#C8E6C9", "#1B5E20", "✅"),
        "status-almost": ("#BBDEFB", "#0D47A1", "◐"),
        "status-lacking": ("#FFF9C4", "#F57F17", "⚠"),
        "status-incomplete": ("#FFCDD2", "#D32F2F", "❌")
    }
    
    bg_color, text_color, emoji = status_colors.get(status_class, ("#FFF3E0", "#E65100", "❓"))
    
    st.markdown("<div class=\"status-container\">", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(f"**{emoji} Status Kelengkapan**")
        st.markdown(f"""
        <div style="background: {bg_color}; border-left: 4px solid {text_color}; padding: 16px; border-radius: 8px; margin-top: 12px; margin-bottom: 12px;">
            <p style="color: {text_color}; font-size: 12px; margin: 0 0 8px 0; font-weight: 600;">Hasil Analisis Menu Anda</p>
            <p style="color: {text_color}; font-size: 24px; margin: 8px 0; font-weight: 900;">{status_text}</p>
            <p style="color: {text_color}; font-size: 14px; margin: 12px 0 0 0; line-height: 1.5; font-weight: 500;">{status_desc}</p>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


def render_food_group_list(detected_groups, detection_stats):
    """Render list of detected food groups"""
    st.markdown("""
    <div class="food-group-box">
        <div class="food-group-title">
            <i class="fas fa-list-check" style="font-size: 18px;"></i>
            Kelompok Pangan Terdeteksi
        </div>
    """, unsafe_allow_html=True)
    
    if detected_groups is not None:
        for idx, group in enumerate(detected_groups, 1):
            check_icon = "✓" if group["ada"] else ""
            check_class = "food-group-check" if group["ada"] else "food-group-uncheck"
            
            class_key_mapping = {
                "Makanan Pokok": "makanan_pokok",
                "Lauk Pauk": "lauk_pauk",
                "Sayuran": "sayur",
                "Buah": "buah"
            }
            class_key = class_key_mapping.get(group["nama"], "")
            stat_data = detection_stats.get(class_key, {}) if detection_stats else {}
            
            count = stat_data.get("count", 0)
            avg_conf = stat_data.get("avg_confidence", 0)
            
            st.markdown(f"""
            <div class="food-group-item">
                <div class="food-group-icon">{idx}</div>
                <div class="food-group-name">{group['nama']}</div>
                <div class="food-group-count">{count}x ({avg_conf:.0%})</div>
                <div class="{check_class}">{check_icon}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)