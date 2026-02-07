import cv2
import pytesseract
import numpy as np
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(image_path: str) -> str:
    img = cv2.imread(image_path)

    # رمادي
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # تحسين التباين
    gray = cv2.equalizeHist(gray)

    # إزالة الضجيج
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    # Threshold
    thresh = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        2
    )

    # تكبير
    thresh = cv2.resize(thresh, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    # إعدادات OCR
    config = r'--oem 3 --psm 6'

    text = pytesseract.image_to_string(thresh, lang="eng", config=config)

    return text.strip()
