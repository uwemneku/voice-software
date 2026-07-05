from pathlib import Path
from typing import cast

import numpy as np
import soundfile as sf
from mlx_audio.tts.models.qwen3_tts import Model as Qwen3TTSModel
from mlx_audio.tts.utils import load_model

# Load model
model = cast(Qwen3TTSModel, load_model("mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit"))

results = list(model.generate(
    text="Hello, welcome to MLX-Audio!",
    voice="Ryan",
    lang_code="english",
    instruct="Crying",
))

if not results:
    raise RuntimeError("No audio was generated.")

sample_rate = (
    getattr(results[0], "sample_rate", None)
    or getattr(results[0], "sampling_rate", None)
    or 24000
)

# Combine streamed chunks into one waveform and save as WAV.
audio = np.concatenate([np.asarray(r.audio) for r in results])
output_file = Path("generated.wav")
sf.write(output_file, audio, sample_rate)
print(f"Saved generated audio to {output_file.resolve()}")


