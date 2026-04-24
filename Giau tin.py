from PIL import Image
import numpy as np

def hide_exe(image_path, exe_path, output_path):
    # 1. Mở và chuẩn bị ảnh
    img = Image.open(image_path).convert('RGB')
    pixels = np.array(img, dtype=np.int16) # Dùng int16 để tránh lỗi tràn số khi tính toán
    original_shape = pixels.shape
    flat_pixels = pixels.flatten()

    # 2. Đọc file EXE và chuyển thành chuỗi bit
    with open(exe_path, 'rb') as f:
        exe_data = f.read()
    
    # 32-bit đầu lưu độ dài file
    exe_bits = bin(len(exe_data))[2:].zfill(32)
    exe_bits += ''.join(format(byte, '08b') for byte in exe_data)
    
    print(f"[*] Tong so bit can giau: {len(exe_bits)}")
    print(f"[*] Suc chua toi da cua anh: {len(flat_pixels)}")

    if len(exe_bits) > len(flat_pixels):
        print("[!] Loi: Anh qua nho!")
        return

    # 3. Thuc hien giau tin LSB 
    print("[*] Dang giau tin... Vui long cho...")
    for i in range(len(exe_bits)):
        # Đảm bảo phép toán bit không tạo ra số âm ngoài phạm vi
        flat_pixels[i] = (int(flat_pixels[i]) & ~1) | int(exe_bits[i])

    # 4. Chuyển ngược về uint8 và lưu lại
    flat_pixels = np.clip(flat_pixels, 0, 255) 
    new_pixels = flat_pixels.reshape(original_shape).astype(np.uint8)
    new_img = Image.fromarray(new_pixels)
    new_img.save(output_path, format="PNG")
    print(f"[+] Thanh cong! File anh da nhiem: {output_path}")

if __name__ == "__main__":
    hide_exe('input_image.png', 'DarkCom.exe', 'malware_image.png')