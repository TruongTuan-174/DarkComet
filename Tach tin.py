from PIL import Image
import struct

def extract_payload(stego_image_path, output_exe_path):
    # 1. Mở ảnh Stego
    img = Image.open(stego_image_path)
    pixels = img.load()
    width, height = img.size
    
    extracted_bits = []
    
    # 2. Trích xuất 32 bit đầu tiên để lấy độ dài file (Size Header)
    bit_count = 0
    size_bits = ""
    for y in range(height):
        for x in range(width):
            if bit_count < 32:
                r, g, b = pixels[x, y]
                # Lấy bit LSB từ kênh Red 
                size_bits += str(r & 1)
                bit_count += 1
            else:
                break
        if bit_count >= 32: break
            
    # Chuyển nhị phân sang số nguyên (độ dài byte)
    payload_size = int(size_bits, 2)
    print(f"[*] Tim thay Payload co do dai: {payload_size} bytes")

    # 3. Trích xuất toàn bộ bit của Payload
    total_bits_to_read = 32 + (payload_size * 8)
    current_bit = 0
    all_bits = ""
    
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            # Trích xuất từ cả 3 kênh R, G, B theo thứ tự nhúng
            for channel in [r, g, b]:
                if current_bit < total_bits_to_read:
                    if current_bit >= 32: # Bỏ qua 32 bit đầu của header
                        all_bits += str(channel & 1)
                    current_bit += 1
                else:
                    break
        if current_bit >= total_bits_to_read: break

    # 4. Chuyển chuỗi bit thành Byte và lưu thành file .exe
    payload_bytes = bytearray()
    for i in range(0, len(all_bits), 8):
        byte = int(all_bits[i:i+8], 2)
        payload_bytes.append(byte)
        
    with open(output_exe_path, 'wb') as f:
        f.write(payload_bytes)
        
    print(f"[+] Da trich xuat thanh cong! File luu tai: {output_exe_path}")

# Chạy lệnh trích xuất
extract_payload("malware_image.png", "extracted_virus.exe")