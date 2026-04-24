import numpy as np
from PIL import Image

def chi_square_test(image_path):
    img = Image.open(image_path).convert('RGB')
    pixels = np.array(img).flatten()
    
    # Chia ảnh thành các khối (blocks) để phân tích
    block_size = 1024
    probabilities = []
    
    for i in range(0, len(pixels), block_size):
        block = pixels[i:i + block_size]
        # Đếm tần suất các cặp giá trị (2k và 2k+1)
        observed = np.bincount(block, minlength=256)
        p_expected = []
        p_observed = []
        
        for j in range(0, 256, 2):
            combined_freq = (observed[j] + observed[j+1]) / 2
            if combined_freq > 0:
                p_expected.extend([combined_freq, combined_freq])
                p_observed.extend([observed[j], observed[j+1]])
        
        # Tính toán giá trị Chi-Square
        if len(p_expected) > 0:
            chi_stat = sum((o - e)**2 / e for o, e in zip(p_observed, p_expected))
            probabilities.append(chi_stat)

    avg_prob = np.mean(probabilities)
    print(f"[+] Chi-Square Stat: {avg_prob:.2f}")
    if avg_prob > 100: # Ngưỡng nhạy cảm tùy thuộc vào ảnh
        print("[!] Canh bao: Anh co dau hieu giau tin LSB rat cao!")
    else:
        print("[+] Anh co ve sach.")

chi_square_test("malware_image.png")