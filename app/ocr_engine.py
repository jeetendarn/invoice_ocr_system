
import cv2
import pytesseract
from PIL import Image
from pdf2image import convert_from_path
from pathlib import Path

def preprocess_image(image_path):
    image = cv2.imread(image_path)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]



    p = Path(image_path)

    processed_path = str(
        p.with_name(f"{p.stem}_processed{p.suffix}")
    )
    cv2.imwrite(processed_path, thresh)

    return processed_path


def extract_text(file_path):
    ext = Path(file_path).suffix.lower()

    text = ""

    if ext == ".pdf":
        pages = convert_from_path(file_path)

        for i, page in enumerate(pages):
            page_path = f"temp_page_{i}.jpg"
            page.save(page_path, "JPEG")

            processed = preprocess_image(page_path)

            text += pytesseract.image_to_string(Image.open(processed))

    else:
        processed = preprocess_image(file_path)

        text = pytesseract.image_to_string(Image.open(processed))

    return text
