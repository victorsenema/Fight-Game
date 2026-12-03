import glfw
from OpenGL.GL import *
import src.render.window as window
import src.render.layers as layers
import src.render.primitives as primitives
import time
import src.core.config as config
import src.fighter.fighter as fighter
import src.core.input as controls

TICK = 1 / config.TICK_RATE

def wait_next_tick(next_tick):
    remaining = next_tick - time.perf_counter()

    if remaining > 0:
        time.sleep(remaining)
    else:
        next_tick = time.perf_counter()

    return next_tick + TICK       
def update_per_tick(stage_layers, screen):
    p1, p2 = fighter.spawn_fighter("martial_hero", "martial_hero_2")
    next_tick = time.perf_counter() + TICK

    while not glfw.window_should_close(screen):
        glfw.poll_events()

        # keys
        inp1 = controls.read_input(screen, config.P1_KEYS)
        inp2 = controls.read_input(screen, config.P2_KEYS)

        # movement 
        p1.move(inp1)
        p2.move(inp2)

        # facing
        p1.face(p2)
        p2.face(p1)

        # aniamtions
        p1.update()
        p2.update()

        # dtaw
        glClear(GL_COLOR_BUFFER_BIT)
        layers.draw_stage(stage_layers)
        p1.draw()
        p2.draw()
        glfw.swap_buffers(screen)

        next_tick = wait_next_tick(next_tick)
    glfw.terminate()