from flask import Flask, render_template, request, send_file
from utils import generate_case_id, get_timestamp, generate_hash
from report import generate_pdf_report
import os

app = Flask(__name__)
app.secret_key = "super_secret_key_change_this"

LAST_ANALYSIS = {}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    uploaded = request.files["file"]
    filename = uploaded.filename.lower()
    file_bytes = uploaded.read()

    case_info = {
        "case_id": generate_case_id(),
        "timestamp": get_timestamp(),
        "hash": generate_hash(file_bytes)
    }

    try:

        # ✅ IMAGE
        if filename.endswith((".png", ".jpg", ".jpeg")):
            from modules.image_detect import analyze_image
            result, fig = analyze_image(file_bytes)

        # ✅ AUDIO
        elif filename.endswith(".wav"):
            from modules.audio_detect import analyze_audio
            result, fig = analyze_audio(file_bytes)

        elif filename.endswith(".mp3"):
            from modules.audio_detect import analyze_audio

            temp_audio = "temp_audio.mp3"
            with open(temp_audio, "wb") as f:
                f.write(file_bytes)

            result, fig = analyze_audio(temp_audio)
            os.remove(temp_audio)

        # ✅ VIDEO (FIXED)
        elif filename.endswith((".mp4", ".avi")):
            from modules.video_detect import analyze_video

            temp_video = "temp_video.mp4"
            with open(temp_video, "wb") as f:
                f.write(file_bytes)

            result, fig = analyze_video(temp_video)
            os.remove(temp_video)

        # ✅ DOCUMENT
        elif filename.endswith(".pdf"):
            from modules.document_detect import analyze_document
            result, fig = analyze_document(file_bytes)

        else:
            return "Unsupported file type"

    except Exception as e:
        return f"Analysis Error: {str(e)}"

    graph_path = "static/result_plot.png"
    fig.savefig(graph_path)

    global LAST_ANALYSIS
    LAST_ANALYSIS = {
        "case": case_info,
        "result": result
    }

    return render_template("result.html",
                           case=case_info,
                           result=result,
                           graph=graph_path)


@app.route("/download_report")
def download_report():

    global LAST_ANALYSIS

    if not LAST_ANALYSIS:
        return "No analysis found. Please analyze a file first."

    case_info = LAST_ANALYSIS["case"]
    result = LAST_ANALYSIS["result"]

    filename = generate_pdf_report(case_info, result)

    return send_file(filename, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=False)