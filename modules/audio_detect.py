import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from io import BytesIO
import librosa


def analyze_audio(input_data):

    # 🔹 WAV via BytesIO (handles float + pcm)
    if isinstance(input_data, bytes):

        buffer = BytesIO(input_data)
        sr, audio = wavfile.read(buffer)

    # 🔹 MP3 via librosa
    else:
        audio, sr = librosa.load(input_data, sr=None)

    # Convert to float
    audio = audio.astype(float)

    # Normalize
    if np.max(np.abs(audio)) != 0:
        audio = audio / np.max(np.abs(audio))

    # Energy
    energy = np.mean(audio ** 2)

    # Variance
    variance = np.var(audio)

    # FFT entropy
    fft_vals = np.abs(np.fft.fft(audio))
    fft_norm = fft_vals / (np.sum(fft_vals) + 1e-8)
    entropy = -np.sum(fft_norm * np.log2(fft_norm + 1e-10))

    # 🔥 Improved scoring logic (less false positive)
    anomaly_score = 0

    if energy > 0.1:
        anomaly_score += 1

    if variance > 0.15:
        anomaly_score += 1

    if entropy < 6:
        anomaly_score += 1

    score = anomaly_score * 20

    if score <= 20:
        risk = "Low"
    elif score <= 40:
        risk = "Medium"
    else:
        risk = "High"

    result = {
        "media_type": "Audio",
        "sampling_rate": sr,
        "energy": round(float(energy), 4),
        "variance": round(float(variance), 4),
        "spectral_entropy": round(float(entropy), 4),
        "score": score,
        "risk": risk
    }

    fig = plt.figure()
    plt.plot(audio[:5000])
    plt.title("Audio Waveform")

    return result, fig