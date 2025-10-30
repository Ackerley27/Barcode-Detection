import cv2
import numpy as np

def apply_sharpen(image):
    """
    ใช้ Sharpening filter (Laplacian) เพื่อเพิ่มความคมชัด
    """
    # สร้าง kernel สำหรับ sharpening
    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]])
    
    # ใช้ filter2D เพื่อ apply kernel
    sharpened_image = cv2.filter2D(image, -1, kernel)
    return sharpened_image
