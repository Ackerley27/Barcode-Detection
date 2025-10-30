import cv2

def apply_otsu_threshold(gray_image):
    _ , binary_image = cv2.threshold(gray_image, 0, 255, 
                                     cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return binary_image
