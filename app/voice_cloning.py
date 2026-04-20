import os

def setup_voice_cloning(config, sample_path="samples/voice_sample.wav"):
    if os.path.exists(sample_path):
        print(f"✅ Voice sample found: {sample_path}")
        config.voice_sample_path = sample_path
        return sample_path
    else:
        print(f"⚠️ No voice sample found at {sample_path}, cloning disabled")
        return None
