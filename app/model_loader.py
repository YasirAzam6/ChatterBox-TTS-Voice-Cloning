import torch
from chatterbox.tts import ChatterboxTTS

def load_model():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Loading model on device: {device}")
    try:
        model = ChatterboxTTS.from_pretrained(device=device)
        print("✅ Model loaded successfully")
        return model
    except Exception as e:
        print(f"❌ Model failed on {device}: {e}")
        print("Trying CPU fallback...")
        model = ChatterboxTTS.from_pretrained(device="cpu")
        print("✅ CPU fallback successful")
        return model
