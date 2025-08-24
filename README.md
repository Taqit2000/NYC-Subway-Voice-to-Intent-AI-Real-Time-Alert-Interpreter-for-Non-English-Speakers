# NYC Subway Voice-to-Intent AI — MVP

This starter gives you the **minimal** version:
1) Upload an audio file.
2) Transcribe it with Whisper (local).
3) Parse the transcript into a structured alert.

## Quickstart

### 0) Prereqs
- Python 3.10+
- **FFmpeg** installed and on your PATH
  - macOS (brew): `brew install ffmpeg`
  - Windows (choco): `choco install ffmpeg` (or download from ffmpeg.org and add to PATH)
  - Linux (apt): `sudo apt-get install ffmpeg`

### 1) Create & activate a virtual environment
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

> Note: Installing `openai-whisper` will also pull PyTorch; it can take a few minutes.

### 3) Put a test audio file in `data/` (e.g., `data/sample1.mp3`)

You can record on your phone, AirDrop/email it to yourself, and drop it here.

### 4) Transcribe an audio file
```bash
python src/transcribe.py data/sample1.mp3 --model base
```

### 5) Parse the transcript into a structured alert
```bash
python src/parse_intent.py --text "We are being held momentarily due to train traffic ahead on this downtown 6 train."
```
or, pipe the transcript file:
```bash
python src/parse_intent.py --file data/sample1_transcript.txt
```

### 6) (Optional) Try the Streamlit UI
```bash
streamlit run src/app.py
```
Open the local URL it prints, upload an audio clip, and see the transcript + structured JSON.

---

## Project layout
```
nyc-subway-voice-ai/
├── data/                # put audio files here
├── src/
│   ├── transcribe.py    # Whisper transcription
│   ├── parse_intent.py  # Rule-based intent parser
│   └── app.py           # Simple Streamlit UI
├── tests/
│   └── test_parse.py    # quick parser demo
├── requirements.txt
└── README.md
```
