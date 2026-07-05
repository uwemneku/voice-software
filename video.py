from pathlib import Path

from mlx_video.models.wan_2.generate import generate_video
from mlx_video.utils import get_model_path

# Pre-converted Wan2.2 TI2V-5B in mlx-video format (~24 GB first download)
model_dir = get_model_path("SceneWorks/wan2.2-ti2v-5b-mlx")

output_file = Path("generated.mp4")

generate_video(
    model_dir=str(model_dir),
    prompt="A puffin standing on a cliff at sunset, waves crashing below, cinematic",
    width=704,
    height=448,
    num_frames=49,  # must be 4n+1; 49 frames ≈ 2s at 24fps
    seed=42,
    output_path=str(output_file),
)

print(f"Saved generated video to {output_file.resolve()}")
