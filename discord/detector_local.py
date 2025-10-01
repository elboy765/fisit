import cv2
import numpy as np
import pyautogui
import pytesseract
import requests
import time

# ================================
# Path Tesseract (ubah sesuai PC kamu)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
# ================================

WEBHOOK_URL = "https://discord.com/api/webhooks/1422798229023494254/QV2JlcWmsyhVj-Pd-BaShlgp16TxKzZJAac7FTyg3hJ_UOK77cpgOBdykLnn_L0vm5eG"

# Warna target (BGR)
MYTHIC_COLOR = [233, 0, 0]
LEGENDARY_COLOR = [254, 175, 46]
EPIC_COLOR = [132, 57, 158]
TOLERANCE = 60

# Koordinat crop area layar (ubah sesuai posisi game)
# Format: (x, y, width, height)
CROP_AREA = (100, 200, 300, 100)  # contoh: sesuaikan area teks ikan

# Fungsi deteksi warna
def color_detected(img, color, tol):
    color = np.array(color, dtype=np.uint8)
    color_img = np.ones_like(img, dtype=np.uint8) * color
    diff = cv2.absdiff(img, color_img)
    return np.any(np.sum(diff, axis=2) < tol)

# Variabel untuk menyimpan ikan terakhir
last_fish = None

def detect_and_send():
    global last_fish

    # Screenshot crop area
    screenshot = pyautogui.screenshot(region=CROP_AREA)
    frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

    # Ambil nama ikan via OCR
    fish_name = pytesseract.image_to_string(frame).strip()
    fish_type = None

    # Deteksi warna
    if color_detected(frame, MYTHIC_COLOR, TOLERANCE):
        fish_type = "MYTHIC"
    elif color_detected(frame, LEGENDARY_COLOR, TOLERANCE):
        fish_type = "LEGENDARY"
    elif color_detected(frame, EPIC_COLOR, TOLERANCE):
        fish_type = "EPIC"

    # Kirim notifikasi hanya jika ikan baru dan spesial
    if fish_type and fish_name and (fish_name != last_fish):
        payload = {
            "content": f"🎣 **{fish_type}** Fish detected: `{fish_name}`"
        }
        try:
            requests.post(WEBHOOK_URL, json=payload)
            print(f"[INFO] {fish_type} detected → {fish_name}")
            last_fish = fish_name  # simpan ikan terakhir
        except Exception as e:
            print(f"[ERROR] Gagal kirim webhook: {e}")

# Loop utama
if __name__ == "__main__":
    print("[INFO] Detector started, watching for new special fish (crop area)...")
    while True:
        try:
            detect_and_send()
            time.sleep(2)  # cek tiap 2 detik
        except KeyboardInterrupt:
            print("[INFO] Detector stopped by user.")
            break
        except Exception as e:
            print(f"[ERROR] {e}")
            time.sleep(5)
