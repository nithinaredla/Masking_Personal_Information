import cv2
import re

def _normalize(s: str) -> str:
    if not s:
        return ""
    t = s.upper()
    t = re.sub(r"[^A-Z0-9]", "", t)  # remove spaces/punct
    t = t.replace("O", "0").replace("I", "1").replace("Z", "2").replace("S", "5")
    return t

def mask_pii(image, ocr_results, pii_matches):
    data = ocr_results["data"]
    words   = data["text"]
    lefts   = data["left"]
    tops    = data["top"]
    widths  = data["width"]
    heights = data["height"]

    norm_matches = [_normalize(m) for m in pii_matches if m and m.strip()]
    norm_matches = [m for m in norm_matches if m]

    def mask_idx(idx: int):
        x, y, w, h = lefts[idx], tops[idx], widths[idx], heights[idx]
        cv2.rectangle(image, (x, y), (x + w, y + h), (0, 0, 0), -1)

    for i, word in enumerate(words):
        if not word or not word.strip():
            continue
        norm_word = _normalize(word)
        if norm_word and norm_word in norm_matches:
            mask_idx(i)

    return image
