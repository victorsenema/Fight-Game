import glfw
from OpenGL.GL import *
import src.render.window as window
import src.render.layers as layers
import src.render.primitives as primitives
import time
import src.core.config as config
import src.fighter.fighter as fighter
import src.core.input as controls
import src.core.collision as collision
import src.core.fight as fight
import src.core.O_BAGULHO as O_BAGULHO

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
    prev1 = controls.read_input(screen, config.P1_KEYS)
    prev2 = controls.read_input(screen, config.P2_KEYS)
    debug = False
    drift = O_BAGULHO.create_drift(stage_layers)
    f1_before = False
    next_tick = time.perf_counter() + TICK

    while not glfw.window_should_close(screen):
        glfw.poll_events()

        # keys
        inp1 = controls.read_input(screen, config.P1_KEYS)
        inp2 = controls.read_input(screen, config.P2_KEYS)
        pressed1 = controls.just_pressed(inp1, prev1)
        pressed2 = controls.just_pressed(inp2, prev2)

        # debug boxes
        f1_now = glfw.get_key(screen, glfw.KEY_F1) == glfw.PRESS
        if f1_now and not f1_before:
            debug = not debug
        f1_before = f1_now

        # restart
        if fight.is_round_over(p1, p2) and glfw.get_key(screen, glfw.KEY_R) == glfw.PRESS:
            fight.restart(p1, p2)

        # states
        p1.update_state(inp1, pressed1)
        p2.update_state(inp2, pressed2)

        # facing
        p1.face(p2)
        p2.face(p1)

        # collisao
        collision.resolve_hits(p1, p2)

        # animations
        p1.update()
        p2.update()

        # draw
        offsets = O_BAGULHO.update(drift, stage_layers)
        glClear(GL_COLOR_BUFFER_BIT)
        layers.draw_stage(stage_layers, offsets)
        p1.draw()
        p2.draw()
        if debug:
            fight.draw_debug(p1, p2)
        fight.draw_health_bars(p1, p2)
        glfw.swap_buffers(screen)

        prev1 = inp1
        prev2 = inp2

        next_tick = wait_next_tick(next_tick)
    glfw.terminate()