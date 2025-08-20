import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# If needed on Windows, set manually:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_with_boxes(image):
    config = r'--oem 3 --psm 6'
    data = pytesseract.image_to_data(image, config=config, output_type=pytesseract.Output.DICT)
    text = " ".join([t for t in data["text"] if t and t.strip()])
    print("OCR text output:", text)
    return {"data": data, "text": text}
