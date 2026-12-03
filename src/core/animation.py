import src.data.fighter_data as fighter_data
import src.render.texture_loader as texture_loader
import src.core.config as config

def load_animations(char_name):
    data = fighter_data.load_fighter_data(char_name)
    anims = {}
    for name, info in data.items():
        texture = texture_loader.load_texture(info["path"])
        anims[name] = Animation(texture, info["frames"], name in config.LOOP_ANIMS)  # <-
    return anims

class Animation:

    def __init__(self, texture, frames, loop):
        self.texture = texture
        self.frames = frames
        self.loop = loop
        self.tick = 0

    def update(self):
        self.tick += 1

    def current_frame(self):
        frame = self.tick // config.ANIM_SPEED
        if self.loop:
            return frame % self.frames
        else:
            return min(frame, self.frames - 1)

    def finished(self):
        return not self.loop and self.tick >= self.frames * config.ANIM_SPEED

    def get_uv(self):  # <-
        i = self.current_frame()
        return i / self.frames, (i + 1) / self.frames

    def reset(self):
        self.tick = 0