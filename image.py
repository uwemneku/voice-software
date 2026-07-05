from pathlib import Path

from mflux.models.z_image import ZImageTurbo

# Load a pre-quantized 8-bit checkpoint (~10-11 GB first download)
# instead of the default Tongyi-MAI/Z-Image-Turbo (~30+ GB).
model = ZImageTurbo(model_path="carsenk/z-image-turbo-mflux-8bit")

image = model.generate_image(
    seed=42,
    image_path=Path("input.png"),
    prompt="Make the mask black",
    num_inference_steps=5,
    image_strength=0.35,
    width=1024,
    height=1024,
)

output_file = Path("generated.png")
image.save(output_file)
print(f"Saved generated image to {output_file.resolve()}")
