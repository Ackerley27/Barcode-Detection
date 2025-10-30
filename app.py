import streamlit as st
import cv2
import numpy as np
from PIL import Image

# นำเข้าฟังก์ชันจากไฟล์อื่นๆ
from processing.enhancement import apply_sharpen
from processing.segmentation import apply_otsu_threshold
from detection.detector import read_barcodes_from_image
from processing.geometry import apply_rotation, apply_scaling

st.set_page_config(layout="wide")
st.title("Barcode Detection Toolbox 📸")

# --- ส่วน Sidebar (เมนูตัวเลือก) ---
st.sidebar.header("Processing Options")

st.sidebar.subheader("Module 1: Enhancement")
use_sharpen = st.sidebar.checkbox("Apply Sharpening (S1)")

st.sidebar.subheader("Module 2: Segmentation")
use_threshold = st.sidebar.checkbox("Apply Otsu's Thresholding (S2)")

st.sidebar.subheader("Module 3: Geometry")
use_scale = st.sidebar.checkbox("Apply Scaling (x1.5) (S3)")
rotation_angle = st.sidebar.slider("Rotation Angle (S3)", -180, 180, 0) # (min, max, default)


# --- ส่วนแสดงผลหลัก ---
col1, col2 = st.columns(2)

uploaded_file = st.file_uploader("Upload an image...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # อ่านภาพที่อัปโหลด
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    original_image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    
    # แปลงเป็น Grayscale สำหรับการประมวลผลส่วนใหญ่
    gray_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
    
    # แสดงภาพต้นฉบับ
    col1.header("Original Image")
    col1.image(original_image, channels="BGR", use_container_width=True)
    
    # --- เริ่มการประมวลผล ---
    processed_image = gray_image.copy()
    
    if use_sharpen:
        processed_image = apply_sharpen(processed_image)
        
    if use_threshold:
        processed_image = apply_otsu_threshold(processed_image)
    
    if use_scale:
        processed_image = apply_scaling(processed_image, scale_factor=1.5)

    if rotation_angle != 0: # ถ้าผู้ใช้เลื่อน Slider
        processed_image = apply_rotation(processed_image, angle=rotation_angle)
    
    # --- สิ้นสุดการประมวลผล ---
    
    # แสดงภาพที่ประมวลผลแล้ว
    col2.header("Processed Image")
    col2.image(processed_image, use_container_width=True) 
    
    # --- ส่วนการตรวจจับ (Module 3/Zbar) ---
    st.header("Barcode Detection Results")
    
    # ลองอ่านจากภาพต้นฉบับ
    st.subheader("Results from Original Image:")
    found_barcodes_orig = read_barcodes_from_image(original_image)
    if not found_barcodes_orig:
        st.warning("No barcodes found in original image.")
    else:
        for data in found_barcodes_orig:
            st.success(f"Found: **{data}**")

    # ลองอ่านจากภาพที่ประมวลผลแล้ว
    st.subheader("Results from Processed Image:")
    found_barcodes_processed = read_barcodes_from_image(processed_image)
    if not found_barcodes_processed:
        st.warning("No barcodes found in processed image.")
    else:
        for data in found_barcodes_processed:
            st.success(f"Found: **{data}**")