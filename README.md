# Chatterbox TTS – Voice Cloning API

A production‑ready **FastAPI‑based Text‑to‑Speech (TTS) and Voice Cloning API** built on top of **Chatterbox TTS**.  
This service allows you to:

- Upload reference voice samples (WAV)
- Generate speech from text
- Clone voices by referencing previously uploaded audio IDs
- Tune expressiveness and style via inference parameters

This project is designed to be **cleanly structured, extensible, and suitable for portfolio or client‑facing demonstrations**.

---

## Features

- **FastAPI REST API** with clear endpoints
- **Voice cloning** using reference audio samples
- **Reference audio management** via unique IDs
- **Configurable generation controls** (`exaggeration`, `cfg_weight`)
- **Single model load at startup** (efficient inference)
- **Stateless generation endpoint** (production‑friendly)
- **WAV output streaming**

---

## Tech Stack

- **Python 3.10+**
- **FastAPI** – API framework
- **Uvicorn** – ASGI server
- **Chatterbox TTS** – Speech synthesis & voice cloning
- **PyTorch / Torchaudio** – Model inference

---

## Project Structure

```
.
├── app.py                 # FastAPI entry point
├── model.py               # Model loading logic
├── config.py              # Chatterbox configuration wrapper
├── tts_generator.py       # TTS inference pipeline
├── app/
│   └── storage.py         # Reference audio storage utilities
├── reference_audios/      # Stored voice samples
├── outputs/               # Generated TTS audio
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Create virtual environment

```bash
py -3.10 -m venv venv
```

Activate it:

```bash
# Windows
venv\\Scripts\\activate

# Linux / Mac
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

> **Recommended:** Python 3.10 for best compatibility with Chatterbox TTS.

---

## Running the Server

Start the FastAPI server using Uvicorn:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

Once running, the API will be available at:

```
http://127.0.0.1:8000
```

Interactive API docs:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Upload Reference Audio

`POST /upload_reference/`

Uploads a WAV file and stores it as a reference voice.

**Request**
- `file`: WAV audio file

**Response**
```json
{
  "audio_id": "unique_id",
  "path": "reference_audios/unique_id.wav"
}
```

---

### Generate Speech

`POST /generate_speech/`

Generates speech from text using an optional reference voice.

**Form Parameters**
- `text` (required): Text to synthesize
- `audio_id` (optional): Reference voice ID
- `exaggeration` (default: 0.6): Expressiveness control
- `cfg_weight` (default: 0.4): Style strength

**Response**
- WAV audio file

---

## Example Usage (Python Client)

```python
import requests

# Upload reference audio
with open("my_voice.wav", "rb") as f:
    r = requests.post("http://localhost:8000/upload_reference/", files={"file": f})
audio_id = r.json()["audio_id"]

# Generate speech
r2 = requests.post(
    "http://localhost:8000/generate_speech/",
    data={
        "text": "Hello world!",
        "audio_id": audio_id,
        "exaggeration": 0.7,
        "cfg_weight": 0.4
    }
)

with open("generated.wav", "wb") as f:
    f.write(r2.content)
```

---

## Design Notes

- The **model is loaded once at startup** to reduce latency.
- Reference voices are stored using **UUIDs**, avoiding filename collisions.
- The API is stateless — ideal for scaling behind a load balancer.
- Voice cloning is only applied when a valid `audio_id` is provided.

---

## Use Cases

- Voice cloning demos
- AI voice assistants
- Audiobook narration
- Personalized TTS services
- Research and experimentation

---

## Disclaimer

This project is intended for **educational, research, and demo purposes**. Ensure you have proper rights and consent when using voice samples for cloning.

---

## Author

Developed by **Rimsha**  
AI Engineer | Voice AI | LLM Applications

---

## License

MIT License

