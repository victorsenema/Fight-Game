from pathlib import Path
from PIL import Image
from OpenGL.GL import *

# Dif between Image and texture:
# Image: Stored in the RAM
# Texture: Stored in the GPU




def load_texture(image_path: Path):
    image = Image.open(image_path).convert("RGBA")
    image = image.transpose(Image.FLIP_TOP_BOTTOM)
    width, height = image.size

    # Get and Id From GPU
    id = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, id)

    #glTexParameteri(#TEXTURE TYPE, #WHAT THE TEXTURE WILL DO , #WHEN THE TEXTURE WILL DO)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)   # GL_TEXTURE_MIN_FILTER: Avoids Blur when the image is smaller than the original
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)    # MAG_FILTER: When image is bigger than the original mantain the sharpness
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)        # WRAP_S: if u is more than 1 repeats the iamge

    glTexImage2D(
    GL_TEXTURE_2D,
    0,
    GL_RGBA,
    width,
    height,
    0,
    GL_RGBA,
    GL_UNSIGNED_BYTE,
    image.tobytes()
    )

    return [id, width, height]