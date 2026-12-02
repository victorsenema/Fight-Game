from pathlib import Path
from PIL import Image

# Dif between Image and texture:
# Image: Stored in the RAM
# Texture: Stored in the GPU


def read_texture(image_path: Path):
    image = Image.open(image_path).convert("RGBA")
    image = image.transpose(Image.FLIP_TOP_BOTTOM)

    return image