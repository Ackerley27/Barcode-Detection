import cv2
import numpy as np

def apply_scaling(image, scale_factor=1.5):
    """
    ขยายภาพ (Zoom In) ด้วยค่า scale_factor
    การขยายภาพช่วยให้อ่านบาร์โค้ดที่เล็กมากๆ ได้
    """
    # ใช้ cv2.resize เพื่อย่อ/ขยาย
    # INTER_CUBIC เป็นวิธี interpolation ที่ให้คุณภาพดี (คมชัด)
    new_width = int(image.shape[1] * scale_factor)
    new_height = int(image.shape[0] * scale_factor)
    
    resized_image = cv2.resize(image, (new_width, new_height), 
                               interpolation=cv2.INTER_CUBIC)
    
    return resized_image

def apply_rotation(image, angle=45):
    # หาจุดกึ่งกลางของภาพ
    (h, w) = image.shape[:2]
    center = (w // 2, h // 2)
    
    # สร้าง Matrix สำหรับการหมุน
    # (จุดศูนย์กลาง, องศา, ขนาด (1.0 = เท่าเดิม))
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    
    # ทำการหมุนภาพด้วย warpAffine
    rotated_image = cv2.warpAffine(image, M, (w, h))
    
    return rotated_image
