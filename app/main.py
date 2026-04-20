from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import FileResponse
from app.model_loader import load_model
from app.config import ChatterboxConfig
from app.tts_generator import generate_speech
from app.storage import save_reference_audio, get_reference_audio_path
import shutil
import uuid

import os

app = FastAPI(title="Chatterbox TTS API")

# Load model once at startup
config = ChatterboxConfig()
model = load_model()

@app.post("/upload_reference/")
async def upload_reference(file: UploadFile):
    """
    Upload a reference audio sample for cloning
    """
    if not file.filename.endswith(".wav"):
        return {"error": "Only WAV files are supported"}

    file_bytes = await file.read()
    audio_id, path = save_reference_audio(file_bytes)
    return {"audio_id": audio_id, "path": path}

@app.post("/generate_speech/")
async def generate_speech_endpoint(
    text: str = Form(...),
    audio_id: str = Form(None),
    exaggeration: float = Form(0.6),
    cfg_weight: float = Form(0.4)
):
    """
    Generate speech from text using optional reference audio
    """
    if audio_id:
        voice_path = get_reference_audio_path(audio_id)
        if not voice_path:
            return {"error": "Reference audio ID not found"}
        config.voice_sample_path = voice_path
    else:
        config.voice_sample_path = None

    config.exaggeration = exaggeration
    config.cfg_weight = cfg_weight

    filename = f"tts_{uuid.uuid4().hex}.wav"
    output_path = os.path.join("outputs", filename)
    os.makedirs("outputs", exist_ok=True)

    audio_file = generate_speech(text, config, model, output_filename=filename)
    if not audio_file:
        return {"error": "Audio generation failed"}

    return FileResponse(audio_file, media_type="audio/wav", filename=filename)

@app.get("/")
def root():
    return {"message": "Chatterbox TTS API is running"}
