import torchaudio
import matplotlib.pyplot as plt
import os

def analyze_audio(audio_path):
    if not os.path.exists(audio_path):
        print("❌ Audio not found")
        return

    waveform, sample_rate = torchaudio.load(audio_path)
    duration = waveform.shape[1] / sample_rate
    print(f"📊 Duration: {duration:.2f}s, Sample Rate: {sample_rate}, Channels: {waveform.shape[0]}")

    plt.figure(figsize=(12, 4))
    plt.plot(waveform[0].numpy())
    plt.title("Generated Audio Waveform")
    plt.xlabel("Sample")
    plt.ylabel("Amplitude")
    plt.grid(True, alpha=0.3)
    plt.show()
