[README.txt](https://github.com/user-attachments/files/32066637/README.txt)
# Multimedia Steganography Detection System

A Python and Flask web application that analyzes multimedia files and detects suspicious hidden or modified content.

## About the Project

This project is designed for digital forensic analysis.

It analyzes different types of files and checks for unusual patterns that may indicate hidden or modified content.

The system gives a suspiciousness score and generates a forensic PDF report.

## Supported Files

- JPG
- JPEG
- PNG
- WAV
- MP3
- MP4
- AVI
- PDF
- DOCX

## Main Features

- Image analysis
- Audio analysis
- Video analysis
- Document analysis
- Suspiciousness score
- Risk level
- SHA-256 file hash
- Analysis graphs
- Forensic PDF report
- Case ID and timestamp

## Technologies

- Python
- Flask
- NumPy
- OpenCV
- Matplotlib
- Pillow
- PyPDF2
- ReportLab

## How It Works

1. Upload a file.
2. The system identifies the file type.
3. The appropriate analysis module is selected.
4. The system extracts useful features.
5. The features are analyzed.
6. A suspiciousness score is generated.
7. A risk level is displayed.
8. An analysis graph is generated.
9. A forensic PDF report can be downloaded.

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/mahendiranmaadhan/Multimedia-Stego-Detection
cd Multimedia-Stego-Detection
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Environment

Windows:

```bash
venv\Scripts\activate
```

Linux or macOS:

```bash
source venv/bin/activate
```

### Step 4: Install Required Packages

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python app.py
```

Then open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Project Structure

```text
Multimedia-Stego-Detection
|
|-- app.py
|-- utils.py
|-- report.py
|-- requirements.txt
|-- README.md
|
|-- modules
|   |-- image_detect.py
|   |-- audio_detect.py
|   |-- video_detect.py
|   |-- document_detect.py
|
|-- templates
|   |-- index.html
|   |-- result.html
|
|-- static
    |-- style.css
```

## Output

After analysis, the system displays:

- File type
- Analysis results
- Suspiciousness score
- Risk level
- SHA-256 hash
- Analysis graph
- Forensic PDF report

## Limitations

The suspiciousness score is only an analysis indicator. It does not provide absolute proof that a file contains hidden information.

## Future Improvements

- Machine learning-based detection
- Better multimedia analysis
- Batch file analysis
- Improved detection accuracy
- Advanced forensic reports

## Purpose

This project was developed for academic learning, cybersecurity research, and digital forensic analysis.

## Disclaimer

This project is intended for educational and research purposes only.
