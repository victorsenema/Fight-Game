import src.core.config as config
import random
import src.data.stage_data as stage
import src.render.texture_loader as texture_loader
import src.render.primitives as primitives

def get_stage_time():
    return random.choice(["day", "night", "noon"])

def load_stage(stage_name):
    stages = stage.get_stage_layers(stage_name, get_stage_time())
    layers = []
    for texture in stages:
        layers.append(texture_loader.load_texture(texture))
    return layers

def draw_stage(layers, offsets):
    for texture, offset in zip(layers, offsets):
        u0 = offset / texture[1]
        u1 = u0 + config.GAME_W / texture[1]
        primitives.drawQuad(texture, 0, 0, config.GAME_W, texture[2], u0, u1)