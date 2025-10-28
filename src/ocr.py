from pathlib import Path
import pytesseract
from PIL import Image
import io
import os

def image_to_text(path):
    img = Image.open(path)
    return pytesseract.image_to_string(img)

def pdf_page_to_image_text(pdf_path, page_image_func):
    # if using pdf2image externally: convert pages then OCR
    pass
