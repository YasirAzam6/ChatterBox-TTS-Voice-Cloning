import os
import torch
import torchaudio
from app.text_utils import split_into_chunks, estimate_processing_time

def generate_speech(text, config, model, output_filename="generated_speech.wav"):
    chunks = split_into_chunks(text, config.max_chunk_words)
    word_count, time_est = estimate_processing_time(text)
    print(f"📝 Text: {word_count} words, {len(chunks)} chunks, est. time: {time_est:.1f} min")

    wav_tensors = []
    for i, chunk in enumerate(chunks):
        print(f"Processing chunk {i+1}/{len(chunks)}")
        gen_params = {"text": chunk, "exaggeration": config.exaggeration, "cfg_weight": config.cfg_weight}
        if config.voice_sample_path:
            gen_params["audio_prompt_path"] = config.voice_sample_path
        try:
            wav = model.generate(**gen_params)
            wav_tensors.append(wav)
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
        except Exception as e:
            print(f"❌ Chunk {i+1} error: {e}")

    if not wav_tensors:
        print("❌ No audio generated")
        return None

    full_audio = torch.cat(wav_tensors, dim=1)
    os.makedirs("outputs", exist_ok=True)
    output_path = os.path.join("outputs", output_filename)
    torchaudio.save(output_path, full_audio, model.sr)
    print(f"✅ Audio saved to {output_path}")
    return output_path
