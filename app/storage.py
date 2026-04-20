import os
import uuid

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def save_reference_audio(file_bytes, filename=None):
    """
    Save uploaded reference audio and return a unique ID
    """
    audio_id = str(uuid.uuid4())
    if not filename:
        filename = f"{audio_id}.wav"
    path = os.path.join(UPLOAD_DIR, filename)
    with open(path, "wb") as f:
        f.write(file_bytes)
    return audio_id, path

def get_reference_audio_path(audio_id):
    """
    Return path of stored reference audio by ID
    """
    path = os.path.join(UPLOAD_DIR, f"{audio_id}.wav")
    if os.path.exists(path):
        return path
    return None
