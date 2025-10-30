from pyzbar import pyzbar

def read_barcodes_from_image(image):
    """
    ใช้ pyzbar เพื่อค้นหาและถอดรหัสบาร์โค้ดในภาพ
    คืนค่าเป็น List ของข้อมูลที่อ่านได้ (String)
    """
    # pyzbar.decode() จะค้นหาบาร์โค้ดในภาพ
    barcodes = pyzbar.decode(image)
    
    found_data = []
    
    # วน Loop บาร์โค้ดที่หาเจอ
    for barcode in barcodes:
        # ดึงข้อมูลบาร์โค้ดออกมาเป็น String
        barcode_data = barcode.data.decode("utf-8")
        barcode_type = barcode.type
        
        print(f"Found {barcode_type}: {barcode_data}")
        found_data.append(barcode_data)
        
    return found_data