import re
import spacy

# Load SpaCy English model
nlp = spacy.load("en_core_web_sm")

def detect_pii(full_text: str, tokens=None):
    matches = []

    # Aadhaar number (XXXX XXXX XXXX)
    aadhaar_pattern = re.compile(r"\b\d{4}\s?\d{4}\s?\d{4}\b")
    matches += aadhaar_pattern.findall(full_text)

    # Driving License (TS, AP, DL, etc.)
    dl_pattern = re.compile(r"\b(?:TS|AP|DL|MH|KA|TN|GJ|RJ|PB|HR|UP|WB|BR|MP|CG|OD|KL|JH|UK|HP|AS|TR|MN|ML|SK|GA|JK|LA|AR|NL|MZ)\d{11,15}\b", re.I)
    matches += dl_pattern.findall(full_text)

    # Dates (dd/mm/yyyy or OCR merged ddmmyyyy)
    date_pattern = re.compile(r"\b(?:\d{2}/\d{2}/\d{4}|\d{8})\b")
    matches += date_pattern.findall(full_text)

    # EXTRA: Sliding window join for split OCR tokens
    if tokens:
        n = len(tokens)
        for i in range(n):
            for j in range(i + 1, min(i + 5, n)):  # up to 4 tokens
                chunk = "".join(tokens[i:j])
                if date_pattern.fullmatch(chunk):
                    matches.append(chunk)
                if dl_pattern.fullmatch(chunk):
                    matches.append(chunk)

    # Detect Names with SpaCy
    doc = nlp(full_text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            matches.append(ent.text)

    return list(set(matches))  # unique
