import cv2
import numpy as np
from PIL import Image
from io import BytesIO
import matplotlib.pyplot as plt

def analyze_image(file_bytes):

    image = Image.open(BytesIO(file_bytes)).convert("RGB")
    img_np = np.array(image)
    gray = cv2.cvtColor(img_np, cv2.COLOR_RGB2GRAY)

    # Histogram
    hist = cv2.calcHist([gray],[0],None,[256],[0,256])
    hist_norm = hist.ravel()/hist.sum()

    # Entropy
    entropy = -np.sum(hist_norm * np.log2(hist_norm + 1e-10))

    # LSB ratio
    lsb = gray & 1
    lsb_ratio = np.mean(lsb)

    # Noise variance
    noise_var = np.var(gray)

    # Histogram deviation from smooth curve
    smooth = cv2.GaussianBlur(hist_norm, (15,1), 0)
    hist_dev = np.mean(np.abs(hist_norm - smooth))

    # ------------------------------
    # 🧠 Realistic anomaly detection
    # ------------------------------

    anomaly_count = 0
    score = 0

    # Entropy anomaly
    if entropy < 6.8 or entropy > 7.8:
        anomaly_count += 1
        score += 25

    # LSB anomaly
    if lsb_ratio < 0.45 or lsb_ratio > 0.55:
        anomaly_count += 1
        score += 25

    # Noise anomaly (normalized)
    if noise_var > 5000:
        anomaly_count += 1
        score += 25

    # Histogram irregularity
    if hist_dev > 0.01:
        anomaly_count += 1
        score += 25

    # If only 1 anomaly → reduce severity
    if anomaly_count <= 1:
        score *= 0.4

    final_score = min(100, score)

    if final_score < 30:
        risk = "Low"
    elif final_score < 60:
        risk = "Medium"
    else:
        risk = "High"

    # Plot
    fig, ax = plt.subplots()
    ax.plot(hist_norm)
    ax.set_title("Pixel Intensity Distribution")

    return {
        "media_type": "Image",
        "entropy": round(float(entropy), 4),
        "lsb_ratio": round(float(lsb_ratio), 4),
        "noise_variance": round(float(noise_var), 2),
        "histogram_deviation": round(float(hist_dev), 4),
        "score": round(float(final_score), 2),
        "risk": risk
    }, fig