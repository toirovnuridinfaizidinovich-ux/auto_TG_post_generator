# image_generator.py
from diffusers import StableDiffusionPipeline
import torch
from pathlib import Path

# Загружаем модель один раз при импорте
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float32
).to("cpu")

def generate_image(prompt: str, filename: str) -> str:
    images_dir = Path("images")
    images_dir.mkdir(exist_ok=True)

    out_path = images_dir / filename
    image = pipe(prompt).images[0]
    image.save(out_path)
    return str(out_path)
