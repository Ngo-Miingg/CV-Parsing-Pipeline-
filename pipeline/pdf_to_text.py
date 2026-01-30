# Thay thế trong pdf_to_text.py
import fitz  # pymupdf
from paddleocr import PaddleOCR
from PIL import Image
import io

def extract_text(pdf_path: str) -> str:
    images = pdf2image.convert_from_path(pdf_path, dpi=200)  # dpi thấp hơn để nhanh

    ocr = PaddleOCR(use_angle_cls=True, lang='vi')  # use_angle_cls ở đây để bật classifier

    full_text = ""
    for img in images:
        result = ocr.ocr(img)  # ← XÓA cls=True ở đây
        if result and result[0]:  # result là list of pages, mỗi page là list of lines
            for line in result[0]:
                full_text += line[1][0] + "\n"  # line[1][0] là text, line[1][1] là confidence
        full_text += "\n\n"
    return full_text.strip()