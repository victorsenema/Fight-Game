import glfw
from OpenGL.GL import *
import src.render.window as window
import src.render.layers as layers
import src.render.primitives as primitives
import time
import src.core.config as config

TICK = 1 / config.TICK_RATE

def wait_next_tick(next_tick):
    remaining = next_tick - time.perf_counter()

    if remaining > 0:
        time.sleep(remaining)
    else:
        next_tick = time.perf_counter()

    return next_tick + TICK       


def update_per_tick(stage_layers, screen):
    next_tick = time.perf_counter() + TICK

    while not glfw.window_should_close(screen):
        glfw.poll_events()
        glClear(GL_COLOR_BUFFER_BIT)
        layers.draw_stage(stage_layers)
        primitives.draw_rect(10,10,100,100, [50, 107, 48], [104, 217, 100])
        glfw.swap_buffers(screen)

        next_tick = wait_next_tick(next_tick)
    glfw.terminate()