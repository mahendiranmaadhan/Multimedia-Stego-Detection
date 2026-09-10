import cv2
import numpy as np
import matplotlib.pyplot as plt

def analyze_video(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise Exception("Unable to open video file")

    frame_diffs = []
    prev_frame = None
    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        if prev_frame is not None:
            diff = np.mean(cv2.absdiff(gray, prev_frame))
            frame_diffs.append(diff)

        prev_frame = gray
        frame_count += 1

        if frame_count > 30:  # limit frames
            break

    cap.release()

    score = np.mean(frame_diffs) if frame_diffs else 0

    risk = "Low"
    if score > 25:
        risk = "High"
    elif score > 15:
        risk = "Medium"

    result = {
        "media_type": "Video",
        "frame_variation_score": round(score, 2),
        "score": min(int(score), 100),
        "risk": risk
    }

    fig = plt.figure()
    plt.plot(frame_diffs)
    plt.title("Frame Difference Analysis")
    plt.xlabel("Frame Index")
    plt.ylabel("Difference")

    return result, fig