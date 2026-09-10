from PyPDF2 import PdfReader
import matplotlib.pyplot as plt
from io import BytesIO
import re


def analyze_document(file_bytes):

    text_content = ""

    try:
        pdf_buffer = BytesIO(file_bytes)
        reader = PdfReader(pdf_buffer)

        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text_content += extracted

        media_type = "PDF Document"

    except:
        text_content = file_bytes.decode("utf-8", errors="ignore")
        media_type = "Text Document"

    length = len(text_content)
    special_chars = sum(1 for c in text_content if not c.isalnum() and not c.isspace())
    special_ratio = special_chars / max(length, 1)

    zero_width = text_content.count("\u200b") + text_content.count("\u200c") + text_content.count("\u200d")
    repeated_spaces = len(re.findall(r"\s{4,}", text_content))

    anomaly_score = 0

    if length < 30:
        anomaly_score += 20

    if special_ratio > 0.15:
        anomaly_score += 20

    if zero_width > 0:
        anomaly_score += 30

    if repeated_spaces > 3:
        anomaly_score += 20

    score = min(anomaly_score, 100)

    if score <= 30:
        risk = "Low"
    elif score <= 70:
        risk = "Medium"
    else:
        risk = "High"

    result = {
        "media_type": media_type,
        "text_length": length,
        "special_character_count": special_chars,
        "zero_width_chars": zero_width,
        "hidden_spacing_patterns": repeated_spaces,
        "score": score,
        "risk": risk
    }

    fig = plt.figure()
    plt.bar(
        ["Length", "SpecialChars", "ZeroWidth", "HiddenSpace"],
        [length, special_chars, zero_width, repeated_spaces]
    )
    plt.title("Document Feature Analysis")

    return result, fig