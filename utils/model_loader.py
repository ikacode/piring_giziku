"""
Model loader untuk YOLOv11
"""
import streamlit as st
from ultralytics import YOLO
from config.settings import MODEL_PATH


@st.cache_resource
def load_model():
    """Load YOLOv11 model dengan caching"""
    return YOLO(MODEL_PATH)