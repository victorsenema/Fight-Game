import glfw
from OpenGL.GL import *
import numpy as np
import src.render.window as window
import src.core.config as config
import src.render.layers as layers
import src.render.primitives as primitives
import time


if __name__ == "__main__":
    screen = window.create_window(config.GAME_W * config.SCALE, config.GAME_H * config.SCALE)
    window.setup_screen(screen)
    stage_layers = layers.load_stage("ocean_view")

    update_per_tick(stage_layers, screen)