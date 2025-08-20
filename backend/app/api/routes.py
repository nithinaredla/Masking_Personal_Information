from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from app.services.ocr_service import extract_text_with_boxes
from app.services.pii_service import detect_pii
from app.services.mask_service import mask_pii

import io, cv2, numpy as np
from PIL import Image

router = APIRouter()

@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    contents = await file.read()
    img = Image.open(io.BytesIO(contents)).convert("RGB")
    img_cv = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

    # OCR text extraction
    ocr_results = extract_text_with_boxes(img_cv)

    # Detect PII (regex + spaCy NER)
    pii_matches = detect_pii(ocr_results["text"])

    # Mask PII on image
    masked_img = mask_pii(img_cv, ocr_results, pii_matches)

    # Save and return masked image
    output_path = "masked.png"
    cv2.imwrite(output_path, masked_img)
    return FileResponse(output_path, media_type="image/png")
