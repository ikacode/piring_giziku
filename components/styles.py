"""
CSS Styling untuk PiringGiziku
"""
import streamlit as st
from config.settings import FONT_AWESOME_CDN


def load_styles():
    """Load semua CSS styling"""
    st.markdown(f"""
        <link rel="stylesheet" href="{FONT_AWESOME_CDN}">
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <style>
    /* HAPUS SCROLL */
    html, body, .main, .stApp {
        overflow: hidden !important;
        height: 100vh !important;
    }
    
    .main .block-container {
        padding-top: 0rem !important;
        padding-bottom: 0rem !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        max-width: 100% !important;
        overflow: hidden !important;
        height: 100vh !important;
    }
    
    .navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding-top: -300px;    
        padding-bottom: 8px;  
        border-bottom: 2px solid #e0e0e0;
        margin-bottom: 60px;
    }
    
    .logo {
        display: flex;
        align-items: baseline;
        gap: 8px;
    }
    
    .logo-icon {
        font-size: 28px;
    }
    
    .logo-text {
        font-size: 22px;
        font-weight: 600;
        color: #2E7D32;
    }
    
    .welcome-text {
        font-size: 20px;
        font-weight: bold;
        color: #1B5E20;
        margin-bottom: -10px;
        margin-top: -24px;  
    }
    
    .hero-text h1 {
        font-size: 40px;
        font-weight: bold;
        margin-bottom: -5px;
        line-height: 1.2;
    }
    
    .hero-text p {
        font-size: 15px;
        color: #666;
        margin-bottom: 28px;
        line-height: 1.4;
    }
    
    .button-container {
        display: flex;
        gap: 10px;
        margin-top: 10px;
    }
    
    .custom-image {
        display: flex;
        align-items: flex-end;
        justify-content: center;
        height: 100%;
        padding-bottom: 50px;
    }
    
    .custom-image img {
        max-height: 250px !important;
        width: auto !important;
        min-width: 250px;
        object-fit: contain;
        border-radius: 0 !important;
        box-shadow: none !important;
    }
    
    .custom-image figcaption {
        display: none !important;
    }
    
    .stButton > button {
        background-color: #2E7D32 !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 10px 16px !important;
        font-weight: 600 !important;
        width: 100% !important;
        font-size: 14px !important;
        box-shadow: 0 4px 12px rgba(46, 125, 50, 0.25) !important;
    }
    
    .stButton > button:hover {
        background-color: #1B5E20 !important;
        box-shadow: 0 6px 16px rgba(46, 125, 50, 0.35) !important;
    }
    
    .detect-button-wrapper {
        display: flex;
        justify-content: center;
    }
    
    .icon-green {
        color: #2E7D32;
    }
    
    ::-webkit-scrollbar {
        display: none;
    }
    
    .element-container {
        margin-bottom: 0 !important;
    }
    
    .section-title {
        font-size: 22px;
        font-weight: 800;
        color: #1B5E20;
        margin-bottom: 20px;
        margin-top: 15px;
    }
    
    .features-container {
        background-color: #E8F5E9 !important;
        border-radius: 12px;
        padding: 30px !important;
        margin-top: 10px;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 15px;
    }
    
    .feature-item {
        background: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .feature-item:hover {
        transform: translateY(-4px);
        box-shadow: 0 4px 12px rgba(46, 125, 50, 0.15);
    }
    
    .feature-icon {
        font-size: 40px;
        margin-bottom: 12px;
        color: #2E7D32;
    }
    
    .feature-title {
        font-size: 13px;
        font-weight: bold;
        color: #333;
        margin-bottom: 5px;
    }
    
    .feature-desc {
        font-size: 11px;
        color: #555;
        line-height: 1.4;
    }
    
    .upload-preview-box {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 12px;
        margin-bottom: 16px;
    }
    
    .upload-image-wrapper {
        width: 140px;
        height: 200px;
        background: white;
        border: 2px solid #E0E0E0;
        border-radius: 10px;
        padding: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    
    .upload-image-wrapper img {
        max-width: 100%;
        max-height: 100%;
        object-fit: contain;
    }
    
    .upload-image-name {
        font-size: 11px;
        color: #666;
        text-align: center;
        max-width: 160px;
        word-break: break-word;
    }
    
    .hasil-image-container {
        background: white;
        border-radius: 10px;
        padding: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        height: 100%;
        display: flex;
        align-items: center;
        justify-content: center;
        max-height: 450px;
        overflow: hidden;
    }
    
    .hasil-image-container img {
        max-width: 100%;
        max-height: 420px;
        object-fit: contain;
    }
    
    .food-group-box {
        background: linear-gradient(135deg, #2E7D32 0%, #1B5E20 100%);
        border-radius: 12px;
        padding: 18px;
        box-shadow: 0 4px 12px rgba(46, 125, 50, 0.2);
        max-height: 500px;
        overflow-y: auto;
    }
    
    .food-group-title {
        font-size: 16px;
        font-weight: 800;
        color: white;
        margin-bottom: 14px;
        display: flex;
        align-items: center;
        gap: 8px;
        position: sticky;
        top: 0;
        background: linear-gradient(135deg, #2E7D32 0%, #1B5E20 100%);
        padding-bottom: 10px;
    }
    
    .food-group-item {
        display: flex;
        align-items: center;
        margin-bottom: 10px;
        padding: 12px;
        background: white;
        border-radius: 10px;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
        transition: all 0.3s ease;
    }
    
    .food-group-item:hover {
        transform: translateX(4px);
        box-shadow: 0 3px 10px rgba(46, 125, 50, 0.15);
    }
    
    .food-group-item:last-child {
        margin-bottom: 0;
    }
    
    .food-group-icon {
        width: 32px;
        height: 32px;
        background: linear-gradient(135deg, #2E7D32 0%, #1B5E20 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 16px;
        margin-right: 12px;
        font-weight: bold;
        flex-shrink: 0;
    }
    
    .food-group-name {
        font-size: 15px;
        font-weight: 600;
        color: #2E7D32;
        margin-right: auto;
    }
    
    .food-group-count {
        font-size: 13px;
        font-weight: 600;
        color: #666;
        margin-right: 12px;
        background: #f0f0f0;
        padding: 4px 10px;
        border-radius: 20px;
    }
    
    .food-group-check {
        width: 28px;
        height: 28px;
        background: linear-gradient(135deg, #2E7D32 0%, #1B5E20 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 18px;
        font-weight: bold;
        flex-shrink: 0;
    }
    
    .food-group-uncheck {
        width: 28px;
        height: 28px;
        border: 3px solid #E0E0E0;
        border-radius: 50%;
        flex-shrink: 0;
    }
    
    .detection-stats {
        background: white;
        border: 3px solid #2E7D32;
        border-radius: 12px;
        padding: 16px;
        margin-top: 12px;
        box-shadow: 0 4px 12px rgba(46, 125, 50, 0.15);
    }
    
    .stats-label {
        font-size: 16px;
        font-weight: 800;
        color: #1B5E20;
        margin-bottom: 14px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    .stats-content {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 10px;
    }
    
    .stat-item {
        background: #E8F5E9;
        padding: 12px;
        border-radius: 8px;
        text-align: center;
        border-left: 4px solid #2E7D32;
    }
    
    .stat-value {
        font-size: 22px;
        font-weight: 800;
        color: #2E7D32;
    }
    
    .stat-label-item {
        font-size: 12px;
        color: #666;
        margin-top: 4px;
        font-weight: 600;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    .loading-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 20px;
        padding: 40px;
        background: white;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    
    .loading-spinner {
        width: 60px;
        height: 60px;
        border: 5px solid #E8F5E9;
        border-top: 5px solid #2E7D32;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    .loading-text {
        font-size: 18px;
        font-weight: 600;
        color: #1B5E20;
        animation: pulse 2s ease-in-out infinite;
    }
    
    .loading-subtext {
        font-size: 14px;
        color: #666;
    }
    
    .info-gizi-container {
        display: flex;
        gap: 20px;
        align-items: stretch;
    }
    
    .info-piring-wrapper {
        flex: 0 0 30%;
        display: flex;
        justify-content: center;
        align-items: center;
        max-width: 300px;
    }
    
    .info-piring-wrapper img {
        max-width: 100%;
        max-height: 350px;
        height: auto;
        border-radius: 10px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        object-fit: contain;
    }
    
    .info-details {
        flex: 1;
        background: #E8F5E9;
        padding: 24px;
        border-radius: 10px;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
    }
    
    .info-section {
        margin-bottom: 24px;
    }
    
    .info-section:last-child {
        margin-bottom: 0;
    }
    
    .info-section-title {
        font-size: 18px;
        font-weight: 800;
        color: #1B5E20;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    .info-item {
        display: flex;
        align-items: flex-start;
        padding: 12px 0;
        font-size: 16px;
        color: #333;
        line-height: 1.5;
    }
    
    .info-item-icon {
        width: 28px;
        height: 28px;
        background: #2E7D32;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 14px;
        margin-right: 12px;
        flex-shrink: 0;
        margin-top: 2px;
    }
    
    .info-tips {
        background: white;
        border-left: 5px solid #2E7D32;
        padding: 16px;
        border-radius: 6px;
        font-size: 16px;
        color: #333;
        line-height: 1.6;
        margin-top: 16px;
    }
    
    .tips-detail-box {
        background: #E8F5E9;
        border: 2px solid #2E7D32;
        border-radius: 10px;
        padding: 12px 16px;
        margin-top: 16px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
    }
    
    .tips-detail-text {
        font-size: 14px;
        font-weight: 600;
        color: #1B5E20;
        display: flex;
        align-items: center;
        gap: 8px;
        flex: 1;
    }
    
    .tips-detail-link {
        background-color: #2E7D32 !important;
        color: white !important;
        font-weight: 700 !important;
        text-decoration: none !important;
        cursor: pointer;
        font-size: 13px;
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 8px 14px !important;
        border-radius: 6px !important;
        transition: all 0.3s ease;
        border: none !important;
    }
    
    .tips-detail-link:hover {
        background-color: #1B5E20 !important;
        box-shadow: 0 4px 12px rgba(46, 125, 50, 0.25) !important;
    }
    
    .nutrition-cards-container {
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 12px;
        margin-top: 16px;
        margin-bottom: 20px;
    }
    
    .nutrition-card {
        background: #2E7D32;
        border-radius: 12px;
        padding: 16px;
        text-align: center;
        color: white;
        box-shadow: 0 4px 12px rgba(46, 125, 50, 0.3);
        transition: all 0.3s ease;
    }
    
    .nutrition-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 8px 20px rgba(46, 125, 50, 0.4);
    }
    
    .card-icon {
        font-size: 32px;
        margin-bottom: 10px;
        display: block;
    }
    
    .card-title {
        font-weight: bold;
        font-size: 14px;
        margin-bottom: 8px;
        line-height: 1.3;
    }
    
    .card-description {
        font-size: 13px;
        line-height: 1.5;
        opacity: 0.95;
    }
    
    .center-button-wrapper {
        display: flex;
        justify-content: center;
        align-items: center;
        width: 100%;
    }
    
    pre {
        display: none !important;
    }
    
    code {
        display: none !important;
    }
    
    .status-container {
        margin-top: 20px;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)